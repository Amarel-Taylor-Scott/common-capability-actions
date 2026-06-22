# Search, Crawling, Retrieval, Indexing, And Source-Monitoring Worker Actions

Batch completed: `2026-06-10T00:19:42Z`

This slice adds source-monitoring, crawler-policy, rendered-page snapshot,
content extraction, archive lookup, full-text indexing, vector indexing, hybrid
retrieval, and retrieval-evaluation actions.

## Sources

- RFC 9309: Robots Exclusion Protocol: https://www.rfc-editor.org/rfc/rfc9309
- Sitemaps XML Protocol: https://www.sitemaps.org/protocol.html
- RFC 9111: HTTP Caching: https://www.rfc-editor.org/rfc/rfc9111
- RFC 4287: Atom Syndication Format: https://www.rfc-editor.org/rfc/rfc4287
- WebSub: https://www.w3.org/TR/websub/
- Scrapy at a glance: https://docs.scrapy.org/en/latest/intro/overview.html
- Scrapy Feed exports: https://docs.scrapy.org/en/latest/topics/feed-exports.html
- Crawlee introduction: https://crawlee.dev/js/docs/introduction
- Playwright Page API: https://playwright.dev/python/docs/api/class-page
- Crawl4AI documentation: https://docs.crawl4ai.com/
- Trafilatura documentation: https://trafilatura.readthedocs.io/en/latest/
- Common Crawl Get Started: https://commoncrawl.org/get-started
- internetarchive/heritrix3 wiki: https://github.com/internetarchive/heritrix3/wiki
- Apache Nutch Documentation: https://nutch.apache.org/documentation/
- Elastic Search use case: https://www.elastic.co/docs/solutions/search
- OpenSearch searching data: https://docs.opensearch.org/latest/search-plugins/searching-data/index/
- Apache Lucene Core: https://lucene.apache.org/core/
- Meilisearch documentation: https://www.meilisearch.com/docs
- Typesense documentation: https://typesense.org/docs/
- Qdrant overview: https://qdrant.tech/documentation/overview/
- What is Milvus: https://milvus.io/docs/overview.md
- Weaviate documentation: https://docs.weaviate.io/weaviate
- pgvector/pgvector: https://github.com/pgvector/pgvector
- Haystack introduction: https://docs.haystack.deepset.ai/docs/intro
- LlamaIndex framework documentation: https://developers.llamaindex.ai/python/framework/
- LlamaIndex indexing: https://developers.llamaindex.ai/python/framework/module_guides/indexing/

## New Actions

- `search.robots_txt_policy_receipt` (50/50): Fetch and evaluate robots.txt rules for a crawler product token with status, cache policy, matched group, allow/disallow decision, and sitemap hints.
- `search.sitemap_discovery_frontier_seed` (50/50): Parse sitemap indexes and URL sets into crawl frontier seeds with loc, lastmod, changefreq, priority, source sitemap hash, and depth policy.
- `search.http_conditional_fetch_receipt` (50/50): Refresh a source URL with ETag, Last-Modified, Cache-Control, Age, status, content hash, and revalidation receipts.
- `search.feed_atom_entry_monitor` (48/50): Monitor Atom feeds for new or changed entries with feed ID, entry ID, updated timestamp, link, author, summary hash, and duplicate detection.
- `search.websub_subscription_lifecycle_receipt` (47/50): Track WebSub subscription, verification challenge, topic URL, hub URL, lease seconds, callback scope, and notification receipts.
- `search.source_change_diff_packet` (50/50): Create source-change packets with old/new hashes, DOM/text/metadata diffs, stale markers, screenshots when available, and supersession decision.
- `search.crawl_frontier_priority_scheduler` (49/50): Prioritize frontier URLs with robots decisions, sitemap lastmod, depth, domain budget, duplicate keys, retry history, and source value score.
- `search.scrapy_feed_export_manifest` (48/50): Record Scrapy item feed export format, URI, item count, field list, storage backend, overwrite policy, batch ID, and output hash.
- `search.playwright_rendered_page_snapshot_receipt` (50/50): Capture rendered-page URL, navigation status, network events, console errors, screenshot hash, HTML/text hash, and viewport receipts.
- `search.crawl4ai_markdown_extraction_receipt` (48/50): Extract AI-ready markdown with cache mode, markdown strategy, link/media manifest, content selection, and crawl result receipts.
- `search.trafilatura_main_content_extract_receipt` (48/50): Extract main web content, title, metadata, date, author, language, comments policy, and text hash from noisy HTML.
- `search.commoncrawl_cdxj_lookup_receipt` (47/50): Look up URL captures in Common Crawl-style indexes with crawl ID, timestamp, status, digest, WARC path, byte range, and media type receipts.
- `search.warc_archive_fetch_parse_receipt` (47/50): Fetch and parse WARC/WAT/WET-style archive records with record type, target URI, timestamp, headers, payload digest, and extraction decision.
- `search.full_text_index_schema_receipt` (50/50): Record full-text index schema, fields, analyzers, filters, ranking settings, shard/replica choices, and ingestion manifest.
- `search.lucene_analyzer_token_filter_review` (49/50): Review analyzer chains, tokenizers, char filters, token filters, language settings, stop words, synonym maps, and sample token outputs.
- `search.elasticsearch_relevance_query_profile_receipt` (49/50): Profile Elasticsearch-style relevance queries with query DSL hash, index version, ranking settings, explain/profile output, top-k, and latency.
- `search.opensearch_hybrid_query_receipt` (49/50): Record hybrid lexical/vector query settings, query hash, model/index version, result fusion strategy, scores, top-k, and result-source handles.
- `search.meilisearch_index_task_receipt` (47/50): Track Meilisearch document update tasks, primary key, ranking rules, filterable/sortable attributes, embedder settings, task status, and update hash.
- `search.typesense_collection_schema_sync_receipt` (47/50): Sync Typesense collection schema, fields, facet/sort/index flags, default sorting field, aliases, and import result receipts.
- `search.vector_collection_payload_index_receipt` (50/50): Record vector collection dimensions, distance metric, dense/sparse named vectors, payload indexes, strict-mode policy, shard/replica settings, and snapshot hash.
- `search.qdrant_hybrid_filter_retrieval_receipt` (50/50): Execute or review Qdrant-style dense/sparse/hybrid retrieval with payload filters, top-k, score thresholds, collection snapshot, and source handles.
- `search.pgvector_index_distance_policy_receipt` (48/50): Review pgvector column dimensions, distance operators, HNSW/IVFFlat index settings, probes/search parameters, and migration decision receipts.
- `search.milvus_collection_index_load_receipt` (47/50): Record Milvus collection schema, partitions, index type, metric type, load state, segment stats, and search-readiness receipt.
- `search.weaviate_schema_vectorizer_receipt` (48/50): Record Weaviate collection/class schema, properties, vectorizer, generative settings, references, filters, and import readiness receipt.
- `search.rag_retrieval_evaluation_packet` (50/50): Evaluate retrieval with query set, expected source handles, top-k hits, recall/precision-style metrics, reranker settings, and failure examples.

## Highest-Fit Candidates

- `search.full_text_index_schema_receipt` - Full Text Index Schema Receipt
- `search.http_conditional_fetch_receipt` - HTTP Conditional Fetch Receipt
- `search.playwright_rendered_page_snapshot_receipt` - Playwright Rendered Page Snapshot Receipt
- `search.qdrant_hybrid_filter_retrieval_receipt` - Qdrant Hybrid Filter Retrieval Receipt
- `search.rag_retrieval_evaluation_packet` - RAG Retrieval Evaluation Packet
- `search.robots_txt_policy_receipt` - Robots.txt Policy Receipt
- `search.sitemap_discovery_frontier_seed` - Sitemap Discovery Frontier Seed
- `search.source_change_diff_packet` - Source Change Diff Packet
- `search.vector_collection_payload_index_receipt` - Vector Collection Payload Index Receipt
- `search.crawl_frontier_priority_scheduler` - Crawl Frontier Priority Scheduler
- `search.elasticsearch_relevance_query_profile_receipt` - Elasticsearch Relevance Query Profile Receipt
- `search.lucene_analyzer_token_filter_review` - Lucene Analyzer Token Filter Review

## Teleon Takeaways

- Crawl output should not be trusted unless robots policy, sitemap/source
  discovery, domain budgets, retries, and extraction receipts are preserved.
- Source monitoring needs conditional fetches, feed/WebSub support, old/new
  hashes, diff packets, and supersession decisions before context refresh.
- Rendered pages, markdown, and main-content text are derived artifacts. They
  need URL, timestamp, browser/config, content hash, screenshot or extraction
  hash, and warning receipts.
- Search and vector indexes are runtime adapters. Schema, analyzers, ranking,
  embedding model, vector dimensions, payload filters, and retrieval evals are
  promotion gates.
- Archive captures are historical evidence and must be marked separately from
  current-source evidence.

## Honest Gaps

- No package was installed and no crawler, browser, search engine, vector
  store, model provider, archive service, container, paid API, secret, or
  production source was executed or called.
- Public official docs and READMEs were used as source context for candidate
  capability design, not as proof that any local crawler, search engine, vector
  database, or retrieval framework is installed or configured.
