#!/usr/bin/env python3
"""Append Batch 57 knowledge management, document repositories, enterprise search, RAG, semantic indexing, and retrieval quality actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T02:06:07Z"
BATCH = 57
SLICE = "knowledge management, document repositories, enterprise search, RAG operations, semantic indexing, and retrieval quality workflows"
NEXT_SLICE = "customer support knowledge bases, help centers, ticket deflection, support QA, escalation, and customer-success workflows"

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
    ("microsoft.graph_drive_delta", "Microsoft Graph DriveItem Delta", "https://learn.microsoft.com/en-us/graph/api/driveitem-delta?view=graph-rest-1.0", "Microsoft", "Official Microsoft Graph context for DriveItem delta queries, change tracking, tokens, deleted items, and sync state."),
    ("microsoft.graph_permissions", "Microsoft Graph DriveItem Permissions", "https://learn.microsoft.com/en-us/graph/api/driveitem-list-permissions?view=graph-rest-1.0", "Microsoft", "Official Microsoft Graph context for file permissions, roles, inherited permissions, sharing links, and access review."),
    ("google.drive_files", "Google Drive API Files", "https://developers.google.com/drive/api/reference/rest/v3/files", "Google Developers", "Official Google Drive context for files, metadata, MIME types, parents, permissions, labels, modified time, and file retrieval."),
    ("google.drive_changes", "Google Drive API Changes", "https://developers.google.com/drive/api/reference/rest/v3/changes", "Google Developers", "Official Google Drive context for change lists, page tokens, removed files, drive IDs, and sync state."),
    ("atlassian.confluence_content", "Confluence Cloud Content API", "https://developer.atlassian.com/cloud/confluence/rest/v2/api-group-page/", "Atlassian", "Official Confluence context for pages, spaces, versions, bodies, labels, parents, owners, and content retrieval."),
    ("atlassian.confluence_search", "Confluence Cloud Search API", "https://developer.atlassian.com/cloud/confluence/rest/v2/api-group-search/", "Atlassian", "Official Confluence search context for CQL, content search, spaces, labels, permissions, and result paging."),
    ("notion.pages", "Notion API Pages", "https://developers.notion.com/reference/page", "Notion", "Official Notion context for pages, properties, parent references, archived status, timestamps, and content metadata."),
    ("notion.databases", "Notion API Databases", "https://developers.notion.com/reference/database", "Notion", "Official Notion context for database schemas, properties, parent objects, timestamps, and source structure."),
    ("unstructured.partitioning", "Unstructured Partitioning", "https://docs.unstructured.io/open-source/core-functionality/partitioning", "Unstructured", "Official Unstructured context for partitioning documents into typed elements across PDFs, HTML, Office docs, images, OCR, and metadata."),
    ("llamaindex.ingestion_pipeline", "LlamaIndex Ingestion Pipeline", "https://docs.llamaindex.ai/en/stable/module_guides/loading/ingestion_pipeline/", "LlamaIndex", "Official LlamaIndex context for ingestion pipelines, transformations, caching, document/node processing, vector stores, and embeddings."),
    ("llamaindex.documents_nodes", "LlamaIndex Documents and Nodes", "https://docs.llamaindex.ai/en/stable/module_guides/loading/documents_and_nodes/", "LlamaIndex", "Official LlamaIndex context for documents, nodes, text chunks, metadata, relationships, and indexing units."),
    ("langchain.text_splitters", "LangChain Text Splitters", "https://python.langchain.com/docs/concepts/text_splitters/", "LangChain", "Official LangChain context for text splitting, chunk size, overlap, document splitting, and semantic chunking concepts."),
    ("haystack.retrievers", "Haystack Retrievers", "https://docs.haystack.deepset.ai/docs/retrievers", "Haystack", "Official Haystack context for retrievers, sparse/dense retrieval, filters, ranking, and retrieval components."),
    ("openai.embeddings", "OpenAI Embeddings Guide", "https://platform.openai.com/docs/guides/embeddings", "OpenAI", "Official OpenAI context for embeddings, vector representations, semantic search, model selection, and embedding workflow basics."),
    ("elasticsearch.dense_vector", "Elasticsearch Dense Vector Search", "https://www.elastic.co/docs/solutions/search/vector/dense-vector", "Elastic", "Official Elasticsearch context for dense vector fields, kNN search, similarity, filtering, hybrid retrieval, and vector indexing."),
    ("opensearch.neural_search", "OpenSearch Neural Search", "https://docs.opensearch.org/docs/latest/search-plugins/neural-search/", "OpenSearch", "Official OpenSearch context for neural search, k-NN, sparse encoders, hybrid search, semantic search, and ingest/search pipelines."),
    ("weaviate.hybrid_search", "Weaviate Hybrid Search", "https://docs.weaviate.io/weaviate/search/hybrid", "Weaviate", "Official Weaviate context for hybrid search, alpha weighting, BM25/vector blending, filters, scoring, and query behavior."),
    ("qdrant.search", "Qdrant Search API", "https://qdrant.tech/documentation/concepts/search/", "Qdrant", "Official Qdrant context for vector search, filtering, search parameters, payloads, and result scoring."),
    ("milvus.search", "Milvus Vector Search", "https://milvus.io/docs/single-vector-search.md", "Milvus", "Official Milvus context for vector search, metric types, search parameters, limits, and query results."),
    ("pinecone.semantic_search", "Pinecone Semantic Search", "https://docs.pinecone.io/guides/get-started/semantic-search", "Pinecone", "Official Pinecone context for semantic search, vector indexes, upserts, queries, metadata, and retrieval patterns."),
    ("chroma.query", "Chroma Querying Collections", "https://docs.trychroma.com/docs/querying-collections/query-and-get", "Chroma", "Official Chroma context for querying collections, where filters, metadata/document includes, embeddings, and returned results."),
    ("ragas.metrics", "Ragas Metrics", "https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/", "Ragas", "Official Ragas context for faithfulness, answer relevancy, context precision/recall, aspect critique, and RAG evaluation metrics."),
    ("elasticsearch.search_relevance", "Elasticsearch Search Relevance", "https://www.elastic.co/docs/solutions/search/search-relevance", "Elastic", "Official Elasticsearch context for relevance tuning, scoring, ranking, analyzers, queries, and quality workflows."),
    ("opensearch.search_relevance", "OpenSearch Search Relevance", "https://docs.opensearch.org/docs/latest/search-plugins/search-relevance/", "OpenSearch", "Official OpenSearch context for search relevance, judgments, experiments, query sets, and evaluation workflows."),
    ("microsoft.graph_search", "Microsoft Graph Search Query API", "https://learn.microsoft.com/en-us/graph/search-concept-overview", "Microsoft", "Official Microsoft Graph search context for querying Microsoft 365 content, result types, access constraints, and enterprise search."),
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
        "deterministic_first_path": str(spec.get("det", "collect_read_only_knowledge_rag_retrieval_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_repository_index_retrieval_or_rag_quality_change_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "repository_index_query_or_eval_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + repository_index_query_or_eval_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_knowledge_rag_retrieval_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", ["index_private_document_without_acl_receipt", "serve_retrieved_context_without_source_or_citation", "promote_retrieval_change_without_eval"])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "repository_index_query_or_eval_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenContextHub", "OpenVerificationHub", "OpenReceiptHub", "OpenReconciliationHub", "OpenOptimizationHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "knowledge.repository_connector_manifest_packet", "name": "Repository Connector Manifest Packet", "cat": "api_connector", "score": 50, "sources": ["microsoft.graph_drive_delta", "google.drive_files", "atlassian.confluence_content", "notion.pages"], "one": "Snapshot repository connectors by content type, metadata fields, delta support, permissions model, deletion behavior, rate limits, owner, and sync scope.", "problem": "Agents need repository manifests before ingesting enterprise knowledge sources.", "receipts": ["repository_ref", "connector_ref", "content_type_set", "delta_support_status", "decision"], "forbidden": ["treat_repository_listing_as_trusted_manifest", "hide_permission_or_delete_behavior", "sync_repository_without_owner_and_scope"]},
    {"id": "knowledge.document_acl_inheritance_packet", "name": "Document ACL Inheritance Packet", "cat": "security_compliance", "score": 50, "sources": ["microsoft.graph_permissions", "google.drive_files", "microsoft.graph_search"], "one": "Record document ACL inheritance with owner, roles, groups, sharing links, inherited permissions, repository policy, index visibility, and query-time enforcement.", "problem": "Agents need ACL receipts before indexing or retrieving private documents.", "receipts": ["document_ref", "acl_hash", "inherited_status", "visibility_scope", "decision"], "forbidden": ["index_or_retrieve_document_without_acl_receipt", "ignore_inherited_permission_or_link_share", "serve_result_to_unentitled_user"]},
    {"id": "knowledge.delta_sync_tombstone_packet", "name": "Delta Sync Tombstone Packet", "cat": "context_freshness", "score": 49, "sources": ["microsoft.graph_drive_delta", "google.drive_changes"], "one": "Track repository changes with delta/page tokens, modified items, removed items, tombstones, sync checkpoints, stale tokens, and replay boundaries.", "problem": "Agents need delta receipts before claiming the knowledge index is fresh.", "receipts": ["repository_ref", "delta_token_hash", "changed_item_count", "removed_item_count", "decision"], "forbidden": ["advance_sync_token_after_failed_index", "ignore_removed_or_tombstoned_items", "claim_freshness_without_delta_checkpoint"]},
    {"id": "knowledge.document_partition_extraction_packet", "name": "Document Partition Extraction Packet", "cat": "document_conversion", "score": 49, "sources": ["unstructured.partitioning", "llamaindex.documents_nodes"], "one": "Partition documents into typed elements with source file metadata, page/section boundaries, tables/images, OCR status, language, extraction strategy, and error evidence.", "problem": "Agents need extraction receipts before chunking or embedding documents.", "receipts": ["document_ref", "element_count", "page_count", "ocr_status", "decision"], "forbidden": ["embed_unparsed_document_without_extraction_receipt", "hide_failed_pages_or_ocr_errors", "drop_table_or_image_boundaries"]},
    {"id": "knowledge.ocr_multimodal_ingest_packet", "name": "OCR Multimodal Ingest Packet", "cat": "document_conversion", "score": 47, "sources": ["unstructured.partitioning", "google.drive_files"], "one": "Ingest image/PDF/slide content with OCR strategy, image/table extraction, confidence, page spans, original media links, accessibility text, and review status.", "problem": "Agents need multimodal ingest receipts before relying on scanned or visual documents.", "receipts": ["document_ref", "media_type", "ocr_confidence", "extracted_object_count", "decision"], "forbidden": ["treat_scanned_document_as_complete_without_ocr_confidence", "drop_original_media_reference", "hide_low_confidence_pages"]},
    {"id": "knowledge.chunking_strategy_receipt", "name": "Chunking Strategy Receipt", "cat": "document_decomposition", "score": 50, "sources": ["langchain.text_splitters", "llamaindex.documents_nodes"], "one": "Record chunking strategy with splitter, chunk size, overlap, boundaries, metadata propagation, parent/child links, token budget, and representative chunk samples.", "problem": "Agents need chunking receipts before comparing or debugging RAG retrieval.", "receipts": ["index_ref", "splitter_ref", "chunk_count", "chunk_size_policy", "decision"], "forbidden": ["change_chunking_without_eval_or_backfill_plan", "drop_source_metadata_or_parent_links", "hide_truncated_or_orphan_chunks"]},
    {"id": "knowledge.embedding_model_version_packet", "name": "Embedding Model Version Packet", "cat": "embeddings_indexing", "score": 50, "sources": ["openai.embeddings", "llamaindex.ingestion_pipeline"], "one": "Track embedding model, dimensions, normalization, tokenizer, batch policy, version, index compatibility, re-embed need, and quality/cost evidence.", "problem": "Agents need embedding receipts before creating, comparing, or migrating vector indexes.", "receipts": ["embedding_model_ref", "dimension_count", "version", "index_compatibility", "decision"], "forbidden": ["mix_embeddings_from_incompatible_models", "change_embedding_model_without_reindex_plan", "hide_dimension_or_tokenization_change"]},
    {"id": "knowledge.vector_index_schema_packet", "name": "Vector Index Schema Packet", "cat": "embeddings_indexing", "score": 50, "sources": ["elasticsearch.dense_vector", "qdrant.search", "pinecone.semantic_search", "milvus.search"], "one": "Validate vector index schema by vector dimension, metric, metadata payload, filters, namespace/collection, HNSW/search params, retention, and migration path.", "problem": "Agents need index schema receipts before writing or querying semantic indexes.", "receipts": ["index_ref", "dimension_count", "metric", "metadata_schema_hash", "decision"], "forbidden": ["upsert_vectors_without_schema_and_metric_receipt", "query_index_with_wrong_dimension_or_model", "hide_namespace_or_retention_policy"]},
    {"id": "knowledge.hybrid_retrieval_policy_packet", "name": "Hybrid Retrieval Policy Packet", "cat": "search_retrieval", "score": 50, "sources": ["weaviate.hybrid_search", "opensearch.neural_search", "elasticsearch.dense_vector", "haystack.retrievers"], "one": "Define hybrid retrieval policy with sparse/dense weights, filters, top-k, rerank inputs, score normalization, query type, and fallback behavior.", "problem": "Agents need retrieval policy receipts before changing answer context quality.", "receipts": ["retriever_ref", "sparse_weight", "dense_weight", "top_k", "decision"], "forbidden": ["change_retrieval_policy_without_eval", "mix_scores_without_normalization", "ignore_fallback_or_filter_behavior"]},
    {"id": "knowledge.metadata_filter_acl_gate", "name": "Metadata Filter ACL Gate", "cat": "security_compliance", "score": 50, "sources": ["chroma.query", "qdrant.search", "microsoft.graph_permissions"], "one": "Gate metadata filters by tenant/user ACL, repository scope, labels, time ranges, document class, allowed collections, and query-time enforcement test.", "problem": "Agents need filter receipts before retrieval touches multi-tenant or private content.", "receipts": ["filter_policy_ref", "tenant_ref", "acl_hash", "test_status", "decision"], "forbidden": ["serve_vector_results_without_acl_filter", "query_cross_tenant_collection", "hide_filter_bypass_or_missing_metadata"]},
    {"id": "knowledge.reindex_backfill_plan_packet", "name": "Reindex Backfill Plan Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["llamaindex.ingestion_pipeline", "elasticsearch.dense_vector", "pinecone.semantic_search"], "one": "Plan reindex/backfill with source scope, chunking/embedding/index schema changes, old/new indexes, dual-read strategy, cost, rollback, and cutover checks.", "problem": "Agents need reindex receipts before mutating knowledge indexes.", "receipts": ["index_ref", "backfill_scope_hash", "old_index_ref", "new_index_ref", "decision"], "forbidden": ["drop_old_index_without_cutover_and_rollback", "reindex_private_content_without_acl_review", "hide_embedding_or_chunking_change"]},
    {"id": "knowledge.search_relevance_judgment_packet", "name": "Search Relevance Judgment Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["elasticsearch.search_relevance", "opensearch.search_relevance"], "one": "Create relevance judgments with query set, expected documents, graded relevance, search config, result ranking, evaluator notes, and experiment decision.", "problem": "Agents need relevance receipts before promoting search ranking changes.", "receipts": ["judgment_set_ref", "query_count", "graded_result_count", "experiment_status", "decision"], "forbidden": ["promote_ranking_change_without_judgments", "hide_failed_or_regressed_queries", "compare_search_configs_without_same_query_set"]},
    {"id": "knowledge.query_rewrite_expansion_packet", "name": "Query Rewrite Expansion Packet", "cat": "search_retrieval", "score": 48, "sources": ["haystack.retrievers", "opensearch.neural_search"], "one": "Review query rewrites and expansions by original query, rewritten query, synonyms, filters, user intent, retrieval delta, and failure/overreach examples.", "problem": "Agents need rewrite receipts before changing user search intent.", "receipts": ["query_ref", "rewrite_hash", "retrieval_delta", "overreach_status", "decision"], "forbidden": ["rewrite_query_without_preserving_intent", "expand_into_private_or_unrelated_scope", "hide_failed_retrieval_delta"]},
    {"id": "knowledge.rerank_policy_packet", "name": "Rerank Policy Packet", "cat": "search_retrieval", "score": 48, "sources": ["haystack.retrievers", "weaviate.hybrid_search"], "one": "Define rerank policy with candidate source, top-k input/output, model/scoring method, metadata filters, latency budget, explainability, and evaluation result.", "problem": "Agents need rerank receipts before reshuffling candidate context.", "receipts": ["rerank_policy_ref", "candidate_count", "output_k", "latency_budget", "decision"], "forbidden": ["rerank_without_same_candidate_set_eval", "drop_acl_or_metadata_filters_before_rerank", "hide_latency_or_cost_impact"]},
    {"id": "knowledge.rag_context_pack_receipt", "name": "RAG Context Pack Receipt", "cat": "compression_context_budgeting", "score": 50, "sources": ["llamaindex.ingestion_pipeline", "haystack.retrievers", "ragas.metrics"], "one": "Assemble RAG context packs with query, retrieved chunks, scores, source handles, citations, token budget, compression, exclusions, and answer-use decision.", "problem": "Agents need context receipts before using retrieved content in answers or actions.", "receipts": ["context_pack_ref", "query_ref", "chunk_count", "token_count", "decision"], "forbidden": ["answer_from_retrieved_context_without_source_handles", "hide_excluded_or_low_score_context", "exceed_token_or_policy_budget"]},
    {"id": "knowledge.citation_coverage_grounding_packet", "name": "Citation Coverage Grounding Packet", "cat": "context_verification", "score": 50, "sources": ["ragas.metrics", "microsoft.graph_search", "atlassian.confluence_search"], "one": "Check answer grounding with claim-to-source coverage, citation spans, repository handles, missing evidence, inaccessible sources, and unsupported claim count.", "problem": "Agents need citation receipts before presenting knowledge-grounded answers.", "receipts": ["answer_ref", "claim_count", "citation_count", "unsupported_claim_count", "decision"], "forbidden": ["present_answer_with_unsupported_claims", "cite_source_not_visible_to_user", "hide_missing_or_inaccessible_evidence"]},
    {"id": "knowledge.retrieval_eval_dataset_packet", "name": "Retrieval Eval Dataset Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["ragas.metrics", "opensearch.search_relevance"], "one": "Build retrieval eval datasets with questions, expected contexts, relevance labels, answer references, source snapshots, held-out splits, and refresh policy.", "problem": "Agents need eval datasets before measuring RAG or enterprise search quality.", "receipts": ["eval_dataset_ref", "question_count", "expected_context_count", "held_out_status", "decision"], "forbidden": ["evaluate_retrieval_without_groundtruth_or_expected_contexts", "leak_eval_set_into_prompting", "hide_stale_or_removed_sources"]},
    {"id": "knowledge.ragas_metric_report_packet", "name": "Ragas Metric Report Packet", "cat": "benchmark_eval_harness", "score": 48, "sources": ["ragas.metrics"], "one": "Report RAG metrics including context precision/recall, faithfulness, answer relevancy, evaluation model settings, samples, confidence, and regression decision.", "problem": "Agents need metric receipts before claiming RAG quality improved.", "receipts": ["metric_run_ref", "eval_dataset_ref", "metric_set", "regression_status", "decision"], "forbidden": ["claim_quality_improvement_from_single_anecdote", "hide_regressed_metric_or_sample", "compare_metrics_across_different_eval_sets"]},
    {"id": "knowledge.semantic_cache_invalidation_packet", "name": "Semantic Cache Invalidation Packet", "cat": "context_freshness", "score": 48, "sources": ["llamaindex.ingestion_pipeline", "microsoft.graph_drive_delta", "google.drive_changes"], "one": "Invalidate semantic caches by source change, embedding/index version, chunk ID, query cache key, tombstone, ACL change, freshness window, and rebuild policy.", "problem": "Agents need cache invalidation receipts before reusing semantic search or RAG results.", "receipts": ["cache_ref", "source_change_ref", "invalidated_key_count", "freshness_status", "decision"], "forbidden": ["reuse_cached_context_after_source_or_acl_change", "hide_tombstoned_or_reindexed_chunks", "serve_stale_query_cache_without_policy"]},
    {"id": "knowledge.dedup_canonical_doc_packet", "name": "Dedup Canonical Document Packet", "cat": "context_verification", "score": 48, "sources": ["google.drive_files", "notion.pages", "atlassian.confluence_content"], "one": "Canonicalize duplicate/near-duplicate documents by content hash, repository handle, version, owner, modified time, canonical source, aliases, and merge decision.", "problem": "Agents need canonicalization receipts before indexing repeated or conflicting knowledge.", "receipts": ["canonical_doc_ref", "duplicate_count", "hash_set", "owner_ref", "decision"], "forbidden": ["index_duplicate_docs_without_canonical_policy", "merge_distinct_versions_without_owner_review", "hide_source_aliases_or_conflicts"]},
    {"id": "knowledge.pii_secret_redaction_index_gate", "name": "PII Secret Redaction Index Gate", "cat": "security_compliance", "score": 50, "sources": ["unstructured.partitioning", "microsoft.graph_permissions"], "one": "Gate indexing by PII/secret redaction status, document class, ACL, metadata fields, retention, downstream visibility, and redaction review evidence.", "problem": "Agents need redaction receipts before private documents enter search or RAG indexes.", "receipts": ["document_ref", "redaction_status", "pii_count", "acl_hash", "decision"], "forbidden": ["index_secrets_or_pii_without_policy", "hide_redacted_field_or_original_source", "serve_sensitive_chunk_without_entitlement"]},
    {"id": "knowledge.knowledge_graph_entity_link_packet", "name": "Knowledge Graph Entity Link Packet", "cat": "structured_extraction", "score": 47, "sources": ["llamaindex.documents_nodes", "notion.databases", "atlassian.confluence_content"], "one": "Extract and link entities across documents with entity type, source span, confidence, canonical ID, relationship, conflict evidence, and graph update decision.", "problem": "Agents need entity-link receipts before turning documents into navigable knowledge graphs.", "receipts": ["entity_ref", "source_span_count", "relationship_count", "confidence", "decision"], "forbidden": ["write_entity_graph_without_source_spans", "merge_entities_without_conflict_review", "hide_low_confidence_relationships"]},
    {"id": "knowledge.document_deletion_tombstone_packet", "name": "Document Deletion Tombstone Packet", "cat": "context_freshness", "score": 49, "sources": ["microsoft.graph_drive_delta", "google.drive_changes", "notion.pages"], "one": "Propagate deletion and archive tombstones from repositories to chunks, embeddings, caches, citations, eval sets, and downstream graph/entity indexes.", "problem": "Agents need deletion receipts before claiming removed content is no longer retrievable.", "receipts": ["document_ref", "tombstone_ref", "affected_chunk_count", "affected_index_count", "decision"], "forbidden": ["serve_deleted_or_archived_content", "leave_orphan_embeddings_after_delete", "ignore_tombstone_in_cache_or_eval_set"]},
    {"id": "knowledge.retrieval_latency_cost_slo_packet", "name": "Retrieval Latency Cost SLO Packet", "cat": "devops_sre", "score": 48, "sources": ["elasticsearch.dense_vector", "qdrant.search", "pinecone.semantic_search"], "one": "Track retrieval SLOs with latency, top-k, filter complexity, vector/hybrid mode, index size, cost estimate, timeout, fallback, and degradation policy.", "problem": "Agents need operational retrieval receipts before relying on indexes in user-facing workflows.", "receipts": ["retriever_ref", "latency_p95", "top_k", "timeout_policy", "decision"], "forbidden": ["ignore_latency_or_timeout_for_rag_path", "raise_top_k_or_filter_complexity_without_cost_review", "hide_fallback_or_degraded_mode"]},
    {"id": "knowledge.rag_feedback_review_packet", "name": "RAG Feedback Review Packet", "cat": "human_approval_review", "score": 48, "sources": ["ragas.metrics", "elasticsearch.search_relevance"], "one": "Review user/expert RAG feedback with answer, retrieved context, citations, rating, correction, missing source, safety issue, and remediation action.", "problem": "Agents need feedback receipts before tuning search, prompts, chunks, or indexes from human reports.", "receipts": ["feedback_ref", "answer_ref", "rating", "remediation_status", "decision"], "forbidden": ["tune_retrieval_from_unreviewed_feedback", "hide_safety_or_missing_source_report", "close_feedback_without_remediation_evidence"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "document repository indexed or searched without connector manifest, ACL inheritance, delta sync, tombstones, owner, and source freshness receipts", "url": URLS["microsoft.graph_drive_delta"], "reason": "Enterprise knowledge repositories can expose stale or private documents if indexing ignores permissions and change state.", "risk": "privacy", "safe_alternative": "Use repository manifests, ACL inheritance packets, delta sync/tombstone packets, and deletion propagation receipts."},
    {"item": "RAG chunks or embeddings generated from documents with failed extraction, low-confidence OCR, missing source handles, missing metadata, or dropped table/image boundaries", "url": URLS["unstructured.partitioning"], "reason": "Poor extraction or chunking creates unsupported answers and unrecoverable citations.", "risk": "unsafe", "safe_alternative": "Use document partition extraction, OCR ingest, chunking strategy, and citation coverage packets."},
    {"item": "embedding model, vector index schema, chunking strategy, hybrid retrieval weights, rerank policy, or query rewrite changed without backfill, compatibility, eval, and rollback receipts", "url": URLS["openai.embeddings"], "reason": "Retrieval behavior can silently regress when semantic indexing parameters change.", "risk": "unsafe", "safe_alternative": "Use embedding model version, vector index schema, hybrid retrieval, rerank, relevance judgment, and reindex plan packets."},
    {"item": "retrieved context or generated answer served without ACL filters, source handles, citation coverage, unsupported-claim checks, and user-visible entitlement review", "url": URLS["ragas.metrics"], "reason": "RAG output can leak private context or fabricate grounded claims without evidence receipts.", "risk": "privacy", "safe_alternative": "Use metadata filter ACL gates, RAG context pack receipts, citation coverage packets, and retrieval eval datasets."},
    {"item": "semantic cache, query cache, duplicate canonical source, deletion tombstone, or knowledge graph entity updated without invalidation, conflict, provenance, and downstream index checks", "url": URLS["llamaindex.ingestion_pipeline"], "reason": "Cached or linked knowledge can preserve stale, deleted, or conflicting facts.", "risk": "unsafe", "safe_alternative": "Use semantic cache invalidation, dedup canonical document, knowledge graph entity link, and deletion tombstone packets."},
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
    marker = "## Batch 57 - Knowledge management, document repositories, enterprise search, RAG operations, semantic indexing, and retrieval quality workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for Microsoft Graph Drive delta/permissions/search, Google Drive files/changes, Confluence and Notion content APIs, Unstructured partitioning, LlamaIndex ingestion/documents/nodes, LangChain text splitters, Haystack retrievers, OpenAI embeddings, Elasticsearch/OpenSearch/Weaviate/Qdrant/Milvus/Pinecone/Chroma search behavior, and Ragas retrieval/grounding metrics.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["enterprise knowledge repository sync workflow", "semantic indexing workflow", "hybrid retrieval quality workflow", "RAG citation verification workflow", "document ACL retrieval workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["document delta sync endpoint", "chunking strategy receipt endpoint", "embedding version receipt endpoint", "retrieval eval receipt endpoint", "citation coverage endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["repository crawl worker", "document partition OCR worker", "vector reindex backfill worker", "semantic cache invalidation worker", "retrieval relevance evaluation worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["citation coverage reviewer", "chunking strategy reviewer", "query rewrite risk reviewer", "retrieval feedback summarizer", "knowledge graph conflict explainer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["repository manifest MCP tool", "document ACL MCP tool", "RAG context pack MCP tool", "retrieval eval MCP tool", "citation coverage MCP tool"])
    write_json(ROOT / "catalog" / "knowledge-rag-retrieval-patterns.json", {"schema": "common-capability-actions.knowledge_rag_retrieval_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "knowledge-rag-retrieval-worker-actions.md").write_text(f"""# Knowledge Management, Document Repositories, Enterprise Search, RAG Operations, Semantic Indexing, And Retrieval Quality Worker Actions

Batch completed: `{NOW}`

This slice adds repository connector manifests, ACL inheritance, delta syncs,
document partitioning/OCR, chunking strategy receipts, embedding versioning,
vector index schemas, hybrid retrieval policies, metadata/ACL filter gates,
reindex backfills, relevance judgments, query rewrite/rerank policy, RAG
context packs, citation grounding, retrieval eval datasets, Ragas metric
reports, semantic cache invalidation, duplicate canonicalization, redaction
gates, knowledge graph entity linking, deletion tombstones, retrieval SLOs, and
human feedback review.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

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
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "knowledge-rag-retrieval.md"
    marker = "## Batch 57 Expansion"
    text = path.read_text() if path.exists() else "# Knowledge Management / Enterprise Search / RAG / Semantic Retrieval Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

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

{action_ids}

Primary Batch 57 report:

```text
/home/username/code_projects/common-capability-actions/reports/knowledge-rag-retrieval-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: fifty-seven bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 57 added knowledge management, document repository, enterprise search,
RAG operations, semantic indexing, and retrieval quality workflow actions.
High-fit additions include repository connector manifests, ACL inheritance,
delta syncs, partition/OCR extraction, chunking, embedding versions, vector
index schema, hybrid retrieval policy, ACL filters, reindex backfills, search
relevance judgments, query rewrite/rerank policy, RAG context packs, citation
grounding, retrieval eval datasets, Ragas metric reports, semantic cache
invalidation, dedupe, redaction gates, entity linking, deletion tombstones,
retrieval SLOs, and RAG feedback review.

Strategic finding:

Teleon should treat RAG and enterprise search as governed knowledge movement.
Repository state, permissions, parsing, chunking, embeddings, indexes,
retrieval policy, citations, evaluation, and feedback all need receipts before
agents can safely depend on retrieved knowledge.

No packages were installed. No Microsoft Graph, Google Drive, Confluence,
Notion, Unstructured, LlamaIndex, LangChain, Haystack, OpenAI, Elasticsearch,
OpenSearch, Weaviate, Qdrant, Milvus, Pinecone, Chroma, Ragas, cloud resource,
paid API, secret, browser, container, or production knowledge system was used by
this batch.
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
        "Microsoft Graph, Google Drive, Confluence, and Notion docs for repository connectors, ACLs, deltas, tombstones, content metadata, and enterprise search workflows",
        "Unstructured, LlamaIndex, LangChain, Haystack, and OpenAI docs for document partitioning, nodes/chunks, text splitting, embeddings, retrieval, and RAG ingestion patterns",
        "Elasticsearch, OpenSearch, Weaviate, Qdrant, Milvus, Pinecone, Chroma, and Ragas docs for vector/hybrid retrieval, relevance judgments, eval metrics, context grounding, and search quality workflows",
    ]
    state["batch_57"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/knowledge-rag-retrieval-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_57"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 57 - Knowledge management, document repositories, enterprise search, RAG operations, semantic indexing, and retrieval quality workflows"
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
- Added `catalog/knowledge-rag-retrieval-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/knowledge-rag-retrieval-worker-actions.md`.
- Added `use-cases/knowledge-rag-retrieval.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Enterprise knowledge ingestion needs manifests, ACL inheritance, deltas,
  tombstones, extraction receipts, and source visibility before indexing.
- Semantic indexing changes need embedding/model/schema compatibility and
  backfill receipts.
- Retrieval quality should be promoted only through judgments, eval datasets,
  Ragas-style metric reports, citation checks, and feedback review.
- RAG context packs should preserve source handles, visibility filters,
  citations, exclusions, token budget, and unsupported-claim checks.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No knowledge repository, search engine, vector DB, RAG stack, cloud resource,
  paid API, secret, browser, container, or production knowledge system was
  called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 57" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 57

Completed knowledge management, document repositories, enterprise search, RAG
operations, semantic indexing, and retrieval quality workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/knowledge-rag-retrieval-worker-actions.md
```

New high-fit knowledge/RAG candidates:

- `knowledge.repository_connector_manifest_packet`
- `knowledge.document_acl_inheritance_packet`
- `knowledge.delta_sync_tombstone_packet`
- `knowledge.chunking_strategy_receipt`
- `knowledge.embedding_model_version_packet`
- `knowledge.vector_index_schema_packet`
- `knowledge.hybrid_retrieval_policy_packet`
- `knowledge.rag_context_pack_receipt`
- `knowledge.citation_coverage_grounding_packet`
- `knowledge.pii_secret_redaction_index_gate`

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
