# Knowledge Management, Document Repositories, Enterprise Search, RAG Operations, Semantic Indexing, And Retrieval Quality Worker Actions

Batch completed: `2026-06-10T02:06:07Z`

This slice adds repository connector manifests, ACL inheritance, delta syncs,
document partitioning/OCR, chunking strategy receipts, embedding versioning,
vector index schemas, hybrid retrieval policies, metadata/ACL filter gates,
reindex backfills, relevance judgments, query rewrite/rerank policy, RAG
context packs, citation grounding, retrieval eval datasets, Ragas metric
reports, semantic cache invalidation, duplicate canonicalization, redaction
gates, knowledge graph entity linking, deletion tombstones, retrieval SLOs, and
human feedback review.

## Sources

- Microsoft Graph DriveItem Delta: https://learn.microsoft.com/en-us/graph/api/driveitem-delta?view=graph-rest-1.0
- Microsoft Graph DriveItem Permissions: https://learn.microsoft.com/en-us/graph/api/driveitem-list-permissions?view=graph-rest-1.0
- Google Drive API Files: https://developers.google.com/drive/api/reference/rest/v3/files
- Google Drive API Changes: https://developers.google.com/drive/api/reference/rest/v3/changes
- Confluence Cloud Content API: https://developer.atlassian.com/cloud/confluence/rest/v2/api-group-page/
- Confluence Cloud Search API: https://developer.atlassian.com/cloud/confluence/rest/v2/api-group-search/
- Notion API Pages: https://developers.notion.com/reference/page
- Notion API Databases: https://developers.notion.com/reference/database
- Unstructured Partitioning: https://docs.unstructured.io/open-source/core-functionality/partitioning
- LlamaIndex Ingestion Pipeline: https://docs.llamaindex.ai/en/stable/module_guides/loading/ingestion_pipeline/
- LlamaIndex Documents and Nodes: https://docs.llamaindex.ai/en/stable/module_guides/loading/documents_and_nodes/
- LangChain Text Splitters: https://python.langchain.com/docs/concepts/text_splitters/
- Haystack Retrievers: https://docs.haystack.deepset.ai/docs/retrievers
- OpenAI Embeddings Guide: https://platform.openai.com/docs/guides/embeddings
- Elasticsearch Dense Vector Search: https://www.elastic.co/docs/solutions/search/vector/dense-vector
- OpenSearch Neural Search: https://docs.opensearch.org/docs/latest/search-plugins/neural-search/
- Weaviate Hybrid Search: https://docs.weaviate.io/weaviate/search/hybrid
- Qdrant Search API: https://qdrant.tech/documentation/concepts/search/
- Milvus Vector Search: https://milvus.io/docs/single-vector-search.md
- Pinecone Semantic Search: https://docs.pinecone.io/guides/get-started/semantic-search
- Chroma Querying Collections: https://docs.trychroma.com/docs/querying-collections/query-and-get
- Ragas Metrics: https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/
- Elasticsearch Search Relevance: https://www.elastic.co/docs/solutions/search/search-relevance
- OpenSearch Search Relevance: https://docs.opensearch.org/docs/latest/search-plugins/search-relevance/
- Microsoft Graph Search Query API: https://learn.microsoft.com/en-us/graph/search-concept-overview

## New Actions

- `knowledge.repository_connector_manifest_packet` (50/50): Snapshot repository connectors by content type, metadata fields, delta support, permissions model, deletion behavior, rate limits, owner, and sync scope.
- `knowledge.document_acl_inheritance_packet` (50/50): Record document ACL inheritance with owner, roles, groups, sharing links, inherited permissions, repository policy, index visibility, and query-time enforcement.
- `knowledge.delta_sync_tombstone_packet` (49/50): Track repository changes with delta/page tokens, modified items, removed items, tombstones, sync checkpoints, stale tokens, and replay boundaries.
- `knowledge.document_partition_extraction_packet` (49/50): Partition documents into typed elements with source file metadata, page/section boundaries, tables/images, OCR status, language, extraction strategy, and error evidence.
- `knowledge.ocr_multimodal_ingest_packet` (47/50): Ingest image/PDF/slide content with OCR strategy, image/table extraction, confidence, page spans, original media links, accessibility text, and review status.
- `knowledge.chunking_strategy_receipt` (50/50): Record chunking strategy with splitter, chunk size, overlap, boundaries, metadata propagation, parent/child links, token budget, and representative chunk samples.
- `knowledge.embedding_model_version_packet` (50/50): Track embedding model, dimensions, normalization, tokenizer, batch policy, version, index compatibility, re-embed need, and quality/cost evidence.
- `knowledge.vector_index_schema_packet` (50/50): Validate vector index schema by vector dimension, metric, metadata payload, filters, namespace/collection, HNSW/search params, retention, and migration path.
- `knowledge.hybrid_retrieval_policy_packet` (50/50): Define hybrid retrieval policy with sparse/dense weights, filters, top-k, rerank inputs, score normalization, query type, and fallback behavior.
- `knowledge.metadata_filter_acl_gate` (50/50): Gate metadata filters by tenant/user ACL, repository scope, labels, time ranges, document class, allowed collections, and query-time enforcement test.
- `knowledge.reindex_backfill_plan_packet` (49/50): Plan reindex/backfill with source scope, chunking/embedding/index schema changes, old/new indexes, dual-read strategy, cost, rollback, and cutover checks.
- `knowledge.search_relevance_judgment_packet` (49/50): Create relevance judgments with query set, expected documents, graded relevance, search config, result ranking, evaluator notes, and experiment decision.
- `knowledge.query_rewrite_expansion_packet` (48/50): Review query rewrites and expansions by original query, rewritten query, synonyms, filters, user intent, retrieval delta, and failure/overreach examples.
- `knowledge.rerank_policy_packet` (48/50): Define rerank policy with candidate source, top-k input/output, model/scoring method, metadata filters, latency budget, explainability, and evaluation result.
- `knowledge.rag_context_pack_receipt` (50/50): Assemble RAG context packs with query, retrieved chunks, scores, source handles, citations, token budget, compression, exclusions, and answer-use decision.
- `knowledge.citation_coverage_grounding_packet` (50/50): Check answer grounding with claim-to-source coverage, citation spans, repository handles, missing evidence, inaccessible sources, and unsupported claim count.
- `knowledge.retrieval_eval_dataset_packet` (49/50): Build retrieval eval datasets with questions, expected contexts, relevance labels, answer references, source snapshots, held-out splits, and refresh policy.
- `knowledge.ragas_metric_report_packet` (48/50): Report RAG metrics including context precision/recall, faithfulness, answer relevancy, evaluation model settings, samples, confidence, and regression decision.
- `knowledge.semantic_cache_invalidation_packet` (48/50): Invalidate semantic caches by source change, embedding/index version, chunk ID, query cache key, tombstone, ACL change, freshness window, and rebuild policy.
- `knowledge.dedup_canonical_doc_packet` (48/50): Canonicalize duplicate/near-duplicate documents by content hash, repository handle, version, owner, modified time, canonical source, aliases, and merge decision.
- `knowledge.pii_secret_redaction_index_gate` (50/50): Gate indexing by PII/secret redaction status, document class, ACL, metadata fields, retention, downstream visibility, and redaction review evidence.
- `knowledge.knowledge_graph_entity_link_packet` (47/50): Extract and link entities across documents with entity type, source span, confidence, canonical ID, relationship, conflict evidence, and graph update decision.
- `knowledge.document_deletion_tombstone_packet` (49/50): Propagate deletion and archive tombstones from repositories to chunks, embeddings, caches, citations, eval sets, and downstream graph/entity indexes.
- `knowledge.retrieval_latency_cost_slo_packet` (48/50): Track retrieval SLOs with latency, top-k, filter complexity, vector/hybrid mode, index size, cost estimate, timeout, fallback, and degradation policy.
- `knowledge.rag_feedback_review_packet` (48/50): Review user/expert RAG feedback with answer, retrieved context, citations, rating, correction, missing source, safety issue, and remediation action.

## Highest-Fit Candidates

- `knowledge.chunking_strategy_receipt` - Chunking Strategy Receipt
- `knowledge.citation_coverage_grounding_packet` - Citation Coverage Grounding Packet
- `knowledge.document_acl_inheritance_packet` - Document ACL Inheritance Packet
- `knowledge.embedding_model_version_packet` - Embedding Model Version Packet
- `knowledge.hybrid_retrieval_policy_packet` - Hybrid Retrieval Policy Packet
- `knowledge.metadata_filter_acl_gate` - Metadata Filter ACL Gate
- `knowledge.pii_secret_redaction_index_gate` - PII Secret Redaction Index Gate
- `knowledge.rag_context_pack_receipt` - RAG Context Pack Receipt
- `knowledge.repository_connector_manifest_packet` - Repository Connector Manifest Packet
- `knowledge.vector_index_schema_packet` - Vector Index Schema Packet
- `knowledge.delta_sync_tombstone_packet` - Delta Sync Tombstone Packet
- `knowledge.document_deletion_tombstone_packet` - Document Deletion Tombstone Packet

## Teleon Takeaways

- Enterprise RAG is only safe when repository manifests, ACLs, deltas,
  tombstones, extraction, chunks, embeddings, and indexes all carry receipts.
- Retrieval quality needs query sets, relevance judgments, grounding metrics,
  citation coverage, and feedback review before ranking changes are promoted.
- Semantic indexes need explicit model/dimension/schema compatibility and
  backfill plans before agents use them as stable capabilities.
- Metadata filters and source visibility are first-class policy gates, not
  optional retrieval decorations.

## Honest Gaps

- No package was installed and no Microsoft Graph, Google Drive, Confluence,
  Notion, Unstructured, LlamaIndex, LangChain, Haystack, OpenAI, Elasticsearch,
  OpenSearch, Weaviate, Qdrant, Milvus, Pinecone, Chroma, Ragas, cloud
  resource, paid API, secret, browser, container, or production knowledge
  system was executed or called by this batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local knowledge, search, indexing, or RAG
  integration is configured or healthy.
