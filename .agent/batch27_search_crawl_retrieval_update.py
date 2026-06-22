#!/usr/bin/env python3
"""Append Batch 27 search, crawling, retrieval, indexing, and source-monitoring actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T00:19:42Z"
BATCH = 27
SLICE = "search, crawling, retrieval, indexing, and source-monitoring worker actions"
NEXT_SLICE = "observability, evals, benchmark, incident, telemetry, and runtime-health worker actions"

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
    ("ietf.rfc9309", "RFC 9309: Robots Exclusion Protocol", "https://www.rfc-editor.org/rfc/rfc9309", "IETF / RFC Editor", "Robots Exclusion Protocol rules, matching, status handling, caching, and crawler identification."),
    ("sitemaps.protocol", "Sitemaps XML Protocol", "https://www.sitemaps.org/protocol.html", "sitemaps.org", "Sitemap URL discovery, lastmod, priority, changefreq, sitemap index, and XML constraints."),
    ("ietf.rfc9111", "RFC 9111: HTTP Caching", "https://www.rfc-editor.org/rfc/rfc9111", "IETF / RFC Editor", "HTTP cache semantics for validators, freshness, stale responses, and revalidation."),
    ("ietf.rfc4287", "RFC 4287: Atom Syndication Format", "https://www.rfc-editor.org/rfc/rfc4287", "IETF / RFC Editor", "Atom feed and entry metadata for source monitoring and update detection."),
    ("w3c.websub", "WebSub", "https://www.w3.org/TR/websub/", "W3C", "W3C Recommendation for publisher-subscriber notifications around topic URLs and hubs."),
    ("scrapy.overview", "Scrapy at a glance", "https://docs.scrapy.org/en/latest/intro/overview.html", "Scrapy", "Official Scrapy overview for crawlers, selectors, item pipelines, feed exports, requests, and spiders."),
    ("scrapy.feed_exports", "Scrapy Feed exports", "https://docs.scrapy.org/en/latest/topics/feed-exports.html", "Scrapy", "Official Scrapy feed export documentation for item output serialization and storage."),
    ("crawlee.introduction", "Crawlee introduction", "https://crawlee.dev/js/docs/introduction", "Crawlee", "Official Crawlee docs for HTTP/browser crawling, request queues, storage, hooks, retries, and autoscaling."),
    ("playwright.page_api", "Playwright Page API", "https://playwright.dev/python/docs/api/class-page", "Playwright", "Official Playwright Page API for page navigation, events, screenshots, interaction, and browser-page control."),
    ("crawl4ai.docs", "Crawl4AI documentation", "https://docs.crawl4ai.com/", "Crawl4AI", "Official Crawl4AI docs for LLM-friendly crawling, markdown generation, cache modes, link/media extraction, and adaptive crawling."),
    ("trafilatura.docs", "Trafilatura documentation", "https://trafilatura.readthedocs.io/en/latest/", "Trafilatura", "Official Trafilatura docs for extracting text and metadata from web pages."),
    ("commoncrawl.get_started", "Common Crawl Get Started", "https://commoncrawl.org/get-started", "Common Crawl", "Official Common Crawl data access, crawl list, WARC/WAT/WET access, CDXJ, and HTTP/S3 access notes."),
    ("internetarchive.heritrix3", "internetarchive/heritrix3 wiki", "https://github.com/internetarchive/heritrix3/wiki", "Internet Archive", "Heritrix3 crawler wiki for archival crawling concepts and WARC-oriented web archiving."),
    ("apache_nutch.docs", "Apache Nutch Documentation", "https://nutch.apache.org/documentation/", "Apache Software Foundation", "Official Apache Nutch documentation landing page for web crawling resources."),
    ("elastic.search", "Elastic Search use case", "https://www.elastic.co/docs/solutions/search", "Elastic", "Elastic docs for search applications, relevance, full-text search, vector search, and search APIs."),
    ("opensearch.searching", "OpenSearch searching data", "https://docs.opensearch.org/latest/search-plugins/searching-data/index/", "OpenSearch", "OpenSearch docs for search, relevance, query DSL, aggregations, highlighting, and hybrid approaches."),
    ("lucene.core", "Apache Lucene Core", "https://lucene.apache.org/core/", "Apache Software Foundation", "Official Apache Lucene Core page for indexing and search library concepts."),
    ("meilisearch.docs", "Meilisearch documentation", "https://www.meilisearch.com/docs", "Meilisearch", "Official Meilisearch docs for full-text, semantic, hybrid, typo-tolerant search, indexing, ranking, and REST APIs."),
    ("typesense.docs", "Typesense documentation", "https://typesense.org/docs/", "Typesense", "Official Typesense docs for search engine overview, API versions, collections, schemas, and search APIs."),
    ("qdrant.overview", "Qdrant overview", "https://qdrant.tech/documentation/overview/", "Qdrant", "Official Qdrant overview for vector search, hybrid retrieval, payload indexes, collections, strict mode, and scaling."),
    ("milvus.overview", "What is Milvus", "https://milvus.io/docs/overview.md", "Milvus", "Official Milvus overview for vector database collections, indexes, search, and scaling concepts."),
    ("weaviate.docs", "Weaviate documentation", "https://docs.weaviate.io/weaviate", "Weaviate", "Official Weaviate documentation for vector database schema, collections, vectorizers, and search."),
    ("pgvector.repo", "pgvector/pgvector", "https://github.com/pgvector/pgvector", "pgvector", "Official pgvector repository for open-source vector similarity search in PostgreSQL."),
    ("haystack.intro", "Haystack introduction", "https://docs.haystack.deepset.ai/docs/intro", "Haystack", "Official Haystack docs for AI pipelines, components, document stores, retrieval, RAG, and evaluation."),
    ("llamaindex.framework", "LlamaIndex framework documentation", "https://developers.llamaindex.ai/python/framework/", "LlamaIndex", "Official LlamaIndex framework docs for RAG, indexing, loading, querying, retrievers, vector stores, and evaluation."),
    ("llamaindex.indexing", "LlamaIndex indexing", "https://developers.llamaindex.ai/python/framework/module_guides/indexing/", "LlamaIndex", "Official LlamaIndex indexing docs for nodes, indexes, document management, and retrieval preparation."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for i in range(max(0, 50 - total)):
        values[-1 - i] = 4
    return dict(zip(SCORE_FIELDS, values))


def source_entries() -> list[dict[str, object]]:
    return [
        {
            "source_id": sid,
            "title": title,
            "url": url,
            "publisher": publisher,
            "source_type": "github_readme" if "github.com" in url else "official_docs",
            "notes": notes,
        }
        for sid, title, url, publisher, notes in SOURCES
    ]


def contract(action_id: str, suffix: str) -> str:
    return "".join(word.capitalize() for word in re.split(r"[._-]+", action_id)) + suffix + ".v1"


def urls(*source_ids: str) -> list[str]:
    return [URLS[source_id] for source_id in source_ids]


def action(
    action_id: str,
    display_name: str,
    category: str,
    one_liner: str,
    problem: str,
    sources: list[str],
    success: list[str],
    receipt_fields: list[str],
    forbidden: list[str],
    runtime_classes: list[str],
    total_score: int,
    interfaces: list[str] | None = None,
    deterministic: str | None = None,
    fallback: str | None = None,
    idempotency: str | None = None,
    retry: str = "retry_read_only_fetch_search_or_index_worker_with_same_source_and_policy_hash",
    dlq: str = "dead_letter_unverifiable_disallowed_or_policy_blocked_source_after_retry_budget",
    openhubs: list[str] | None = None,
    implementations: list[str] | None = None,
    notes: str = "",
) -> dict[str, object]:
    return {
        "action_id": action_id,
        "display_name": display_name,
        "category": category,
        "one_liner": one_liner,
        "common_current_implementations": implementations or ["local_job", "queue_worker", "k8s_job", "cloud_function"],
        "agent_problem_it_solves": problem,
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": runtime_classes,
        "agent_interfaces": interfaces or ["MCP tool", "HTTP API", "CLI", "SDK"],
        "deterministic_first_path": deterministic or "validate_scope_then_collect_read_only_search_or_source_receipt",
        "fallback_path": fallback or "route_policy_sensitive_private_or_ambiguous_source_to_review",
        "success_criteria": success,
        "idempotency_strategy": idempotency or "source_set_hash + retrieval_policy_hash + runtime_config_hash",
        "retry_strategy": retry,
        "dlq_strategy": dlq,
        "security_policy": {"secrets_required": False, "forbidden": forbidden},
        "receipt_fields": receipt_fields,
        "openhubs": openhubs or ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHarnessHub"],
        "scores": score(total_score),
        "teleon_fit_score": total_score,
        "source_urls": sources,
        "integration_status": "candidate_adapter",
        "notes": notes,
    }


ACTIONS = [
    action("search.robots_txt_policy_receipt", "Robots.txt Policy Receipt", "security_compliance", "Fetch and evaluate robots.txt rules for a crawler product token with status, cache policy, matched group, allow/disallow decision, and sitemap hints.", "Agents need crawl-policy evidence before touching public sources or expanding a crawl frontier.", urls("ietf.rfc9309", "sitemaps.protocol", "scrapy.overview"), ["robots_status_recorded", "product_token_recorded", "matched_group_recorded", "allow_disallow_decision_recorded", "cache_policy_recorded"], ["host", "product_token", "robots_status", "matched_rule", "decision"], ["crawl_disallowed_path", "hide_robots_fetch_error", "use_fake_or_misleading_user_agent"], ["local_function", "cloud_function", "queue_worker", "k8s_job"], 50, deterministic="fetch_robots_txt_parse_matching_group_and_record_uri_decisions", idempotency="host + product_token + robots_etag_or_hash + path_set_hash"),
    action("search.sitemap_discovery_frontier_seed", "Sitemap Discovery Frontier Seed", "search_retrieval", "Parse sitemap indexes and URL sets into crawl frontier seeds with loc, lastmod, changefreq, priority, source sitemap hash, and depth policy.", "Agents need repeatable URL discovery without rediscovering the same site structure through ad hoc browsing.", urls("sitemaps.protocol", "ietf.rfc9309", "scrapy.overview"), ["sitemap_url_recorded", "url_count_recorded", "lastmod_recorded", "frontier_seed_hash_recorded", "robots_policy_checked"], ["sitemap_url", "sitemap_hash", "url_count", "lastmod_count", "frontier_hash"], ["crawl_sitemap_without_robots_check", "trust_priority_as_authority", "ignore_sitemap_index_limits"], ["local_job", "queue_worker", "k8s_job", "cloud_function"], 50, deterministic="parse_sitemap_index_and_urlset_into_deduplicated_frontier_seed", idempotency="sitemap_hash + robots_policy_hash + frontier_policy_hash"),
    action("search.http_conditional_fetch_receipt", "HTTP Conditional Fetch Receipt", "context_freshness", "Refresh a source URL with ETag, Last-Modified, Cache-Control, Age, status, content hash, and revalidation receipts.", "Agents need freshness evidence so they stop rereading unchanged sources and preserve stale warnings.", urls("ietf.rfc9111", "ietf.rfc9309"), ["etag_or_last_modified_recorded", "cache_control_recorded", "status_recorded", "content_hash_recorded", "freshness_decision_recorded"], ["url", "status_code", "etag", "last_modified", "content_hash"], ["refetch_unbounded_without_cache_policy", "treat_304_as_new_content", "hide_stale_or_warning_header"], ["local_function", "cloud_function", "queue_worker", "cron_worker"], 50, deterministic="send_conditional_request_and_record_revalidation_or_new_content_hash", idempotency="url + validator_hash + fetch_policy_hash"),
    action("search.feed_atom_entry_monitor", "Atom Feed Entry Monitor", "context_freshness", "Monitor Atom feeds for new or changed entries with feed ID, entry ID, updated timestamp, link, author, summary hash, and duplicate detection.", "Agents need structured source monitoring for blogs, docs, releases, and newsletters without scanning full sites every cycle.", urls("ietf.rfc4287", "ietf.rfc9111", "w3c.websub"), ["feed_id_recorded", "entry_ids_recorded", "updated_timestamps_recorded", "duplicate_keys_checked", "change_decision_recorded"], ["feed_url", "feed_id", "entry_count", "new_entry_count", "changed_entry_count"], ["index_feed_without_entry_ids", "ignore_html_security_notes", "drop_updated_timestamp"], ["local_job", "cron_worker", "queue_worker", "cloud_function"], 48, deterministic="parse_atom_feed_and_compare_entry_ids_updated_timestamps_and_hashes", idempotency="feed_url + feed_validator_hash + entry_id_set_hash"),
    action("search.websub_subscription_lifecycle_receipt", "WebSub Subscription Lifecycle Receipt", "workflow_orchestration", "Track WebSub subscription, verification challenge, topic URL, hub URL, lease seconds, callback scope, and notification receipts.", "Agents need event-driven source updates with subscription and callback evidence instead of blind polling.", urls("w3c.websub", "ietf.rfc4287"), ["topic_url_recorded", "hub_url_recorded", "lease_recorded", "verification_recorded", "notification_hash_recorded"], ["topic_url", "hub_url", "lease_seconds", "verification_status", "notification_count"], ["subscribe_to_private_topic_without_scope", "hide_callback_failure", "accept_notification_without_topic_match"], ["durable_workflow", "cloud_function", "queue_worker", "human_review"], 47, interfaces=["HTTP API", "webhook", "MCP tool", "dashboard action"], deterministic="record_subscription_verification_and_topic_notification_lifecycle", idempotency="topic_url + hub_url + callback_hash + lease_window"),
    action("search.source_change_diff_packet", "Source Change Diff Packet", "context_freshness", "Create source-change packets with old/new hashes, DOM/text/metadata diffs, stale markers, screenshots when available, and supersession decision.", "Agents need source-change evidence before refreshing context packs, RAG indexes, or claims.", urls("ietf.rfc9111", "playwright.page_api", "trafilatura.docs"), ["old_hash_recorded", "new_hash_recorded", "diff_summary_recorded", "source_handles_recorded", "decision_recorded"], ["url", "old_hash", "new_hash", "diff_hash", "decision"], ["overwrite_context_without_diff", "hide_removed_warning", "drop_source_handle"], ["local_function", "queue_worker", "cloud_function", "durable_workflow"], 50, deterministic="compare_old_and_new_source_snapshots_and_emit_diff_receipt", fallback="route_large_or_high_impact_diffs_to_human_review", idempotency="url + old_hash + new_hash + diff_policy_hash"),
    action("search.crawl_frontier_priority_scheduler", "Crawl Frontier Priority Scheduler", "workflow_orchestration", "Prioritize frontier URLs with robots decisions, sitemap lastmod, depth, domain budget, duplicate keys, retry history, and source value score.", "Agents need bounded crawl-frontier scheduling instead of unbounded site traversal.", urls("crawlee.introduction", "scrapy.overview", "sitemaps.protocol"), ["frontier_hash_recorded", "priority_fields_recorded", "domain_budget_recorded", "duplicate_keys_recorded", "retry_history_recorded"], ["frontier_hash", "queued_count", "domain_count", "duplicate_count", "retry_count"], ["ignore_domain_budget", "crawl_private_area", "retry_forever_without_dlq"], ["queue_worker", "keda_worker", "k8s_job", "local_job"], 49, interfaces=["queue command", "MCP tool", "HTTP API", "dashboard action"], deterministic="score_frontier_urls_with_policy_budget_duplicate_and_retry_receipts", idempotency="frontier_hash + scheduling_policy_hash + time_bucket"),
    action("search.scrapy_feed_export_manifest", "Scrapy Feed Export Manifest", "data_ingestion", "Record Scrapy item feed export format, URI, item count, field list, storage backend, overwrite policy, batch ID, and output hash.", "Agents need export manifests before treating spider output as a durable dataset.", urls("scrapy.feed_exports", "scrapy.overview"), ["export_uri_recorded", "format_recorded", "item_count_recorded", "field_list_recorded", "output_hash_recorded"], ["spider_name", "export_uri", "format", "item_count", "output_hash"], ["emit_items_without_source_url", "overwrite_export_without_manifest", "drop_validation_errors"], ["local_job", "queue_worker", "k8s_job", "cloud_function"], 48, deterministic="validate_spider_feed_export_and_record_manifest_hashes", idempotency="spider_name + export_uri + item_schema_hash + output_hash"),
    action("search.playwright_rendered_page_snapshot_receipt", "Playwright Rendered Page Snapshot Receipt", "browser_automation", "Capture rendered-page URL, navigation status, network events, console errors, screenshot hash, HTML/text hash, and viewport receipts.", "Agents need proof that JavaScript-heavy pages were actually rendered and inspected, not just fetched as empty HTML.", urls("playwright.page_api", "crawlee.introduction"), ["navigation_status_recorded", "screenshot_hash_recorded", "html_hash_recorded", "console_errors_recorded", "network_summary_recorded"], ["url", "status_code", "screenshot_hash", "html_hash", "console_error_count"], ["capture_private_session_without_scope", "hide_console_or_network_errors", "use_screenshot_without_url_receipt"], ["browser_worker", "local_job", "queue_worker", "k8s_job"], 50, deterministic="navigate_render_capture_screenshot_html_text_and_event_receipts", fallback="route_login_captcha_or_sensitive_page_to_review", idempotency="url + viewport_hash + browser_version + render_policy_hash"),
    action("search.crawl4ai_markdown_extraction_receipt", "Crawl4AI Markdown Extraction Receipt", "web_extraction", "Extract AI-ready markdown with cache mode, markdown strategy, link/media manifest, content selection, and crawl result receipts.", "Agents need compact web-page context with extraction settings and link/media evidence.", urls("crawl4ai.docs", "playwright.page_api", "trafilatura.docs"), ["cache_mode_recorded", "markdown_hash_recorded", "link_manifest_recorded", "media_manifest_recorded", "crawl_result_recorded"], ["url", "cache_mode", "markdown_hash", "link_count", "media_count"], ["treat_markdown_as_original", "drop_media_or_links", "crawl_private_page_without_scope"], ["local_job", "browser_worker", "queue_worker", "k8s_job"], 48, deterministic="crawl_page_and_emit_markdown_link_media_and_cache_receipts", fallback="route_dynamic_or_low_quality_extraction_to_rendered_snapshot_review", idempotency="url + extraction_config_hash + page_content_hash"),
    action("search.trafilatura_main_content_extract_receipt", "Trafilatura Main Content Extract Receipt", "web_extraction", "Extract main web content, title, metadata, date, author, language, comments policy, and text hash from noisy HTML.", "Agents need deterministic main-content extraction before summarizing or indexing pages.", urls("trafilatura.docs", "ietf.rfc9111"), ["text_hash_recorded", "metadata_recorded", "language_recorded", "date_recorded", "extraction_warnings_recorded"], ["url", "html_hash", "text_hash", "language", "warning_count"], ["index_nav_or_boilerplate_without_marker", "drop_extraction_warnings", "ignore_publication_date_uncertainty"], ["local_function", "local_job", "queue_worker", "cloud_function"], 48, deterministic="extract_main_content_metadata_and_text_hash_from_html_snapshot", fallback="route_low_text_density_or_metadata_conflict_to_review", idempotency="url + html_hash + extraction_config_hash"),
    action("search.commoncrawl_cdxj_lookup_receipt", "Common Crawl CDXJ Lookup Receipt", "search_retrieval", "Look up URL captures in Common Crawl-style indexes with crawl ID, timestamp, status, digest, WARC path, byte range, and media type receipts.", "Agents need public web archive evidence without recrawling old pages or guessing historical state.", urls("commoncrawl.get_started"), ["crawl_id_recorded", "timestamp_recorded", "status_recorded", "digest_recorded", "warc_path_recorded"], ["url", "crawl_id", "timestamp", "status_code", "warc_path"], ["treat_archive_capture_as_current_source", "fetch_mass_archive_without_budget", "ignore_robots_or_opt_out_policy"], ["local_function", "queue_worker", "k8s_job", "cloud_function"], 47, deterministic="lookup_archive_index_for_url_and_record_capture_metadata", idempotency="url + crawl_id + capture_timestamp"),
    action("search.warc_archive_fetch_parse_receipt", "WARC Archive Fetch Parse Receipt", "data_ingestion", "Fetch and parse WARC/WAT/WET-style archive records with record type, target URI, timestamp, headers, payload digest, and extraction decision.", "Agents need durable archive-record receipts before using historical web content as evidence.", urls("commoncrawl.get_started", "internetarchive.heritrix3", "apache_nutch.docs"), ["warc_path_recorded", "record_type_recorded", "target_uri_recorded", "timestamp_recorded", "payload_digest_recorded"], ["warc_path", "record_type", "target_uri", "timestamp", "payload_digest"], ["ignore_archive_terms_or_opt_out", "drop_record_timestamp", "mix_current_and_archived_content_without_marker"], ["local_job", "queue_worker", "k8s_job", "cloud_run_job"], 47, deterministic="fetch_declared_archive_record_and_emit_record_metadata_and_payload_digest", fallback="dead_letter_missing_digest_or_disallowed_archive_record", idempotency="warc_path + offset + length + payload_digest"),
    action("search.full_text_index_schema_receipt", "Full Text Index Schema Receipt", "embeddings_indexing", "Record full-text index schema, fields, analyzers, filters, ranking settings, shard/replica choices, and ingestion manifest.", "Agents need index schema receipts before writing documents to search engines or comparing search results.", urls("lucene.core", "elastic.search", "opensearch.searching", "meilisearch.docs", "typesense.docs"), ["index_schema_recorded", "field_list_recorded", "analyzers_recorded", "ranking_settings_recorded", "ingestion_manifest_recorded"], ["index_name", "schema_hash", "field_count", "analyzer_hash", "document_count"], ["index_without_schema_receipt", "hide_analyzer_change", "drop_failed_documents"], ["local_job", "queue_worker", "k8s_job", "cloud_function"], 50, deterministic="validate_index_schema_settings_and_ingestion_manifest_before_write", idempotency="index_name + schema_hash + ingestion_manifest_hash"),
    action("search.lucene_analyzer_token_filter_review", "Lucene Analyzer Token Filter Review", "data_validation", "Review analyzer chains, tokenizers, char filters, token filters, language settings, stop words, synonym maps, and sample token outputs.", "Agents need analyzer evidence because tokenization silently changes recall, precision, and ranking.", urls("lucene.core", "elastic.search", "opensearch.searching"), ["analyzer_chain_recorded", "sample_tokens_recorded", "synonym_hash_recorded", "stopword_policy_recorded", "decision_recorded"], ["analyzer_name", "tokenizer", "filter_count", "sample_token_hash", "decision"], ["change_analyzer_without_reindex_plan", "hide_synonym_change", "ignore_language_specific_tokenization"], ["local_function", "local_job", "queue_worker", "human_review"], 49, deterministic="run_sample_text_through_declared_analyzer_chain_and_record_token_outputs", fallback="route_analyzer_or_synonym_changes_to_relevance_review", idempotency="analyzer_config_hash + sample_set_hash + engine_version"),
    action("search.elasticsearch_relevance_query_profile_receipt", "Elasticsearch Relevance Query Profile Receipt", "benchmark_eval_harness", "Profile Elasticsearch-style relevance queries with query DSL hash, index version, ranking settings, explain/profile output, top-k, and latency.", "Agents need search-quality receipts before changing ranking or using top results as source truth.", urls("elastic.search", "lucene.core"), ["query_hash_recorded", "index_version_recorded", "top_k_recorded", "latency_recorded", "profile_output_recorded"], ["query_hash", "index_version", "top_k", "latency_ms", "result_hash"], ["change_ranking_without_eval", "hide_zero_result_query", "treat_top_hit_as_ground_truth"], ["local_function", "cloud_function", "queue_worker", "k8s_job"], 49, deterministic="execute_read_only_relevance_query_and_record_profile_result_receipt", fallback="route_zero_result_or_relevance_regression_to_review", idempotency="query_hash + index_version + ranking_config_hash"),
    action("search.opensearch_hybrid_query_receipt", "OpenSearch Hybrid Query Receipt", "search_retrieval", "Record hybrid lexical/vector query settings, query hash, model/index version, result fusion strategy, scores, top-k, and result-source handles.", "Agents need hybrid-search receipts so lexical and semantic evidence stay inspectable.", urls("opensearch.searching", "qdrant.overview", "elastic.search"), ["lexical_query_recorded", "vector_query_recorded", "fusion_strategy_recorded", "score_fields_recorded", "source_handles_recorded"], ["query_hash", "fusion_strategy", "top_k", "result_hash", "source_handle_count"], ["mix_scores_without_fusion_policy", "hide_embedding_model", "return_results_without_source_handles"], ["local_function", "cloud_function", "queue_worker", "k8s_job"], 49, deterministic="execute_hybrid_query_and_record_component_scores_fusion_and_sources", idempotency="query_hash + index_version + vector_model_hash + fusion_policy_hash"),
    action("search.meilisearch_index_task_receipt", "Meilisearch Index Task Receipt", "embeddings_indexing", "Track Meilisearch document update tasks, primary key, ranking rules, filterable/sortable attributes, embedder settings, task status, and update hash.", "Agents need index-task receipts because Meilisearch writes are asynchronous and settings affect relevance.", urls("meilisearch.docs"), ["task_uid_recorded", "primary_key_recorded", "ranking_rules_recorded", "settings_hash_recorded", "status_recorded"], ["index_uid", "task_uid", "status", "settings_hash", "document_count"], ["assume_async_task_succeeded", "hide_ranking_rule_change", "drop_failed_task_reason"], ["local_job", "queue_worker", "cloud_function", "k8s_job"], 47, deterministic="submit_or_review_index_update_task_and_record_status_settings_and_hashes", fallback="dead_letter_failed_or_timed_out_index_task", idempotency="index_uid + document_batch_hash + settings_hash"),
    action("search.typesense_collection_schema_sync_receipt", "Typesense Collection Schema Sync Receipt", "embeddings_indexing", "Sync Typesense collection schema, fields, facet/sort/index flags, default sorting field, aliases, and import result receipts.", "Agents need schema-sync receipts before treating Typesense collections as current search surfaces.", urls("typesense.docs", "meilisearch.docs"), ["collection_schema_recorded", "field_flags_recorded", "alias_recorded", "import_result_recorded", "schema_hash_recorded"], ["collection_name", "schema_hash", "field_count", "alias_count", "import_status"], ["import_without_schema_check", "change_facet_flags_without_review", "hide_failed_import_rows"], ["local_job", "queue_worker", "cloud_function", "k8s_job"], 47, deterministic="compare_declared_collection_schema_to_current_schema_and_record_import_receipt", idempotency="collection_name + schema_hash + import_manifest_hash"),
    action("search.vector_collection_payload_index_receipt", "Vector Collection Payload Index Receipt", "embeddings_indexing", "Record vector collection dimensions, distance metric, dense/sparse named vectors, payload indexes, strict-mode policy, shard/replica settings, and snapshot hash.", "Agents need vector-index receipts before retrieving, filtering, migrating, or comparing semantic search results.", urls("qdrant.overview", "milvus.overview", "weaviate.docs", "pgvector.repo"), ["vector_dimensions_recorded", "distance_metric_recorded", "payload_indexes_recorded", "strict_policy_recorded", "snapshot_hash_recorded"], ["collection_name", "dimension", "distance_metric", "payload_index_count", "snapshot_hash"], ["mix_embedding_dimensions", "filter_unindexed_payload_without_policy", "drop_collection_version"], ["local_job", "queue_worker", "k8s_job", "cloud_function"], 50, deterministic="inspect_vector_collection_schema_indexes_and_policy_before_retrieval_or_write", idempotency="collection_name + vector_schema_hash + payload_index_hash"),
    action("search.qdrant_hybrid_filter_retrieval_receipt", "Qdrant Hybrid Filter Retrieval Receipt", "search_retrieval", "Execute or review Qdrant-style dense/sparse/hybrid retrieval with payload filters, top-k, score thresholds, collection snapshot, and source handles.", "Agents need retrieval evidence that records embedding model, filters, scores, and source handles for every answer candidate.", urls("qdrant.overview", "haystack.intro", "llamaindex.framework"), ["collection_snapshot_recorded", "dense_sparse_config_recorded", "filter_recorded", "score_threshold_recorded", "source_handles_recorded"], ["query_hash", "collection_snapshot", "top_k", "result_count", "source_handle_count"], ["retrieve_without_source_handles", "mix_embedding_models_without_marker", "use_unindexed_filter_without_policy"], ["local_function", "cloud_function", "queue_worker", "k8s_job"], 50, deterministic="run_hybrid_vector_retrieval_with_filters_scores_and_source_receipts", idempotency="query_hash + collection_snapshot + embedding_model_hash + filter_hash"),
    action("search.pgvector_index_distance_policy_receipt", "pgvector Index Distance Policy Receipt", "data_validation", "Review pgvector column dimensions, distance operators, HNSW/IVFFlat index settings, probes/search parameters, and migration decision receipts.", "Agents need Postgres vector-search policy receipts before changing indexes or embedding dimensions.", urls("pgvector.repo", "qdrant.overview"), ["column_dimension_recorded", "distance_operator_recorded", "index_type_recorded", "search_parameters_recorded", "decision_recorded"], ["table_name", "column_name", "dimension", "index_type", "decision"], ["change_vector_dimension_without_migration", "mix_distance_metrics", "drop_recall_latency_eval"], ["local_function", "local_job", "queue_worker", "human_review"], 48, deterministic="inspect_pgvector_schema_index_and_search_policy_then_emit_decision", fallback="route_dimension_or_distance_metric_change_to_review", idempotency="table_column + vector_schema_hash + index_policy_hash"),
    action("search.milvus_collection_index_load_receipt", "Milvus Collection Index Load Receipt", "embeddings_indexing", "Record Milvus collection schema, partitions, index type, metric type, load state, segment stats, and search-readiness receipt.", "Agents need collection readiness evidence before executing vector search against large collections.", urls("milvus.overview", "qdrant.overview"), ["collection_schema_recorded", "partition_recorded", "index_type_recorded", "metric_type_recorded", "load_state_recorded"], ["collection_name", "partition_count", "index_type", "metric_type", "load_state"], ["search_unloaded_collection", "hide_index_build_failure", "mix_metric_types_without_marker"], ["local_job", "queue_worker", "k8s_job", "cloud_function"], 47, deterministic="inspect_collection_schema_index_metric_and_load_state_before_search", idempotency="collection_name + schema_hash + index_policy_hash + load_window"),
    action("search.weaviate_schema_vectorizer_receipt", "Weaviate Schema Vectorizer Receipt", "embeddings_indexing", "Record Weaviate collection/class schema, properties, vectorizer, generative settings, references, filters, and import readiness receipt.", "Agents need schema and vectorizer receipts before trusting Weaviate search or importing documents.", urls("weaviate.docs", "llamaindex.framework"), ["schema_recorded", "vectorizer_recorded", "properties_recorded", "references_recorded", "import_readiness_recorded"], ["collection_name", "schema_hash", "vectorizer", "property_count", "decision"], ["import_without_vectorizer_policy", "hide_reference_schema_change", "mix_vectorizers_without_marker"], ["local_job", "queue_worker", "k8s_job", "cloud_function"], 48, deterministic="inspect_weaviate_schema_vectorizer_and_import_readiness_before_write_or_query", fallback="route_vectorizer_or_reference_change_to_review", idempotency="collection_name + schema_hash + vectorizer_policy_hash"),
    action("search.rag_retrieval_evaluation_packet", "RAG Retrieval Evaluation Packet", "benchmark_eval_harness", "Evaluate retrieval with query set, expected source handles, top-k hits, recall/precision-style metrics, reranker settings, and failure examples.", "Agents need retrieval eval packets before promoting a retriever, index, chunking policy, or embedding model.", urls("haystack.intro", "llamaindex.framework", "llamaindex.indexing", "qdrant.overview"), ["query_set_recorded", "expected_sources_recorded", "top_k_hits_recorded", "metrics_recorded", "failure_examples_recorded"], ["eval_set_hash", "retriever_config_hash", "top_k", "metric_summary_hash", "decision"], ["promote_retriever_without_eval", "hide_failed_queries", "evaluate_without_source_handles"], ["local_job", "queue_worker", "k8s_job", "durable_workflow"], 50, deterministic="run_retrieval_eval_against_source_handle_ground_truth_and_record_metrics", fallback="block_promotion_and_route_failure_clusters_to_review", idempotency="eval_set_hash + retriever_config_hash + index_snapshot_hash"),
]

QUARANTINE = [
    {
        "item": "crawler or browser worker expands public or private URL frontier without robots, scope, user-agent, domain budget, retry, and DLQ receipts",
        "url": URLS["ietf.rfc9309"],
        "reason": "Unbounded crawling can violate site policy, overload sources, collect private data, and create unverifiable context.",
        "risk": "privacy",
        "safe_alternative": "Use robots policy receipts, sitemap-frontier receipts, domain budgets, retry limits, and review gates.",
    },
    {
        "item": "source refresh overwrites existing context or RAG chunks without conditional fetch, old/new hashes, diff packet, and supersession decision",
        "url": URLS["ietf.rfc9111"],
        "reason": "Freshness updates can silently erase warnings, removed text, conflicting claims, or source provenance.",
        "risk": "unsafe",
        "safe_alternative": "Use conditional-fetch receipts and source-change diff packets before context refresh.",
    },
    {
        "item": "rendered-page screenshots, markdown, or extracted main text used as source truth without URL, timestamp, browser/config, content hash, and extraction warnings",
        "url": URLS["playwright.page_api"],
        "reason": "Rendered pages and extraction tools are derived artifacts and can miss hidden state, console errors, boilerplate, or dynamic content.",
        "risk": "unsafe",
        "safe_alternative": "Use rendered snapshot, markdown extraction, and main-content extraction receipts with warnings and source handles.",
    },
    {
        "item": "search or vector index promoted after schema, analyzer, embedding model, dimension, ranking, or payload-filter change without index receipt and retrieval eval",
        "url": URLS["qdrant.overview"],
        "reason": "Small search-index changes can change recall, precision, latency, filtering behavior, and answer grounding.",
        "risk": "destructive",
        "safe_alternative": "Use schema/index receipts, analyzer reviews, vector-collection receipts, and RAG retrieval evaluation packets.",
    },
    {
        "item": "archive captures treated as current source state or used without crawl ID, timestamp, digest, WARC path, opt-out/terms review, and archived/current marker",
        "url": URLS["commoncrawl.get_started"],
        "reason": "Archive content is historical evidence, not current truth, and must be separated from live-source claims.",
        "risk": "unsafe",
        "safe_alternative": "Use Common Crawl/CDXJ and WARC archive receipts with timestamp and archive/current markers.",
    },
]


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def load_actions() -> list[dict[str, object]]:
    return [json.loads(line) for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text("\n".join(json.dumps(a, sort_keys=True) for a in actions) + "\n")
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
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
    marker = "## Batch 27 - Search, crawling, retrieval, indexing, and source monitoring"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(
            text.rstrip()
            + f"\n\n{marker}\n\n"
            + "Official sources used for robots and sitemap policy, HTTP freshness, feed/WebSub monitoring, crawler/browser workers, content extraction, archive lookup, full-text search, vector search, and RAG retrieval evaluation.\n\n"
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
        "robots policy receipt",
        "sitemap frontier seed",
        "HTTP conditional fetch receipt",
        "feed entry monitor",
        "WebSub subscription lifecycle",
        "source change diff packet",
        "crawl frontier priority scheduler",
        "rendered page snapshot receipt",
        "AI-ready markdown extraction receipt",
        "main content extraction receipt",
        "archive index lookup receipt",
        "WARC archive fetch parse receipt",
        "full-text index schema receipt",
        "analyzer token filter review",
        "relevance query profile receipt",
        "hybrid query receipt",
        "vector collection payload index receipt",
        "RAG retrieval evaluation packet",
    ]
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["source freshness monitoring workflow", "crawl frontier scheduling workflow", "search index promotion workflow", "retrieval evaluation promotion workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["conditional source fetch endpoint", "robots policy check endpoint", "search query receipt endpoint", "vector retrieval receipt endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["crawl frontier worker", "rendered page snapshot worker", "search index ingest worker", "vector index build worker", "retrieval eval worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["source-change summary review", "retrieval failure cluster analysis", "search relevance explanation", "crawler scope review"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["source monitor MCP tool", "crawl policy MCP tool", "search index MCP tool", "retrieval eval MCP tool"])
    write_json(ROOT / "catalog" / "search-crawl-retrieval-patterns.json", {"schema": "common-capability-actions.search_crawl_retrieval_patterns.v1", "patterns": patterns, "updated_at": NOW})


def top_actions(actions: list[dict[str, object]], n: int, predicate=lambda a: True) -> list[dict[str, object]]:
    return sorted([a for a in actions if predicate(a)], key=lambda a: (-int(a["teleon_fit_score"]), str(a["action_id"])))[:n]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text("# Top 50 Capability Actions\n\n" + "\n".join(f"{i}. `{a['action_id']}` - {a['display_name']} ({a['teleon_fit_score']}/50)" for i, a in enumerate(top_actions(actions, 50), 1)) + "\n")
    (reports / "top-20-agent-tools.md").write_text("# Top 20 Agent Tools\n\n" + "\n".join(f"{i}. `{a['action_id']}` - {a['one_liner']}" for i, a in enumerate(top_actions(actions, 20, lambda a: "MCP tool" in a.get("agent_interfaces", []) or "HTTP API" in a.get("agent_interfaces", [])), 1)) + "\n")
    (reports / "top-20-quick-demos.md").write_text("# Top 20 Quick Demos\n\n" + "\n".join(f"{i}. `{a['action_id']}` - {a['display_name']} ({', '.join(a.get('runtime_classes', [])[:3])})" for i, a in enumerate(top_actions(actions, 20, lambda a: "local_function" in a.get("runtime_classes", []) or "local_job" in a.get("runtime_classes", []) or "browser_worker" in a.get("runtime_classes", [])), 1)) + "\n")


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{a['action_id']}` ({a['teleon_fit_score']}/50): {a['one_liner']}" for a in ACTIONS)
    top_lines = "\n".join(f"- `{a['action_id']}` - {a['display_name']}" for a in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "search-crawl-retrieval-worker-actions.md").write_text(
        f"""# Search, Crawling, Retrieval, Indexing, And Source-Monitoring Worker Actions

Batch completed: `{NOW}`

This slice adds source-monitoring, crawler-policy, rendered-page snapshot,
content extraction, archive lookup, full-text indexing, vector indexing, hybrid
retrieval, and retrieval-evaluation actions.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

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
"""
    )


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(
        f"""# Executive Summary

Current status: twenty-seven bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 27 added search, crawling, retrieval, indexing, and source-monitoring
actions. High-fit additions include robots policy receipts, sitemap frontier
seeds, HTTP conditional fetch receipts, source-change diff packets, rendered
page snapshot receipts, full-text index schema receipts, vector collection
payload index receipts, hybrid retrieval receipts, and RAG retrieval evaluation
packets.

Strategic finding:

Teleon should treat crawling, search, and retrieval as governed evidence
pipelines. A stable CapabilityTask can swap crawler, browser, full-text search,
vector search, archive lookup, or RAG retrieval runtimes only when scope,
freshness, source handles, extraction warnings, schema/index receipts, and eval
evidence are preserved.

No packages were installed. No crawler, browser, search engine, vector store,
model provider, archive service, container, paid API, secret, or production
source was used by this batch.
"""
    )


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state["current_slice"] = SLICE
    state["last_batch_completed_at"] = NOW
    state["last_updated"] = NOW
    state["current_batch"] = BATCH
    state["catalog_entries"] = len(actions)
    state["capability_action_count"] = len(actions)
    state["source_count"] = source_count
    state["quarantine_count"] = quarantine_count
    state["next_slice"] = NEXT_SLICE
    state["batch_27"] = {
        "slice": SLICE,
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": "reports/search-crawl-retrieval-worker-actions.md",
        "source_focus": [
            "Robots, sitemaps, HTTP caching, Atom, and WebSub source-monitoring standards",
            "Scrapy, Crawlee, Playwright, Crawl4AI, Trafilatura, Common Crawl, Heritrix, and Nutch",
            "Elastic, OpenSearch, Lucene, Meilisearch, Typesense, Qdrant, Milvus, Weaviate, pgvector, Haystack, and LlamaIndex",
        ],
    }
    state["last_batch"] = {
        "batch": BATCH,
        "completed_at": NOW,
        "slice": SLICE,
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": state["batch_27"]["primary_report"],
        "source_focus": state["batch_27"]["source_focus"],
    }
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 27 - Search, crawling, retrieval, indexing, and source monitoring"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(
            text.rstrip()
            + f"""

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
- Added `catalog/search-crawl-retrieval-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/search-crawl-retrieval-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Source monitoring should emit freshness, validator, diff, and supersession
  receipts before refreshing context or indexes.
- Crawlers need robots, sitemap, user-agent, domain-budget, retry, and DLQ
  receipts before expanding a frontier.
- Search and vector indexes need schema, analyzer, ranking, embedding,
  dimension, payload-filter, and retrieval-eval receipts before promotion.
- Archive captures are historical evidence and need crawl ID, timestamp,
  digest, WARC path, and archived/current markers.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No package, crawler, browser, search engine, vector store, model provider,
  archive service, container, paid API, secret, or production source was called.

Next research slice: {NEXT_SLICE}.
"""
        )

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 27" not in status_text:
        status_path.write_text(
            status_text.rstrip()
            + f"""

## Batch 27

Completed search, crawling, retrieval, indexing, and source-monitoring worker
action research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/search-crawl-retrieval-worker-actions.md
```

New high-fit search/crawl/retrieval candidates:

- `search.robots_txt_policy_receipt`
- `search.sitemap_discovery_frontier_seed`
- `search.http_conditional_fetch_receipt`
- `search.source_change_diff_packet`
- `search.playwright_rendered_page_snapshot_receipt`
- `search.full_text_index_schema_receipt`
- `search.vector_collection_payload_index_receipt`
- `search.qdrant_hybrid_filter_retrieval_receipt`
- `search.rag_retrieval_evaluation_packet`

Next recommended slice:

```text
{NEXT_SLICE}
```
"""
        )


def main() -> None:
    actions = load_actions()
    canonical = {a["action_id"]: a for a in ACTIONS}
    updated_existing = 0
    for index, existing in enumerate(actions):
        candidate = canonical.get(existing["action_id"])
        if candidate is not None and existing != candidate:
            actions[index] = candidate
            updated_existing += 1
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
                "batch": BATCH,
                "entries": len(actions),
                "sources": source_count,
                "quarantine": quarantine_count,
                "new_actions": len(new_actions),
                "updated_existing": updated_existing,
                "new_sources": source_added,
                "new_quarantine": quarantine_added,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
