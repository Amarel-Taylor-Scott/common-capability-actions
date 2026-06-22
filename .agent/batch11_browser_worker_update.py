#!/usr/bin/env python3
"""Append Batch 11 browser automation, crawling, extraction, and visual QA artifacts."""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T17:04:11Z"


def score(total: int) -> dict[str, int]:
    fields = [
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
    values = [5] * 10
    for i in range(50 - total):
        values[-1 - i] = 4
    return dict(zip(fields, values))


SOURCES = [
    ("playwright.screenshots", "Screenshots", "https://playwright.dev/docs/screenshots", "Microsoft Playwright", "Official Playwright screenshot guide for page, full-page, buffer, and element screenshots."),
    ("playwright.visual", "Visual comparisons", "https://playwright.dev/docs/test-snapshots", "Microsoft Playwright", "Official Playwright visual comparison and snapshot testing documentation."),
    ("playwright.trace", "Trace Viewer", "https://playwright.dev/docs/trace-viewer", "Microsoft Playwright", "Official Playwright trace viewer docs for traces, screenshots, DOM snapshots, console, and network evidence."),
    ("playwright.network", "Network", "https://playwright.dev/docs/network", "Microsoft Playwright", "Official Playwright network monitoring, interception, mocking, response waiting, and WebSocket inspection docs."),
    ("playwright.assertions", "Assertions", "https://playwright.dev/docs/test-assertions", "Microsoft Playwright", "Official Playwright auto-retrying assertion docs."),
    ("playwright.accessibility", "Accessibility testing", "https://playwright.dev/docs/accessibility-testing", "Microsoft Playwright", "Official Playwright accessibility testing docs using axe-core/playwright."),
    ("playwright.api_request_context", "APIRequestContext", "https://playwright.dev/docs/api/class-apirequestcontext", "Microsoft Playwright", "Official Playwright APIRequestContext reference for isolated HTTP/API requests and response receipts."),
    ("playwright.downloads", "Downloads", "https://playwright.dev/docs/downloads", "Microsoft Playwright", "Official Playwright downloads guide."),
    ("playwright.page_pdf", "Page PDF API", "https://playwright.dev/docs/api/class-page#page-pdf", "Microsoft Playwright", "Official Playwright Page PDF API reference."),
    ("puppeteer.screenshots", "Screenshots", "https://pptr.dev/guides/screenshots", "Google Chrome Puppeteer", "Official Puppeteer screenshot guide."),
    ("puppeteer.page_interactions", "Page interactions", "https://pptr.dev/guides/page-interactions", "Google Chrome Puppeteer", "Official Puppeteer page interaction guide."),
    ("selenium.waits", "Waiting Strategies", "https://www.selenium.dev/documentation/webdriver/waits/", "Selenium", "Official Selenium waits documentation for implicit and explicit wait patterns."),
    ("selenium.windows", "Working with windows and tabs", "https://www.selenium.dev/documentation/webdriver/interactions/windows/", "Selenium", "Official Selenium window and tab interaction docs."),
    ("crawlee.introduction", "Crawlee Introduction", "https://crawlee.dev/js/docs/introduction", "Apify Crawlee", "Official Crawlee introduction covering HTTP crawling, browser crawling, queues, retries, and storage."),
    ("scrapy.overview", "Scrapy at a glance", "https://docs.scrapy.org/en/latest/intro/overview.html", "Scrapy", "Official Scrapy overview for crawling, extraction, feed exports, politeness, and robots support."),
    ("scrapy.request_response", "Requests and Responses", "https://docs.scrapy.org/en/latest/topics/request-response.html", "Scrapy", "Official Scrapy Request and Response API documentation."),
    ("scrapy.autothrottle", "AutoThrottle extension", "https://docs.scrapy.org/en/latest/topics/autothrottle.html", "Scrapy", "Official Scrapy AutoThrottle extension documentation."),
    ("chrome.cdp", "Chrome DevTools Protocol", "https://chromedevtools.github.io/devtools-protocol/", "Chrome DevTools", "Official Chrome DevTools Protocol documentation."),
    ("lighthouseci.configuration", "Lighthouse CI configuration", "https://github.com/GoogleChrome/lighthouse-ci/blob/main/docs/configuration.md", "GoogleChrome/lighthouse-ci", "Official Lighthouse CI configuration documentation."),
    ("axe_core.readme", "axe-core README", "https://github.com/dequelabs/axe-core/blob/develop/README.md", "Deque axe-core", "Official axe-core README for automated accessibility testing."),
    ("google.robots.intro", "Introduction to robots.txt", "https://developers.google.com/search/docs/crawling-indexing/robots/intro", "Google Search Central", "Official Google Search Central robots.txt introduction and crawler guidance."),
]


def source_entries() -> list[dict[str, object]]:
    return [
        {
            "source_id": sid,
            "title": title,
            "url": url,
            "publisher": publisher,
            "source_type": "official_docs" if "github.com" not in url else "github_readme",
            "notes": notes,
        }
        for sid, title, url, publisher, notes in SOURCES
    ]


def action(
    action_id: str,
    display_name: str,
    category: str,
    one_liner: str,
    implementations: list[str],
    problem: str,
    input_contract: str,
    output_contract: str,
    runtime_classes: list[str],
    interfaces: list[str],
    deterministic: str,
    fallback: str,
    success: list[str],
    idempotency: str,
    retry: str,
    dlq: str,
    security: dict[str, object],
    receipt_fields: list[str],
    openhubs: list[str],
    total_score: int,
    sources: list[str],
    notes: str,
) -> dict[str, object]:
    return {
        "action_id": action_id,
        "display_name": display_name,
        "category": category,
        "one_liner": one_liner,
        "common_current_implementations": implementations,
        "agent_problem_it_solves": problem,
        "input_contract": input_contract,
        "output_contract": output_contract,
        "runtime_classes": runtime_classes,
        "agent_interfaces": interfaces,
        "deterministic_first_path": deterministic,
        "fallback_path": fallback,
        "success_criteria": success,
        "idempotency_strategy": idempotency,
        "retry_strategy": retry,
        "dlq_strategy": dlq,
        "security_policy": security,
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
        "browser.public_page_render_snapshot",
        "Public Page Render Snapshot",
        "browser_automation",
        "Render an authorized public URL in a browser worker and emit DOM, title, text, screenshot, network, timing, and source-hash receipts.",
        ["browser_worker", "k8s_job", "queue_worker", "cloud_run_job"],
        "Agents need a repeatable page-open receipt before reasoning about dynamic public pages.",
        "PublicPageRenderSnapshotRequest.v1",
        "PublicPageRenderSnapshotReceipt.v1",
        ["browser_worker", "k8s_job", "queue_worker", "cloud_run_job", "local_job"],
        ["HTTP API", "MCP tool", "CLI", "queue command"],
        "playwright_or_puppeteer_render_with_fixed_viewport_timeout_and_artifact_hashes",
        "fallback_to_http_fetch_when_js_rendering_is_not_required",
        ["url_allowed", "status_code_recorded", "dom_hash_present", "screenshot_hash_present", "network_summary_present"],
        "normalized_url + viewport + browser_version + render_policy_version",
        "retry_render_with_same_policy_until_budget_exhausted",
        "dead_letter_blocked_url_timeout_or_unstable_render_after_budget",
        {"secrets_required": False, "forbidden": ["private_page_scrape", "login_bypass", "robots_or_terms_bypass"]},
        ["url", "fetched_at", "browser", "viewport", "status_code", "dom_hash", "screenshot_hash", "network_count"],
        ["OpenToolsHub", "OpenReceiptHub", "OpenContextHub", "OpenVerificationHub"],
        50,
        ["https://playwright.dev/docs/screenshots", "https://playwright.dev/docs/trace-viewer", "https://crawlee.dev/js/docs/introduction"],
        "Core browser-worker receipt for public dynamic pages.",
    ),
    action(
        "browser.full_page_screenshot_receipt",
        "Full Page Screenshot Receipt",
        "browser_automation",
        "Capture a full-page screenshot with viewport, browser version, clip policy, file hash, and redaction status.",
        ["browser_worker", "ci_job", "k8s_job", "queue_worker"],
        "Agents can inspect rendered pages with evidence instead of relying on guessed DOM text.",
        "FullPageScreenshotReceiptRequest.v1",
        "FullPageScreenshotReceipt.v1",
        ["browser_worker", "local_job", "k8s_job", "queue_worker"],
        ["HTTP API", "MCP tool", "CLI"],
        "capture_full_page_screenshot_with_fixed_browser_viewport_and_hash",
        "capture_viewport_screenshot_when_page_height_exceeds_limit",
        ["url_allowed", "viewport_recorded", "full_page_flag_recorded", "image_hash_present", "redaction_status_present"],
        "normalized_url + viewport + full_page + browser_version",
        "retry_with_same_viewport_and_timeout_budget",
        "dead_letter_image_too_large_or_navigation_timeout",
        {"secrets_required": False, "forbidden": ["store_sensitive_screenshot_without_redaction", "screenshot_private_account_page"]},
        ["url", "browser", "viewport", "full_page", "image_path", "image_hash", "redaction_status"],
        ["OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub", "OpenToolsHub"],
        48,
        ["https://playwright.dev/docs/screenshots", "https://pptr.dev/guides/screenshots"],
        "A quick local demo can use public fixture pages only.",
    ),
    action(
        "browser.element_screenshot_receipt",
        "Element Screenshot Receipt",
        "browser_automation",
        "Capture a screenshot of a selected element with locator, bounding box, visibility assertion, and artifact hash.",
        ["browser_worker", "ci_job", "queue_worker"],
        "Agents need focused evidence for buttons, email rows, cards, dialogs, and data widgets without over-capturing the page.",
        "ElementScreenshotReceiptRequest.v1",
        "ElementScreenshotReceipt.v1",
        ["browser_worker", "local_job", "queue_worker"],
        ["HTTP API", "MCP tool", "CLI"],
        "resolve_locator_wait_for_visibility_capture_element_screenshot",
        "fallback_to_full_page_screenshot_with_highlighted_locator_when_element_capture_fails",
        ["locator_present", "element_visible", "bounding_box_recorded", "image_hash_present"],
        "normalized_url + locator + viewport + browser_version",
        "retry_after_auto_wait_or_locator_refresh",
        "dead_letter_locator_missing_or_multiple_matches_without_policy",
        {"secrets_required": False, "forbidden": ["capture_sensitive_element_without_redaction", "guess_locator_after_repeated_failure"]},
        ["url", "locator", "bounding_box", "visible", "image_hash", "fallback_used"],
        ["OpenReceiptHub", "OpenReviewHub", "OpenHarnessHub"],
        47,
        ["https://playwright.dev/docs/screenshots", "https://playwright.dev/docs/test-assertions"],
        "Useful for proving an agent actually opened and inspected a target element.",
    ),
    action(
        "browser.visual_diff_assertion",
        "Visual Diff Assertion",
        "benchmark_eval_harness",
        "Compare screenshots against approved baselines with diff thresholds, deterministic style rules, environment metadata, and review routing.",
        ["ci_job", "browser_worker", "k8s_job", "queue_worker"],
        "Agents need visual regression receipts before claiming a rendered UI or page monitor is unchanged.",
        "VisualDiffAssertionRequest.v1",
        "VisualDiffAssertionReceipt.v1",
        ["local_job", "ci_job", "browser_worker", "k8s_job"],
        ["CLI", "HTTP API", "MCP tool"],
        "render_current_screenshot_compare_against_versioned_baseline_with_thresholds",
        "route_to_human_review_when_diff_exceeds_threshold_or_baseline_missing",
        ["baseline_hash_present", "actual_hash_present", "diff_metric_present", "threshold_recorded", "environment_recorded"],
        "baseline_hash + url_or_test_id + viewport + browser_version + style_policy",
        "retry_render_for_known_flake_budget_before_final_diff",
        "dead_letter_missing_baseline_or_unstable_two_pass_render",
        {"secrets_required": False, "forbidden": ["auto_update_baseline_without_review", "ignore_browser_environment_delta"]},
        ["test_id", "baseline_hash", "actual_hash", "diff_pixels", "threshold", "browser", "review_required"],
        ["OpenBenchmarkHub", "OpenHarnessHub", "OpenReceiptHub", "OpenVerificationHub"],
        50,
        ["https://playwright.dev/docs/test-snapshots", "https://github.com/GoogleChrome/lighthouse-ci/blob/main/docs/configuration.md"],
        "High-value harness action for visual QA and live-page monitoring.",
    ),
    action(
        "browser.dom_text_extract_schema",
        "DOM Text Extract Schema",
        "structured_extraction",
        "Extract visible text, selected attributes, headings, links, and timestamps from rendered DOM into a typed schema with source handles.",
        ["browser_worker", "local_function", "queue_worker", "cloud_function"],
        "Agents need compact structured observations from dynamic pages without repeatedly reading screenshots or raw HTML.",
        "DOMTextExtractSchemaRequest.v1",
        "DOMTextExtractSchemaReceipt.v1",
        ["browser_worker", "local_function", "queue_worker", "cloud_function"],
        ["HTTP API", "MCP tool", "CLI", "SDK"],
        "render_page_then_extract_visible_text_and_selected_dom_fields_against_schema",
        "fallback_to_static_http_html_parse_when_page_is_not_dynamic",
        ["schema_version_present", "visible_text_hash_present", "source_handles_present", "extraction_count_recorded"],
        "normalized_url + selector_set_hash + schema_version + render_policy",
        "retry_extraction_after_render_wait_policy",
        "dead_letter_schema_violation_or_source_disallowed",
        {"secrets_required": False, "forbidden": ["extract_private_page_text", "drop_source_handles", "scrape_disallowed_sections"]},
        ["url", "schema_version", "selector_hash", "record_count", "text_hash", "source_handles_hash"],
        ["OpenContextHub", "OpenToolsHub", "OpenReceiptHub", "OpenEnrichmentHub"],
        49,
        ["https://playwright.dev/docs/test-assertions", "https://docs.scrapy.org/en/latest/intro/overview.html", "https://docs.scrapy.org/en/latest/topics/request-response.html"],
        "Turns browser observations into reusable Teleon context records.",
    ),
    action(
        "browser.link_discovery_crawl_queue",
        "Link Discovery Crawl Queue",
        "search_retrieval",
        "Discover, normalize, deduplicate, prioritize, and enqueue public links from pages, sitemaps, and allowed crawl seeds.",
        ["crawler_worker", "queue_worker", "k8s_job", "cron_worker"],
        "Agents need bounded link discovery instead of unbounded spidering or repeated search queries.",
        "LinkDiscoveryCrawlQueueRequest.v1",
        "LinkDiscoveryCrawlQueueReceipt.v1",
        ["queue_worker", "k8s_job", "cron_worker", "browser_worker"],
        ["queue command", "HTTP API", "MCP tool", "CLI"],
        "extract_allowed_links_normalize_dedupe_and_enqueue_with_depth_budget",
        "fallback_to_static_link_extract_when_browser_render_is_not_required",
        ["seed_url_allowed", "robots_policy_checked", "depth_budget_recorded", "dedupe_count_recorded", "queued_count_recorded"],
        "seed_url + crawl_policy_version + depth + normalized_link_hash",
        "retry_failed_link_fetches_with_per_domain_budget",
        "dead_letter_seed_disallowed_or_queue_budget_exceeded",
        {"secrets_required": False, "forbidden": ["unbounded_crawl", "private_site_spider", "robots_bypass"]},
        ["seed_url", "policy_version", "depth", "discovered_count", "queued_count", "dedupe_hash"],
        ["OpenContextHub", "OpenToolsHub", "OpenReceiptHub", "OpenStateHub"],
        48,
        ["https://crawlee.dev/js/docs/introduction", "https://docs.scrapy.org/en/latest/intro/overview.html", "https://developers.google.com/search/docs/crawling-indexing/robots/intro"],
        "Crawler queues are a natural Teleon stateful worker boundary.",
    ),
    action(
        "browser.robots_policy_check",
        "Robots Policy Check",
        "security_compliance",
        "Fetch and evaluate robots.txt/crawl policy before crawling or browser-rendering public URLs, recording allow/deny and crawl-delay context.",
        ["local_function", "cloud_function", "queue_worker", "crawler_worker"],
        "Agents need a hard preflight that prevents accidental normalization of disallowed crawl behavior.",
        "RobotsPolicyCheckRequest.v1",
        "RobotsPolicyCheckReceipt.v1",
        ["local_function", "cloud_function", "queue_worker", "browser_worker"],
        ["HTTP API", "MCP tool", "CLI", "SDK"],
        "fetch_robots_and_apply_policy_to_normalized_url_and_user_agent",
        "deny_or_route_to_review_when_policy_is_missing_ambiguous_or_disallowed",
        ["robots_url_recorded", "user_agent_recorded", "decision_present", "policy_hash_present"],
        "origin + user_agent + robots_hash + target_path",
        "retry_robots_fetch_with_cache_and_backoff",
        "dead_letter_unreachable_robots_when_policy_requires_preflight",
        {"secrets_required": False, "forbidden": ["ignore_disallow", "treat_robots_as_authorization", "crawl_private_content"]},
        ["target_url", "robots_url", "user_agent", "decision", "policy_hash", "checked_at"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub", "OpenContextHub"],
        50,
        ["https://developers.google.com/search/docs/crawling-indexing/robots/intro", "https://docs.scrapy.org/en/latest/intro/overview.html"],
        "Robots is not security, but it is still a required crawl governance receipt.",
    ),
    action(
        "browser.crawl_politeness_throttle",
        "Crawl Politeness Throttle",
        "workflow_orchestration",
        "Apply per-origin concurrency, delay, retry, auto-throttle, and budget limits before fetching or rendering public pages.",
        ["crawler_worker", "queue_worker", "k8s_job", "cron_worker"],
        "Agents need rate and concurrency controls so research loops do not overload public sources.",
        "CrawlPolitenessThrottleRequest.v1",
        "CrawlPolitenessThrottleReceipt.v1",
        ["queue_worker", "k8s_job", "cron_worker", "browser_worker"],
        ["queue command", "HTTP API", "MCP tool"],
        "enforce_per_origin_budget_delay_concurrency_and_retry_policy",
        "pause_queue_or_route_to_review_when_origin_budget_is_exhausted",
        ["origin_recorded", "concurrency_limit_applied", "delay_applied", "budget_remaining_recorded"],
        "origin + crawl_policy_version + time_bucket",
        "retry_after_scheduled_delay_not_immediate_loop",
        "dead_letter_policy_missing_or_budget_exhausted",
        {"secrets_required": False, "forbidden": ["proxy_evasion_to_bypass_limits", "ignore_origin_budget", "unbounded_retry"]},
        ["origin", "policy_version", "delay_ms", "concurrency_limit", "budget_remaining", "decision"],
        ["OpenOptimizationHub", "OpenHardeningHub", "OpenReceiptHub", "OpenStateHub"],
        49,
        ["https://docs.scrapy.org/en/latest/intro/overview.html", "https://docs.scrapy.org/en/latest/topics/autothrottle.html", "https://crawlee.dev/js/docs/introduction"],
        "Essential for safe always-on research agents.",
    ),
    action(
        "browser.network_request_capture",
        "Network Request Capture",
        "context_verification",
        "Capture page request/response metadata, status codes, selected headers, resource types, and timing without storing sensitive payloads.",
        ["browser_worker", "ci_job", "queue_worker", "k8s_job"],
        "Agents need proof of what a page actually loaded, redirected, or called during a browser run.",
        "NetworkRequestCaptureRequest.v1",
        "NetworkRequestCaptureReceipt.v1",
        ["browser_worker", "local_job", "k8s_job", "queue_worker"],
        ["HTTP API", "MCP tool", "CLI"],
        "subscribe_to_browser_request_response_events_and_store_redacted_metadata",
        "fallback_to_api_request_context_for_static_endpoint_checks",
        ["request_count_recorded", "status_summary_present", "redaction_policy_present", "sensitive_headers_redacted"],
        "normalized_url + viewport + network_policy_version + browser_version",
        "retry_navigation_under_same_network_policy",
        "dead_letter_payload_capture_requested_without_redaction_policy",
        {"secrets_required": False, "forbidden": ["store_auth_headers", "store_cookies", "capture_private_payloads_without_redaction"]},
        ["url", "request_count", "response_count", "status_summary", "redaction_policy", "network_hash"],
        ["OpenReceiptHub", "OpenVerificationHub", "OpenContextHub", "OpenHardeningHub"],
        49,
        ["https://playwright.dev/docs/network", "https://playwright.dev/docs/trace-viewer", "https://chromedevtools.github.io/devtools-protocol/"],
        "Good evidence primitive for page monitors and QA harnesses.",
    ),
    action(
        "browser.har_mock_replay_gate",
        "HAR Mock Replay Gate",
        "benchmark_eval_harness",
        "Gate browser tests or agent browser flows against approved network mocks/HAR-like fixtures with request coverage and live-call detection.",
        ["ci_job", "browser_worker", "local_job", "queue_worker"],
        "Agents need deterministic browser tests that prove whether a flow used approved mocks or leaked to live services.",
        "HARMockReplayGateRequest.v1",
        "HARMockReplayGateReceipt.v1",
        ["ci_job", "browser_worker", "local_job", "queue_worker"],
        ["CLI", "HTTP API", "MCP tool"],
        "route_network_requests_against_approved_fixture_and_record_unmatched_calls",
        "route_unmatched_requests_to_review_or_block_live_call",
        ["fixture_hash_present", "unmatched_request_count_recorded", "live_call_policy_enforced", "decision_present"],
        "fixture_hash + browser_test_id + route_policy_version",
        "retry_only_fixture_lookup_not_live_external_call",
        "dead_letter_missing_fixture_or_unapproved_live_call",
        {"secrets_required": False, "forbidden": ["allow_live_payment_or_email_call_in_test", "silently_fallback_to_live_api"]},
        ["test_id", "fixture_hash", "matched_count", "unmatched_count", "live_call_blocked", "decision"],
        ["OpenHarnessHub", "OpenBenchmarkHub", "OpenReceiptHub", "OpenHardeningHub"],
        47,
        ["https://playwright.dev/docs/network", "https://playwright.dev/docs/api/class-apirequestcontext", "https://github.com/GoogleChrome/lighthouse-ci/blob/main/docs/configuration.md"],
        "Useful for deterministic browser harnesses and agent safety tests.",
    ),
    action(
        "browser.websocket_frame_capture",
        "WebSocket Frame Capture",
        "context_verification",
        "Capture WebSocket open/close events and redacted frame metadata for pages that update live without full reloads.",
        ["browser_worker", "queue_worker", "k8s_job"],
        "Agents monitoring live dashboards need receipts for stream updates, not just initial DOM state.",
        "WebSocketFrameCaptureRequest.v1",
        "WebSocketFrameCaptureReceipt.v1",
        ["browser_worker", "queue_worker", "k8s_job"],
        ["HTTP API", "MCP tool", "queue command"],
        "subscribe_to_websocket_events_and_store_redacted_frame_metadata",
        "fallback_to_periodic_dom_diff_when_websocket_payloads_are_sensitive_or_unavailable",
        ["websocket_url_recorded", "frame_count_recorded", "redaction_policy_present", "duration_recorded"],
        "url + websocket_url + capture_window + redaction_policy_version",
        "retry_connection_under_capture_window_budget",
        "dead_letter_unredacted_payload_capture_requested_or_stream_never_opens",
        {"secrets_required": False, "forbidden": ["store_sensitive_frame_payloads", "connect_to_private_stream_without_authz"]},
        ["url", "websocket_url", "capture_started_at", "duration_ms", "frame_count", "redaction_policy"],
        ["OpenStateHub", "OpenReceiptHub", "OpenVerificationHub", "OpenContextHub"],
        46,
        ["https://playwright.dev/docs/network", "https://chromedevtools.github.io/devtools-protocol/"],
        "Relevant for continuously updating live pages and browser monitors.",
    ),
    action(
        "browser.form_flow_dry_run",
        "Form Flow Dry Run",
        "browser_automation",
        "Exercise form-filling workflows against fixtures, staging pages, or no-submit mode and emit field, validation, and submit-intent receipts.",
        ["browser_worker", "ci_job", "local_job", "queue_worker"],
        "Agents need to test form flows without accidentally submitting external actions.",
        "FormFlowDryRunRequest.v1",
        "FormFlowDryRunReceipt.v1",
        ["browser_worker", "local_job", "ci_job", "human_review"],
        ["CLI", "HTTP API", "MCP tool", "dashboard action"],
        "fill_fields_trigger_validation_and_stop_before_external_submit",
        "route_submit_intent_to_human_review_or_staging_fixture",
        ["field_map_present", "validation_state_recorded", "submit_blocked_or_reviewed", "screenshot_hash_present"],
        "form_url + field_schema_hash + no_submit_policy_version",
        "retry_locator_resolution_under_no_submit_policy",
        "dead_letter_external_submit_requested_without_approval",
        {"secrets_required": False, "forbidden": ["submit_real_form_without_approval", "use_real_credentials_in_fixture", "send_real_email_or_payment"]},
        ["url", "field_schema_hash", "validation_state", "submit_intent", "approval_required", "screenshot_hash"],
        ["OpenHarnessHub", "OpenReviewHub", "OpenHardeningHub", "OpenReceiptHub"],
        48,
        ["https://pptr.dev/guides/page-interactions", "https://www.selenium.dev/documentation/webdriver/waits/", "https://playwright.dev/docs/test-assertions"],
        "Models outbound browser actions as dry-run first.",
    ),
    action(
        "browser.trace_artifact_pack",
        "Trace Artifact Pack",
        "benchmark_eval_harness",
        "Persist browser traces with action log, screenshots, DOM snapshots, console, network summary, metadata, and artifact hashes.",
        ["browser_worker", "ci_job", "k8s_job", "queue_worker"],
        "Agents need auditable proof of what they clicked, read, waited for, and observed.",
        "TraceArtifactPackRequest.v1",
        "TraceArtifactPackReceipt.v1",
        ["browser_worker", "ci_job", "k8s_job", "queue_worker"],
        ["CLI", "HTTP API", "MCP tool"],
        "record_trace_on_failure_or_requested_window_and_hash_artifacts",
        "fallback_to_screenshot_network_pack_when_full_trace_is_too_large",
        ["trace_hash_present", "action_count_recorded", "console_summary_present", "network_summary_present", "redaction_status_present"],
        "run_id + trace_policy_version + browser_version",
        "retry_artifact_write_not_browser_side_effects",
        "dead_letter_trace_too_large_or_redaction_policy_missing",
        {"secrets_required": False, "forbidden": ["store_trace_with_unredacted_secrets", "record_all_runs_without_budget"]},
        ["run_id", "trace_path", "trace_hash", "action_count", "network_count", "redaction_status"],
        ["OpenReceiptHub", "OpenHarnessHub", "OpenReviewHub", "OpenVerificationHub"],
        50,
        ["https://playwright.dev/docs/trace-viewer", "https://playwright.dev/docs/network"],
        "Directly supports proving that emails/pages were actually opened and read in future harnesses.",
    ),
    action(
        "browser.accessibility_scan_receipt",
        "Accessibility Scan Receipt",
        "benchmark_eval_harness",
        "Run automated accessibility checks for a page or component and record rule set, violations, incomplete checks, scope, and manual-review needs.",
        ["ci_job", "browser_worker", "queue_worker", "k8s_job"],
        "Agents need accessibility evidence and clear manual-review boundaries before shipping UI changes.",
        "AccessibilityScanReceiptRequest.v1",
        "AccessibilityScanReceipt.v1",
        ["ci_job", "browser_worker", "local_job", "human_review"],
        ["CLI", "HTTP API", "MCP tool"],
        "run_axe_scan_against_rendered_page_or_scope_and_record_violations",
        "route_incomplete_or_high_impact_findings_to_human_review",
        ["ruleset_recorded", "scope_recorded", "violation_count_present", "manual_review_flag_present"],
        "url_or_component_id + ruleset_version + viewport + scan_scope",
        "retry_after_render_wait_or_known_flake_budget",
        "dead_letter_missing_scope_or_scan_engine_error",
        {"secrets_required": False, "forbidden": ["claim_full_wcag_compliance_from_automated_scan_only", "suppress_findings_without_review"]},
        ["target", "ruleset", "scope", "violation_count", "incomplete_count", "manual_review_required"],
        ["OpenBenchmarkHub", "OpenHarnessHub", "OpenReviewHub", "OpenVerificationHub"],
        49,
        ["https://playwright.dev/docs/accessibility-testing", "https://github.com/dequelabs/axe-core/blob/develop/README.md"],
        "Automated accessibility scans are evidence but not a full compliance guarantee.",
    ),
    action(
        "browser.lighthouse_budget_check",
        "Lighthouse Budget Check",
        "benchmark_eval_harness",
        "Collect Lighthouse reports for selected URLs and assert performance/accessibility/SEO budgets with local artifact receipts.",
        ["ci_job", "local_job", "browser_worker", "queue_worker"],
        "Agents need web quality gates that fail with metrics and report artifacts, not vague page-quality claims.",
        "LighthouseBudgetCheckRequest.v1",
        "LighthouseBudgetCheckReceipt.v1",
        ["ci_job", "local_job", "browser_worker", "queue_worker"],
        ["CLI", "HTTP API", "MCP tool"],
        "run_lighthouse_collect_assert_against_versioned_budget",
        "route_budget_failures_to_review_with_report_link",
        ["url_count_recorded", "budget_version_present", "metric_summary_present", "report_hash_present"],
        "url_set_hash + budget_version + lighthouse_version + browser_version",
        "retry_collection_under_flake_budget_and_same_browser_config",
        "dead_letter_missing_budget_or_report_generation_failure",
        {"secrets_required": False, "forbidden": ["use_public_api_key_or_paid_api_by_default", "ignore_budget_failures"]},
        ["url_set_hash", "budget_version", "metric_summary_hash", "report_hash", "decision"],
        ["OpenBenchmarkHub", "OpenHarnessHub", "OpenOptimizationHub", "OpenReceiptHub"],
        49,
        ["https://github.com/GoogleChrome/lighthouse-ci/blob/main/docs/configuration.md", "https://playwright.dev/docs/test-snapshots"],
        "Local Lighthouse CI patterns map cleanly to Teleon harness gates.",
    ),
    action(
        "browser.pdf_render_capture",
        "PDF Render Capture",
        "document_conversion",
        "Render an authorized web page to PDF with page format, print CSS, browser version, output hash, and source URL receipt.",
        ["browser_worker", "local_job", "cloud_function", "queue_worker"],
        "Agents often need deterministic web-page-to-PDF artifacts for reports, receipts, and review packets.",
        "PDFRenderCaptureRequest.v1",
        "PDFRenderCaptureReceipt.v1",
        ["browser_worker", "local_job", "cloud_function", "queue_worker"],
        ["HTTP API", "MCP tool", "CLI"],
        "render_page_pdf_with_fixed_print_options_and_hash_output",
        "fallback_to_markdown_or_screenshot_when_pdf_api_unavailable",
        ["url_allowed", "pdf_hash_present", "page_format_recorded", "browser_version_recorded"],
        "normalized_url + pdf_options_hash + browser_version",
        "retry_render_under_same_print_options",
        "dead_letter_private_page_or_pdf_size_exceeds_limit",
        {"secrets_required": False, "forbidden": ["render_private_page_pdf_without_authorization", "store_sensitive_pdf_without_redaction"]},
        ["url", "pdf_options_hash", "browser", "pdf_path", "pdf_hash", "fallback_used"],
        ["OpenTemplatesHub", "OpenReceiptHub", "OpenContextHub", "OpenToolsHub"],
        46,
        ["https://playwright.dev/docs/api/class-page#page-pdf", "https://pptr.dev/guides/screenshots"],
        "Useful for report generators and evidence packets.",
    ),
    action(
        "browser.dynamic_content_wait_strategy",
        "Dynamic Content Wait Strategy",
        "workflow_orchestration",
        "Apply explicit waits, locator assertions, network waits, and timeout policy for dynamic pages before extraction or screenshot capture.",
        ["browser_worker", "ci_job", "queue_worker"],
        "Agents need deterministic readiness criteria instead of arbitrary sleep calls.",
        "DynamicContentWaitStrategyRequest.v1",
        "DynamicContentWaitStrategyReceipt.v1",
        ["browser_worker", "local_job", "ci_job", "queue_worker"],
        ["HTTP API", "MCP tool", "CLI"],
        "wait_for_versioned_locator_network_or_assertion_policy_before_action",
        "fallback_to_trace_and_review_when_readiness_never_occurs",
        ["wait_policy_version_present", "condition_recorded", "timeout_recorded", "outcome_recorded"],
        "url + wait_policy_version + locator_or_response_pattern_hash",
        "retry_wait_under_same_timeout_budget",
        "dead_letter_condition_never_met_or_policy_ambiguous",
        {"secrets_required": False, "forbidden": ["unbounded_wait", "blind_sleep_as_success", "click_before_readiness"]},
        ["url", "wait_policy_version", "condition", "timeout_ms", "elapsed_ms", "outcome"],
        ["OpenHarnessHub", "OpenReceiptHub", "OpenOptimizationHub", "OpenVerificationHub"],
        48,
        ["https://www.selenium.dev/documentation/webdriver/waits/", "https://playwright.dev/docs/test-assertions", "https://playwright.dev/docs/network"],
        "A small capability that prevents many brittle browser-agent failures.",
    ),
    action(
        "browser.cdp_dom_network_snapshot",
        "CDP DOM Network Snapshot",
        "context_verification",
        "Use Chrome DevTools Protocol domains to capture selected DOM, Network, Performance, Console, and Page evidence for a browser run.",
        ["browser_worker", "local_job", "k8s_job"],
        "Agents sometimes need low-level browser evidence beyond high-level test framework abstractions.",
        "CDPDomNetworkSnapshotRequest.v1",
        "CDPDomNetworkSnapshotReceipt.v1",
        ["browser_worker", "local_job", "k8s_job"],
        ["HTTP API", "MCP tool", "CLI"],
        "capture_selected_cdp_domain_events_with_stable_protocol_version",
        "fallback_to_playwright_trace_pack_when_cdp_version_is_unsupported",
        ["protocol_version_recorded", "domain_list_recorded", "event_count_recorded", "redaction_policy_present"],
        "url + cdp_version + domain_set_hash + capture_policy_version",
        "retry_connection_or_capture_start_only",
        "dead_letter_unsupported_protocol_or_sensitive_payload_capture",
        {"secrets_required": False, "forbidden": ["use_tip_of_tree_without_compatibility_note", "capture_credentials_or_private_payloads"]},
        ["url", "cdp_version", "domain_set", "event_count", "capture_hash", "fallback_used"],
        ["OpenToolsHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"],
        48,
        ["https://chromedevtools.github.io/devtools-protocol/", "https://playwright.dev/docs/trace-viewer"],
        "Keep CDP usage versioned because protocol compatibility can vary.",
    ),
    action(
        "browser.download_artifact_receipt",
        "Download Artifact Receipt",
        "document_conversion",
        "Wait for a browser-triggered download, save the artifact, hash it, infer content type, and attach source page/context receipts.",
        ["browser_worker", "queue_worker", "local_job", "k8s_job"],
        "Agents need proof of downloaded files from public pages or test fixtures without losing provenance.",
        "DownloadArtifactReceiptRequest.v1",
        "DownloadArtifactReceipt.v1",
        ["browser_worker", "local_job", "queue_worker", "k8s_job"],
        ["HTTP API", "MCP tool", "CLI"],
        "trigger_download_wait_for_event_save_and_hash_artifact",
        "fallback_to_api_request_context_when_direct_file_url_is_available",
        ["download_event_seen", "artifact_hash_present", "content_type_recorded", "source_page_recorded"],
        "source_url + trigger_locator + artifact_hash",
        "retry_download_trigger_under_same_locator_policy",
        "dead_letter_missing_download_event_or_untrusted_file_type",
        {"secrets_required": False, "forbidden": ["download_untrusted_executable_for_execution", "store_private_download_without_authorization"]},
        ["source_url", "trigger_locator", "filename", "content_type", "artifact_hash", "storage_path"],
        ["OpenReceiptHub", "OpenContextHub", "OpenToolsHub", "OpenHardeningHub"],
        47,
        ["https://playwright.dev/docs/downloads", "https://playwright.dev/docs/api/class-apirequestcontext"],
        "Pairs well with document conversion and RAG ingestion batches.",
    ),
    action(
        "browser.multi_tab_window_guard",
        "Multi Tab Window Guard",
        "browser_automation",
        "Track popup, new tab, and window handles during browser flows so actions stay scoped to the intended page.",
        ["browser_worker", "ci_job", "queue_worker"],
        "Agents lose reliability when a click opens a tab or popup and subsequent actions operate on the wrong page.",
        "MultiTabWindowGuardRequest.v1",
        "MultiTabWindowGuardReceipt.v1",
        ["browser_worker", "local_job", "ci_job", "queue_worker"],
        ["HTTP API", "MCP tool", "CLI"],
        "capture_page_or_window_events_and_bind_followup_actions_to_expected_handle",
        "pause_for_review_when_unexpected_popup_or_cross_origin_tab_opens",
        ["initial_handle_recorded", "new_handle_policy_recorded", "active_handle_recorded", "unexpected_popup_count_recorded"],
        "run_id + handle_policy_version + expected_origin_set_hash",
        "retry_handle_selection_not_external_side_effect",
        "dead_letter_unexpected_popup_or_unknown_target_origin",
        {"secrets_required": False, "forbidden": ["act_on_unexpected_popup_without_review", "cross_origin_submit_without_approval"]},
        ["run_id", "initial_handle", "active_handle", "new_handle_count", "unexpected_count", "decision"],
        ["OpenHarnessHub", "OpenReceiptHub", "OpenHardeningHub"],
        46,
        ["https://www.selenium.dev/documentation/webdriver/interactions/windows/", "https://pptr.dev/guides/page-interactions"],
        "Small but important for reliable browser agents.",
    ),
    action(
        "browser.rendered_page_change_monitor",
        "Rendered Page Change Monitor",
        "context_freshness",
        "Periodically render authorized pages and compare DOM, screenshot, title, network, and extracted-record hashes for change events.",
        ["cron_worker", "browser_worker", "queue_worker", "k8s_job"],
        "Agents need continuous public-page monitoring with durable change receipts instead of ad hoc refresh loops.",
        "RenderedPageChangeMonitorRequest.v1",
        "RenderedPageChangeMonitorReceipt.v1",
        ["cron_worker", "browser_worker", "queue_worker", "k8s_job", "cloud_run_job"],
        ["schedule", "HTTP API", "MCP tool", "queue command"],
        "render_on_schedule_compare_artifact_hashes_and_emit_change_event",
        "fallback_to_static_http_etag_or_last_modified_monitor_when_browser_not_needed",
        ["schedule_recorded", "previous_hashes_present", "current_hashes_present", "change_decision_present"],
        "normalized_url + monitor_policy_version + time_bucket",
        "retry_render_under_schedule_budget_with_no_duplicate_change_event",
        "dead_letter_disallowed_url_or_repeated_unstable_hashes",
        {"secrets_required": False, "forbidden": ["monitor_private_account_pages_without_authorization", "ignore_robots_or_rate_policy"]},
        ["url", "schedule", "previous_dom_hash", "current_dom_hash", "previous_screenshot_hash", "current_screenshot_hash", "changed"],
        ["OpenStateHub", "OpenContextHub", "OpenReceiptHub", "OpenVerificationHub"],
        50,
        ["https://playwright.dev/docs/screenshots", "https://playwright.dev/docs/trace-viewer", "https://docs.scrapy.org/en/latest/topics/autothrottle.html"],
        "Directly supports always-on Nanocorp/Polsia-style public live-page monitoring.",
    ),
]


QUARANTINE = [
    {
        "item": "browser or crawler worker that bypasses robots, terms, access controls, paywalls, or private dashboards",
        "url": "https://developers.google.com/search/docs/crawling-indexing/robots/intro",
        "reason": "Browser automation must not normalize private or disallowed crawling as a reusable capability.",
        "risk": "privacy",
        "safe_alternative": "Use public authorized pages, official APIs, user-provided documents, robots-policy receipts, and bounded crawl policies.",
    },
    {
        "item": "proxy rotation, fingerprint evasion, or CAPTCHA bypass packaged as a standard crawl capability",
        "url": "https://crawlee.dev/js/docs/introduction",
        "reason": "Evasion-oriented scraping creates legal, operational, and trust risk when treated as a default worker pattern.",
        "risk": "unsafe",
        "safe_alternative": "Prefer official APIs, public data exports, permissioned crawls, conservative rate limits, and human review for blocked sources.",
    },
    {
        "item": "credential, cookie, or browser-session reuse across accounts without explicit authorization and scoping",
        "url": "https://playwright.dev/docs/network",
        "reason": "Browser traces, cookies, headers, and storage state can expose credentials or cross account boundaries.",
        "risk": "secret_leak",
        "safe_alternative": "Use fixture sessions, scoped test credentials, redaction, no credential capture, and account-bound receipts.",
    },
    {
        "item": "real form submit, purchase, email send, account change, or payment action from a browser worker without approval",
        "url": "https://pptr.dev/guides/page-interactions",
        "reason": "Browser agents can perform real external side effects if clicks and forms are not gated.",
        "risk": "destructive",
        "safe_alternative": "Use dry-run/no-submit mode, staging fixtures, mocked network routes, and human approval before side-effecting submits.",
    },
    {
        "item": "screenshot, trace, HAR, or downloaded artifact storage with unredacted secrets, PII, tokens, cookies, or private payloads",
        "url": "https://playwright.dev/docs/trace-viewer",
        "reason": "Browser evidence artifacts are useful receipts but can contain sensitive page content or network data.",
        "risk": "privacy",
        "safe_alternative": "Hash and redact artifacts, store only required metadata where possible, and require retention and access policies.",
    },
]


def read_json(path: Path, default: object) -> object:
    if not path.exists():
        return default
    return json.loads(path.read_text())


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def load_actions() -> list[dict[str, object]]:
    path = ROOT / "catalog" / "capability-actions.jsonl"
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    jsonl_path = ROOT / "catalog" / "capability-actions.jsonl"
    jsonl_path.write_text("\n".join(json.dumps(a, sort_keys=True) for a in actions) + "\n")

    csv_path = ROOT / "catalog" / "capability-actions.csv"
    with csv_path.open("w", newline="") as fh:
        writer = csv.DictWriter(
            fh,
            fieldnames=[
                "action_id",
                "display_name",
                "category",
                "teleon_fit_score",
                "primary_runtime",
                "source_count",
            ],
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


def merge_by_key(existing: list[dict[str, object]], additions: list[dict[str, object]], key: str) -> tuple[list[dict[str, object]], int]:
    seen = {str(item.get(key)): i for i, item in enumerate(existing)}
    added = 0
    for item in additions:
        item_key = str(item.get(key))
        if item_key in seen:
            existing[seen[item_key]] = {**existing[seen[item_key]], **item}
        else:
            existing.append(item)
            seen[item_key] = len(existing) - 1
            added += 1
    return existing, added


def append_unique(seq: list[str], values: list[str]) -> list[str]:
    seen = set(seq)
    for value in values:
        if value not in seen:
            seq.append(value)
            seen.add(value)
    return seq


def top_actions(actions: list[dict[str, object]], limit: int) -> list[dict[str, object]]:
    return sorted(actions, key=lambda a: (-int(a["teleon_fit_score"]), str(a["action_id"])))[:limit]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    top50 = top_actions(actions, 50)
    (reports / "top-50-capability-actions.md").write_text(
        "# Top 50 Capability Actions\n\n"
        + "\n".join(
            f"{i}. `{a['action_id']}` - {a['display_name']} ({a['teleon_fit_score']})"
            for i, a in enumerate(top50, 1)
        )
        + "\n"
    )

    agent_tools = [
        a
        for a in actions
        if "MCP tool" in a.get("agent_interfaces", []) or "HTTP API" in a.get("agent_interfaces", [])
    ]
    top_agent = top_actions(agent_tools, 20)
    (reports / "top-20-agent-tools.md").write_text(
        "# Top 20 Agent Tools\n\n"
        + "\n".join(
            f"{i}. `{a['action_id']}` - {a['display_name']} ({a['teleon_fit_score']})"
            for i, a in enumerate(top_agent, 1)
        )
        + "\n"
    )

    quick = [
        a
        for a in actions
        if a.get("security_policy", {}).get("secrets_required") is False
        and any(rt in a.get("runtime_classes", []) for rt in ["local_function", "local_job", "ci_job", "browser_worker"])
    ]
    top_quick = top_actions(quick, 20)
    (reports / "top-20-quick-demos.md").write_text(
        "# Top 20 Quick Demos\n\n"
        + "\n".join(
            f"{i}. `{a['action_id']}` - {a['display_name']} ({a['teleon_fit_score']})"
            for i, a in enumerate(top_quick, 1)
        )
        + "\n"
    )


def write_browser_report() -> None:
    top = top_actions(ACTIONS, 10)
    source_lines = "\n".join(f"- {url}" for _, _, url, _, _ in SOURCES)
    action_lines = "\n".join(
        f"- `{a['action_id']}` ({a['teleon_fit_score']}): {a['one_liner']}" for a in ACTIONS
    )
    top_lines = "\n".join(
        f"{i}. `{a['action_id']}` - {a['display_name']} ({a['teleon_fit_score']})"
        for i, a in enumerate(top, 1)
    )
    quarantine_lines = "\n".join(f"- {q['item']}" for q in QUARANTINE)
    (ROOT / "reports" / "browser-automation-web-extraction-worker-actions.md").write_text(
        f"""# Browser Automation, Web Extraction, And Visual QA Worker Actions

Completed: `{NOW}`

Research slice: browser automation, public-page crawling, rendered extraction,
screenshot receipts, browser traces, network evidence, visual QA, accessibility
checks, and safe continuous page monitoring.

## New Actions

{action_lines}

## Top Teleon Candidates

{top_lines}

## Key Findings

- Browser work needs receipts, not just actions: URL, viewport, browser version,
  wait policy, DOM hash, screenshot hash, network summary, trace hash, and
  redaction status should be first-class output fields.
- Public-page monitoring should split static fetch, rendered snapshot, visual
  diff, and live-stream/WebSocket capture into separate reusable capabilities.
- Browser agents require stronger boundaries than normal ETL workers because
  clicks, form submits, downloads, sessions, and network payloads can carry real
  side effects or sensitive data.
- Robots/crawl governance, rate limiting, no-submit dry runs, artifact redaction,
  and human review are mandatory promotion gates for always-on browser workers.

## Quarantine Additions

{quarantine_lines}

## Primary Sources

{source_lines}

## Honest Gaps

- No browser, crawler, accessibility engine, Lighthouse runner, or WebDriver
  process was installed or executed.
- No public website was crawled by a local script.
- No cookies, credentials, sessions, paid APIs, cloud resources, or containers
  were used.
"""
    )


def update_pattern_files() -> None:
    agent_patterns_path = ROOT / "catalog" / "agent-tool-patterns.json"
    agent_patterns = read_json(agent_patterns_path, {"schema": "common-capability-actions.agent_tool_patterns.v1", "patterns": []})
    agent_patterns["patterns"] = append_unique(
        agent_patterns.get("patterns", []),
        [
            a["display_name"][0].lower() + a["display_name"][1:]
            for a in ACTIONS
        ],
    )
    write_json(agent_patterns_path, agent_patterns)

    k8s_path = ROOT / "catalog" / "k8s-worker-patterns.json"
    k8s = read_json(k8s_path, {"schema": "common-capability-actions.k8s_worker_patterns.v1", "patterns": [], "source_urls": []})
    k8s["patterns"] = append_unique(
        k8s.get("patterns", []),
        [
            "browser render snapshot worker",
            "visual regression browser worker",
            "browser trace artifact worker",
            "crawl politeness queue worker",
            "rendered page change monitor",
        ],
    )
    k8s["source_urls"] = append_unique(
        k8s.get("source_urls", []),
        [
            "https://playwright.dev/docs/screenshots",
            "https://playwright.dev/docs/trace-viewer",
            "https://crawlee.dev/js/docs/introduction",
            "https://docs.scrapy.org/en/latest/topics/autothrottle.html",
        ],
    )
    write_json(k8s_path, k8s)

    workflow_path = ROOT / "catalog" / "workflow-patterns.json"
    workflow = read_json(
        workflow_path,
        {
            "schema": "common-capability-actions.workflow_patterns.v1",
            "last_updated": NOW,
            "patterns": [],
            "business_automation_patterns": [],
            "runtime_classes_observed": [],
            "teleon_notes": [],
            "source_urls": [],
        },
    )
    workflow["last_updated"] = NOW
    workflow["patterns"] = append_unique(
        workflow.get("patterns", []),
        [
            "browser render receipt",
            "visual diff gate",
            "crawl policy preflight",
            "browser trace review pack",
            "rendered page change monitor",
        ],
    )
    existing_ids = {p.get("pattern_id") for p in workflow.get("business_automation_patterns", [])}
    additions = [
        {
            "pattern_id": "browser.rendered_page_change_monitor",
            "summary": "Render authorized public pages on a schedule and emit change receipts across DOM, screenshot, network, and extracted records.",
        },
        {
            "pattern_id": "browser.form_flow_dry_run",
            "summary": "Exercise browser form flows in no-submit or fixture mode and route real side effects to human approval.",
        },
    ]
    for item in additions:
        if item["pattern_id"] not in existing_ids:
            workflow.setdefault("business_automation_patterns", []).append(item)
    workflow["runtime_classes_observed"] = append_unique(
        workflow.get("runtime_classes_observed", []),
        ["browser_worker", "ci_job", "crawler_worker"],
    )
    workflow["teleon_notes"] = append_unique(
        workflow.get("teleon_notes", []),
        [
            "Browser workers need explicit side-effect boundaries because clicks, downloads, form submits, sessions, and network payloads can cross policy lines.",
            "Rendered page monitoring should preserve DOM, screenshot, network, wait-policy, and redaction receipts before becoming agent-visible context.",
        ],
    )
    workflow["source_urls"] = append_unique(
        workflow.get("source_urls", []),
        ["https://playwright.dev/docs/network", "https://developers.google.com/search/docs/crawling-indexing/robots/intro"],
    )
    write_json(workflow_path, workflow)


def update_sources() -> int:
    path = ROOT / "sources" / "sources.bib.json"
    registry = read_json(path, {"schema": "common-capability-actions.sources.v1", "sources": []})
    sources, added = merge_by_key(registry.get("sources", []), source_entries(), "source_id")
    registry["sources"] = sources
    write_json(path, registry)

    notes = ROOT / "sources" / "source-notes.md"
    marker = "## Batch 11 - Browser Automation And Web Extraction"
    if marker not in notes.read_text():
        notes.write_text(
            notes.read_text().rstrip()
            + f"""

{marker}

Primary sources were official docs or project READMEs for Playwright,
Puppeteer, Selenium, Crawlee, Scrapy, Chrome DevTools Protocol, Lighthouse CI,
axe-core, and Google Search Central robots.txt guidance. The batch focused on
source-backed browser-worker patterns: render snapshots, screenshots, visual
diffs, DOM extraction, crawl queues, robots checks, politeness throttles,
network capture, trace packs, accessibility scans, Lighthouse budgets,
downloads, PDFs, and no-submit form dry runs.
"""
        )
    return added


def update_quarantine() -> int:
    path = ROOT / "catalog" / "quarantine.json"
    q = read_json(path, {"schema": "common-capability-actions.quarantine.v1", "items": []})
    items, added = merge_by_key(q.get("items", []), QUARANTINE, "item")
    q["items"] = items
    write_json(path, q)
    (ROOT / "reports" / "quarantine-report.md").write_text(
        f"""# Quarantine Report

Current quarantine items: `{len(items)}`.

## Existing Exclusions

- shared-key LLM endpoints
- paywall or private scraping workers
- destructive infrastructure automation without approval
- secret-logging demos

## Browser Automation And Web Extraction Exclusions

- browser or crawler worker that bypasses robots, terms, access controls, paywalls, or private dashboards
- proxy rotation, fingerprint evasion, or CAPTCHA bypass packaged as a standard crawl capability
- credential, cookie, or browser-session reuse across accounts without explicit authorization and scoping
- real form submit, purchase, email send, account change, or payment action from a browser worker without approval
- screenshot, trace, HAR, or downloaded artifact storage with unredacted secrets, PII, tokens, cookies, or private payloads

## Full Machine-Readable List

See `catalog/quarantine.json`.

The side agent should preserve unsafe discoveries in quarantine instead of
normalizing them into usable catalog entries.
"""
    )
    return added


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {"schema": "common-capability-actions.research_state.v1"})
    state.update(
        {
            "current_slice": "browser automation, web extraction, visual QA, crawl governance, screenshot/trace receipts, and continuous rendered-page monitoring",
            "last_batch_completed_at": NOW,
            "catalog_entries": len(actions),
            "quarantine_items": quarantine_count,
        }
    )
    state["batch_11"] = {
        "slice": "browser automation, public-page crawling, rendered extraction, visual QA, and continuous page monitoring",
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": "reports/browser-automation-web-extraction-worker-actions.md",
        "source_focus": [
            "Playwright screenshots, assertions, network, trace viewer, visual comparisons, accessibility, downloads, and PDF rendering",
            "Puppeteer screenshots and page interactions",
            "Selenium waits, windows, and tabs",
            "Crawlee crawler queues, retries, browser crawling, and storage",
            "Scrapy crawling, requests/responses, politeness, AutoThrottle, and robots support",
            "Chrome DevTools Protocol",
            "Lighthouse CI",
            "axe-core",
            "Google Search Central robots.txt guidance",
        ],
    }
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 11 - Browser automation and web extraction worker actions"
    if marker not in log_path.read_text():
        log_path.write_text(
            log_path.read_text().rstrip()
            + f"""

{marker}

Completed: `{NOW}`

Research slice: browser automation, public-page crawling, rendered extraction,
visual QA, crawl governance, screenshot/trace receipts, and continuous
rendered-page monitoring.

New actions added: {len(ACTIONS)}.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/browser-automation-web-extraction-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Browser workers need artifact receipts: viewport, browser version, wait
  policy, DOM hash, screenshot hash, network summary, trace hash, and redaction
  status.
- Always-on page monitoring should split static fetch, rendered snapshot,
  visual diff, live-stream capture, crawl policy, and rate limiting into
  separate reusable capabilities.
- Browser side effects require dry-run, no-submit, fixture, mocked-network, and
  human-approval gates before real submits, downloads, account changes, emails,
  or payments.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No browser, crawler, accessibility engine, Lighthouse runner, WebDriver, or
  DevTools process was installed or executed.
- No public website was crawled by a local script.
- No cookies, credentials, sessions, paid APIs, cloud resources, containers, or
  untrusted code were used.

Next research slice: product analytics, experimentation, feature flags,
personalization, recommendation, notifications, and growth worker actions.
"""
        )

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text()
    status_marker = "## Batch 11"
    if status_marker not in status_text:
        status_path.write_text(
            status_text.rstrip()
            + f"""

## Batch 11

Completed browser automation, public-page crawling, rendered extraction, visual
QA, crawl governance, screenshot/trace receipts, and continuous rendered-page
monitoring research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/browser-automation-web-extraction-worker-actions.md
```

New high-fit browser-worker candidates:

- `browser.public_page_render_snapshot`
- `browser.visual_diff_assertion`
- `browser.robots_policy_check`
- `browser.trace_artifact_pack`
- `browser.rendered_page_change_monitor`
- `browser.network_request_capture`
- `browser.accessibility_scan_receipt`
- `browser.lighthouse_budget_check`
- `browser.dom_text_extract_schema`
- `browser.crawl_politeness_throttle`

Next recommended slice:

```text
product analytics, experimentation, feature flags, personalization,
recommendation, notifications, and growth worker actions
```
"""
        )


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(
        f"""# Executive Summary

Current status: eleven bounded research batches complete.

Completed slices:

1. cloud functions and Kubernetes workers
2. MCP Registry and read-only agent-facing worker wrappers
3. n8n/Zapier workflow templates and common business automation patterns
4. schema-bound agent and tool ecosystems
5. document processing and RAG ingestion repos
6. official free/limited LLM endpoint due diligence with quarantine
7. domain-specific business worker actions for finance, legal, healthcare admin, logistics, support, and GTM operations
8. DevOps, security, and compliance worker actions across CI/CD, incident response, vulnerability management, audit evidence, and cloud posture
9. data engineering, warehouse, ELT, reverse-ETL, data quality, lineage, and analytics worker actions
10. AI operations, model evaluation, prompt/version management, human review, labeling, feedback, and agent-eval worker actions
11. browser automation, public-page crawling, rendered extraction, visual QA, crawl governance, screenshot/trace receipts, and continuous rendered-page monitoring

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

The strongest Teleon candidates now include browser render snapshots, visual
diff assertions, robots-policy checks, browser trace artifact packs, rendered
page change monitors, network request capture, accessibility scan receipts,
Lighthouse budget checks, eval dataset snapshots, annotation queue routing,
red-team suite generation, safety policy eval gates, schema drift detection,
lineage event capture, artifact attestation verification, secret-scanning alert
routing, sanctions source refresh, SMART/FHIR scope gates, MCP tool visibility
policy, structured-output validation, stable vector upserts, and source-handle
checks.

Strategic finding:

Repeatable worker actions are a better unit of standardization than individual
provider examples. The browser batch adds the missing live-observation layer:
public pages should become source-backed context only after render, wait,
network, screenshot, trace, redaction, crawl-policy, and rate-limit receipts are
captured. Browser workers must stay bounded because clicks, forms, downloads,
sessions, WebSocket streams, screenshots, and traces can create side effects or
store sensitive data.

No packages were installed. No browsers, crawlers, containers, cloud resources,
secrets, paid APIs, provider APIs, WebDriver sessions, accessibility engines,
Lighthouse runners, or untrusted code were used.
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
    write_browser_report()

    source_registry = read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})
    quarantine = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    source_count = len(source_registry.get("sources", []))
    quarantine_count = len(quarantine.get("items", []))
    update_state(actions, quarantine_count, source_count)
    write_executive_summary(actions, quarantine_count, source_count)

    print(
        json.dumps(
            {
                "batch": 11,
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
