# Document Processing And RAG Ingestion Patterns

Batch 5 selected document processing and RAG ingestion repos as the research
slice. The goal was to turn common document-to-context infrastructure into
standard Teleon `CapabilityAction` candidates with receipts, source handles,
runtime classes, and promotion gates.

Primary sources:

- Microsoft MarkItDown: document-to-Markdown conversion.
- Docling: document conversion, PDF layout, and table-aware parsing.
- Unstructured: document partitioning into typed elements.
- Apache Tika: content detection, text extraction, metadata, and server-style
  extraction.
- LangChain, LlamaIndex, and Haystack: RAG loading, transformation,
  ingestion, indexing, and retrieval pipelines.
- Chroma, Qdrant, Milvus, and LanceDB: vector storage, IDs, payloads,
  metadata, upsert, filtering, and retrieval profiles.
- Ragas and DeepEval: RAG evaluation metrics.
- OWASP GenAI LLM01: prompt-injection risk used to frame ingestion poisoning
  scans.

## New Actions Added

20 source-backed actions were added:

- `document.format_detect_route`
- `document.markdown_convert_receipt`
- `document.pdf_layout_parse`
- `document.ocr_fallback_route`
- `document.table_extract_normalize`
- `document.metadata_extract_receipt`
- `document.chunk_hierarchy_preserve`
- `document.chunk_cache_hash`
- `document.rag_ready_conversion_benchmark`
- `rag.loader_source_registry`
- `rag.ingestion_pipeline_run`
- `rag.embedding_batch_job`
- `rag.vector_upsert_with_ids`
- `rag.vector_payload_update`
- `rag.hybrid_index_prepare`
- `rag.retrieval_eval_pack`
- `rag.citation_source_handle_check`
- `rag.document_version_supersession_index`
- `rag.ingestion_poisoning_scan`
- `rag.index_access_policy_filter`

## Top Teleon Candidates

The strongest Batch 5 candidates are:

| Action | Score | Why it matters |
| --- | ---: | --- |
| `rag.vector_upsert_with_ids` | 50 | Stable IDs, payload metadata, and idempotent vector writes are foundational for production RAG. |
| `rag.citation_source_handle_check` | 50 | Turns answer grounding into a deterministic verification gate. |
| `rag.index_access_policy_filter` | 50 | Required for multi-tenant or role-scoped retrieval. |
| `document.metadata_extract_receipt` | 49 | Provides source-handle and content-hash receipts for every later stage. |
| `document.chunk_hierarchy_preserve` | 49 | Keeps section/page/table context attached to chunks. |
| `rag.retrieval_eval_pack` | 49 | Creates the evaluation gate before promoting an index or retriever. |

## Runtime Decomposition

Common runtime classes observed:

- `local_function`: format detection, metadata extraction, chunk hashing,
  citation linting, access-policy compilation.
- `queue_worker`: embedding batches, vector upserts, payload updates,
  document conversion and OCR fallback.
- `k8s_job`: PDF layout parsing, large conversion batches, embedding/indexing
  work, RAG eval packs.
- `cloud_function`: small conversion, payload update, access policy, and
  metadata extraction adapters.
- `durable_workflow`: full ingestion pipelines, document version
  supersession, retrieval eval promotion gates.
- `gpu_worker`: OCR-heavy and embedding-heavy fallback paths.

## CapabilityTask Implications

Document/RAG systems should not be modeled as one monolithic "ingest"
function. They should be decomposed into smaller capability contracts:

1. identify the document,
2. route the parser,
3. convert and parse with receipts,
4. preserve source spans,
5. chunk with stable IDs,
6. scan for poisoning,
7. embed only changed chunks,
8. upsert with stable IDs and payloads,
9. enforce index access policy,
10. evaluate retrieval and citation grounding before promotion.

That decomposition gives Teleon clear policy gates, retry boundaries,
fallback routes, and measurable success criteria.

## Honest Gaps

No packages were installed. No parsers, vector databases, OCR engines, cloud
resources, containers, paid APIs, or untrusted code were executed. These are
source-backed candidate actions only; adapters, fixtures, and harnesses still
need implementation.

Next research slice: official free/limited LLM endpoint due diligence with
quarantine.
