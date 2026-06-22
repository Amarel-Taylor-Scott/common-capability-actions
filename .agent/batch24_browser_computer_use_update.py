#!/usr/bin/env python3
"""Append Batch 24 browser automation, computer-use, crawler, and visual QA actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T22:42:31Z"
BATCH = 24
SLICE = "browser automation agents, computer-use workers, UI testing, visual QA, scraping governance, and web interaction runtime actions"
NEXT_SLICE = "document intelligence, multimodal extraction, OCR, PDF/table/image workers, and evidence-backed document processing actions"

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
    ("playwright.intro", "Playwright Installation", "https://playwright.dev/docs/intro", "Microsoft", "Official Playwright overview for cross-browser end-to-end testing, reports, UI mode, and trace tooling."),
    ("playwright.actionability", "Auto-waiting", "https://playwright.dev/docs/actionability", "Microsoft", "Official Playwright actionability and auto-waiting documentation."),
    ("playwright.screenshots", "Screenshots", "https://playwright.dev/docs/screenshots", "Microsoft", "Official Playwright screenshot capture documentation."),
    ("playwright.trace", "Trace Viewer", "https://playwright.dev/docs/trace-viewer", "Microsoft", "Official Playwright trace viewer documentation."),
    ("playwright.network", "Network", "https://playwright.dev/docs/network", "Microsoft", "Official Playwright network monitoring, interception, mocking, and WebSocket inspection documentation."),
    ("playwright.api_testing", "API testing", "https://playwright.dev/docs/api-testing", "Microsoft", "Official Playwright API testing documentation."),
    ("playwright.auth", "Authentication", "https://playwright.dev/docs/auth", "Microsoft", "Official Playwright authentication and storage state documentation."),
    ("playwright.best_practices", "Best Practices", "https://playwright.dev/docs/best-practices", "Microsoft", "Official Playwright best-practices documentation."),
    ("selenium.webdriver", "WebDriver", "https://www.selenium.dev/documentation/webdriver/", "Selenium", "Official Selenium WebDriver documentation."),
    ("selenium.waits", "Waiting Strategies", "https://www.selenium.dev/documentation/webdriver/waits/", "Selenium", "Official Selenium explicit and implicit wait documentation."),
    ("w3c.webdriver", "WebDriver", "https://www.w3.org/TR/webdriver2/", "W3C", "W3C WebDriver specification."),
    ("w3c.webdriver_bidi", "WebDriver BiDi", "https://w3c.github.io/webdriver-bidi/", "W3C", "W3C WebDriver BiDi draft specification."),
    ("chrome.cdp", "Chrome DevTools Protocol", "https://chromedevtools.github.io/devtools-protocol/", "Chrome DevTools", "Official Chrome DevTools Protocol documentation."),
    ("puppeteer.intro", "Puppeteer", "https://pptr.dev/", "Google Chrome", "Official Puppeteer documentation."),
    ("puppeteer.screenshots", "Screenshots", "https://pptr.dev/guides/screenshots", "Google Chrome", "Official Puppeteer screenshot documentation."),
    ("crawlee.introduction", "Crawlee Introduction", "https://crawlee.dev/js/docs/introduction", "Apify", "Official Crawlee introduction."),
    ("crawlee.request_storage", "Request storage", "https://crawlee.dev/docs/guides/request-storage", "Apify", "Official Crawlee request storage documentation."),
    ("scrapy.overview", "Scrapy at a glance", "https://docs.scrapy.org/en/latest/intro/overview.html", "Scrapy", "Official Scrapy overview."),
    ("scrapy.autothrottle", "AutoThrottle extension", "https://docs.scrapy.org/en/latest/topics/autothrottle.html", "Scrapy", "Official Scrapy AutoThrottle documentation."),
    ("browser_use.quickstart", "Browser Use Quick start", "https://docs.browser-use.com/", "Browser Use", "Official Browser Use quickstart covering cloud agent and browser sessions."),
    ("stagehand.introduction", "Introducing Stagehand", "https://docs.stagehand.dev/", "Browserbase", "Official Stagehand introduction."),
    ("stagehand.act", "Act", "https://docs.stagehand.dev/v3/basics/act", "Browserbase", "Official Stagehand act documentation."),
    ("stagehand.extract", "Extract", "https://docs.stagehand.dev/v3/basics/extract", "Browserbase", "Official Stagehand extract documentation."),
    ("stagehand.observe", "Observe", "https://docs.stagehand.dev/v3/basics/observe", "Browserbase", "Official Stagehand observe documentation."),
    ("stagehand.deterministic_agent", "Deterministic Agent Scripts", "https://docs.stagehand.dev/v3/best-practices/deterministic-agent", "Browserbase", "Official Stagehand deterministic-agent best-practices documentation."),
    ("stagehand.computer_use_agents", "Computer Use Agents", "https://docs.stagehand.dev/v3/best-practices/computer-use-agents", "Browserbase", "Official Stagehand computer-use agents documentation."),
    ("stagehand.history_tracking", "History Tracking", "https://docs.stagehand.dev/v3/best-practices/history-tracking", "Browserbase", "Official Stagehand history-tracking documentation."),
    ("openai.computer_use", "Computer use", "https://developers.openai.com/api/docs/guides/tools-computer-use", "OpenAI", "Official OpenAI computer-use tool documentation."),
    ("anthropic.computer_use", "Computer use tool", "https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool", "Anthropic", "Official Anthropic computer-use tool documentation."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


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
    retry: str = "retry_read_only_browser_observation_with_same_session_and_policy_hash",
    dlq: str = "dead_letter_unsafe_or_unverifiable_browser_action_after_retry_budget",
    implementations: list[str] | None = None,
    notes: str = "",
) -> dict[str, object]:
    return {
        "action_id": action_id,
        "display_name": display_name,
        "category": category,
        "one_liner": one_liner,
        "common_current_implementations": implementations or ["browser_worker", "queue_worker", "local_function"],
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


PLAYWRIGHT_CORE = [URLS["playwright.intro"], URLS["playwright.actionability"], URLS["playwright.best_practices"]]
PLAYWRIGHT_ARTIFACTS = [URLS["playwright.screenshots"], URLS["playwright.trace"], URLS["playwright.network"]]
PLAYWRIGHT_AUTH_API = [URLS["playwright.auth"], URLS["playwright.api_testing"], URLS["playwright.network"]]
SELENIUM = [URLS["selenium.webdriver"], URLS["selenium.waits"], URLS["w3c.webdriver"]]
BIDI = [URLS["w3c.webdriver_bidi"], URLS["selenium.webdriver"], URLS["chrome.cdp"]]
CDP = [URLS["chrome.cdp"], URLS["puppeteer.intro"], URLS["puppeteer.screenshots"]]
CRAWLER = [URLS["crawlee.introduction"], URLS["crawlee.request_storage"], URLS["scrapy.overview"], URLS["scrapy.autothrottle"]]
STAGEHAND = [URLS["stagehand.introduction"], URLS["stagehand.act"], URLS["stagehand.observe"], URLS["stagehand.extract"]]
STAGEHAND_OPS = [URLS["stagehand.deterministic_agent"], URLS["stagehand.history_tracking"], URLS["stagehand.computer_use_agents"], URLS["stagehand.act"]]
COMPUTER_USE = [URLS["openai.computer_use"], URLS["anthropic.computer_use"], URLS["stagehand.computer_use_agents"]]
BROWSER_USE = [URLS["browser_use.quickstart"], URLS["chrome.cdp"], URLS["openai.computer_use"]]


ACTIONS = [
    action("browser.playwright_actionability_preflight", "Playwright Actionability Preflight", "browser_automation", "Preflight a planned browser action against visibility, stability, hit-target, enabled, editable, timeout, and force-override rules before execution.", "Agents need a deterministic browser-action gate before clicking, typing, dragging, or scrolling through mutable web UIs.", ["browser_worker", "local_function", "k8s_job", "human_review"], ["MCP tool", "CLI", "HTTP API", "dashboard action"], ["locator_resolves_once", "element_visible", "element_stable", "receives_events", "enabled_or_editable_when_required"], ["force_click_without_approval", "act_on_hidden_element", "ignore_timeout"], ["url_hash", "locator_hash", "action_type", "actionability_checks", "decision"], ["OpenHarnessHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"], 50, PLAYWRIGHT_CORE, "resolve_locator_and_evaluate_actionability_checks_before_action", "route_force_override_or_ambiguous_locator_to_human_review", "url_hash + locator_hash + action_type + viewport_hash"),
    action("browser.playwright_locator_contract_probe", "Playwright Locator Contract Probe", "benchmark_eval_harness", "Probe page locators by role, label, text, test ID, and fallback CSS/XPath, then emit a drift-aware locator contract receipt.", "Agents waste tokens repairing brittle selectors; Teleon needs locator contracts with fallback evidence and drift status.", ["browser_worker", "local_function", "k8s_job"], ["MCP tool", "CLI", "HTTP API"], ["preferred_locator_resolves", "fallback_locator_recorded", "accessible_name_recorded", "ambiguity_count_recorded", "drift_status_recorded"], ["prefer_xpath_without_reason", "hide_ambiguous_match", "mutate_page_during_probe"], ["url_hash", "locator_strategy", "match_count", "fallback_count", "drift_status"], ["OpenHarnessHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"], 49, PLAYWRIGHT_CORE + [URLS["playwright.trace"]], "probe_semantic_locators_then_record_match_counts_and_fallbacks", "route_ambiguous_or_missing_locator_to_visual_review", "page_signature_hash + semantic_target_hash + viewport_hash"),
    action("browser.playwright_auth_state_redaction_review", "Playwright Auth State Redaction Review", "security_compliance", "Review browser storage state, cookies, local storage, session owner, retention, redaction, and reuse policy before authenticated browser automation.", "Agents need explicit auth-state receipts before reusing logged-in browser profiles or sessions.", ["browser_worker", "local_function", "human_review"], ["MCP tool", "CLI", "dashboard action"], ["storage_state_recorded", "owner_scope_recorded", "retention_recorded", "redaction_recorded", "reuse_policy_recorded"], ["share_auth_state_across_tenants", "log_cookie_values", "use_unapproved_profile"], ["profile_hash", "origin_count", "owner_scope", "redaction_policy_hash", "decision"], ["OpenEnvHub", "OpenHardeningHub", "OpenReceiptHub", "OpenReviewHub"], 50, [URLS["playwright.auth"], URLS["playwright.best_practices"]], "inspect_storage_state_metadata_without_logging_secret_values", "route_cross_tenant_or_unredacted_auth_state_to_human_review", "profile_hash + owner_scope + origin_set_hash"),
    action("browser.playwright_network_route_mock_gate", "Playwright Network Route Mock Gate", "benchmark_eval_harness", "Gate Playwright network interception, request blocking, route fulfillment, HAR replay, WebSocket capture, and service-worker visibility before a browser test or agent run.", "Agents need network receipts to know whether a page observed real systems, mocks, blocked assets, HAR, or service-worker-mediated traffic.", ["browser_worker", "local_function", "k8s_job"], ["MCP tool", "CLI", "HTTP API"], ["route_rules_recorded", "mocked_endpoints_recorded", "blocked_resources_recorded", "service_worker_policy_recorded", "websocket_capture_recorded"], ["mock_production_without_marker", "hide_blocked_request", "log_auth_headers"], ["url_hash", "route_rule_hash", "mock_count", "blocked_count", "service_worker_policy"], ["OpenHarnessHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"], 49, [URLS["playwright.network"], URLS["playwright.api_testing"]], "collect_route_rules_mock_endpoints_waited_responses_and_ws_frame_metadata", "route_unmarked_mock_or_header_leak_to_review", "test_id + route_rule_hash + origin_set_hash"),
    action("browser.playwright_api_ui_contract_parity_check", "Playwright API UI Contract Parity Check", "data_validation", "Compare APIRequestContext responses with rendered UI state, validating status, schema, source handles, and visible result parity.", "Agents should verify whether UI-visible outcomes match API-visible records instead of trusting one surface.", ["browser_worker", "local_function", "cloud_function", "k8s_job"], ["MCP tool", "HTTP API", "CLI"], ["api_status_recorded", "api_schema_valid", "ui_state_recorded", "parity_assertions_pass", "source_handles_present"], ["compare_against_unscoped_auth", "drop_failed_parity_rows", "mutate_production_without_approval"], ["api_endpoint_hash", "ui_locator_hash", "record_count", "mismatch_count", "decision"], ["OpenVerificationHub", "OpenHarnessHub", "OpenReceiptHub", "OpenReconciliationHub"], 48, [URLS["playwright.api_testing"], URLS["playwright.assertions"] if "playwright.assertions" in URLS else URLS["playwright.intro"], URLS["playwright.network"]], "fetch_api_response_and_compare_to_rendered_ui_assertions", "route_mismatch_or_auth_scope_gap_to_review", "api_endpoint_hash + ui_page_hash + schema_hash"),
    action("browser.playwright_trace_video_artifact_retention_gate", "Playwright Trace Video Artifact Retention Gate", "context_verification", "Gate browser trace, screenshot, video, console, network, and attachment artifact retention with redaction and failure-only policies.", "Agents need evidence artifacts for browser runs, but those artifacts can contain private page data and must be retained intentionally.", ["browser_worker", "local_function", "k8s_job", "human_review"], ["MCP tool", "CLI", "dashboard action"], ["trace_recorded", "screenshot_recorded", "network_metadata_recorded", "redaction_recorded", "retention_policy_recorded"], ["retain_sensitive_artifact_without_policy", "delete_failure_trace_before_review", "export_raw_credentials"], ["run_id_hash", "artifact_hashes", "retention_policy_hash", "redaction_policy_hash", "decision"], ["OpenReceiptHub", "OpenContextHub", "OpenHardeningHub", "OpenReviewHub"], 50, PLAYWRIGHT_ARTIFACTS, "collect_trace_screenshot_video_console_and_network_artifact_manifests", "route_sensitive_or_missing_artifact_to_review", "run_id_hash + artifact_manifest_hash + retention_policy_hash"),
    action("browser.selenium_explicit_wait_locator_health_check", "Selenium Explicit Wait Locator Health Check", "browser_automation", "Check Selenium locator health using explicit waits, timeout budgets, expected conditions, stale-element handling, and implicit-wait conflict detection.", "Agents should use explicit UI readiness evidence before assuming a Selenium action failed or succeeded.", ["browser_worker", "local_function", "k8s_job"], ["MCP tool", "CLI", "HTTP API"], ["explicit_wait_recorded", "condition_recorded", "timeout_budget_recorded", "stale_handling_recorded", "implicit_wait_conflict_absent"], ["mix_implicit_and_explicit_waits_without_marker", "retry_stale_element_without_limit", "ignore_timeout_class"], ["session_hash", "locator_hash", "expected_condition", "timeout_ms", "decision"], ["OpenHarnessHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"], 48, SELENIUM, "run_read_only_locator_health_probe_with_explicit_wait_and_condition_receipt", "route_stale_or_timeout_flake_to_locator_review", "session_hash + locator_hash + condition_hash"),
    action("browser.webdriver_session_capability_grid_route_receipt", "WebDriver Session Capability Grid Route Receipt", "workflow_orchestration", "Record WebDriver capabilities, browser version, platform, remote endpoint, grid node, session lifecycle, and teardown status.", "Agents need browser-runtime provenance before comparing UI results across local, grid, cloud, and K8s browser workers.", ["browser_worker", "k8s_job", "queue_worker", "cloud_function"], ["MCP tool", "HTTP API", "CLI", "dashboard action"], ["capabilities_recorded", "browser_version_recorded", "platform_recorded", "remote_endpoint_recorded", "teardown_recorded"], ["reuse_session_after_teardown_failure", "hide_remote_endpoint_type", "route_authenticated_profile_to_unapproved_grid"], ["session_hash", "browser_name", "browser_version", "node_hash", "teardown_status"], ["OpenEnvHub", "OpenReceiptHub", "OpenHarnessHub", "OpenOptimizationHub"], 47, [URLS["selenium.webdriver"], URLS["w3c.webdriver"]], "collect_capabilities_session_node_and_teardown_metadata", "route_unknown_grid_or_teardown_failure_to_review", "session_hash + capabilities_hash + node_hash"),
    action("browser.webdriver_bidi_console_network_event_receipt", "WebDriver BiDi Console Network Event Receipt", "context_verification", "Record WebDriver BiDi console, log, browsing context, network, script, and error events during browser automation.", "Agents need standard event receipts when browser evidence comes from WebDriver BiDi rather than CDP or framework-specific hooks.", ["browser_worker", "local_function", "k8s_job"], ["MCP tool", "CLI", "HTTP API"], ["browsing_context_recorded", "console_events_recorded", "network_events_recorded", "script_events_recorded", "error_events_recorded"], ["drop_console_errors", "mix_event_protocols_without_marker", "log_sensitive_payloads"], ["session_hash", "context_hash", "event_count", "protocol_version", "decision"], ["OpenReceiptHub", "OpenVerificationHub", "OpenHarnessHub", "OpenContextHub"], 48, BIDI, "subscribe_to_bidi_events_and_emit_redacted_event_manifest", "route_missing_error_events_or_unredacted_payloads_to_review", "session_hash + context_hash + protocol_version"),
    action("browser.cdp_target_lifecycle_guard", "CDP Target Lifecycle Guard", "browser_automation", "Guard CDP browser/page targets, websocket debugger URLs, attach/detach events, tab activation, close behavior, and multi-client replacement risk.", "Agents using CDP need stable target receipts so they do not operate on the wrong tab, stale page, or hijacked debugging session.", ["browser_worker", "local_function", "k8s_job", "human_review"], ["MCP tool", "CLI", "HTTP API"], ["target_list_recorded", "active_target_recorded", "attach_status_recorded", "detach_reason_recorded", "close_status_recorded"], ["attach_to_unapproved_browser", "operate_on_wrong_target", "ignore_detached_event"], ["browser_hash", "target_id_hash", "target_url_hash", "attach_status", "decision"], ["OpenEnvHub", "OpenReceiptHub", "OpenHardeningHub", "OpenVerificationHub"], 49, [URLS["chrome.cdp"]], "collect_json_version_target_list_attach_detach_and_active_tab_metadata", "route_unknown_target_or_detach_to_human_review", "browser_hash + target_id_hash + target_url_hash"),
    action("browser.cdp_dom_accessibility_network_snapshot_pack", "CDP DOM Accessibility Network Snapshot Pack", "context_verification", "Capture a CDP-backed DOM, accessibility, network, page, runtime, and tracing metadata pack for a browser state.", "Agents need compact browser-state packs that separate visual, DOM, accessibility, network, and runtime evidence.", ["browser_worker", "local_function", "k8s_job"], ["MCP tool", "CLI", "HTTP API"], ["dom_snapshot_recorded", "accessibility_snapshot_recorded", "network_summary_recorded", "runtime_summary_recorded", "trace_marker_recorded"], ["include_raw_sensitive_values", "omit_url_or_timestamp", "capture_outside_allowlist"], ["url_hash", "snapshot_hash", "domain_count", "redaction_policy_hash", "decision"], ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenCompressionHub"], 49, [URLS["chrome.cdp"], URLS["playwright.screenshots"], URLS["playwright.network"]], "collect_cdp_domain_snapshots_and_redacted_browser_state_manifest", "route_private_or_oversized_snapshot_to_context_review", "url_hash + viewport_hash + protocol_version + redaction_policy_hash"),
    action("browser.puppeteer_pdf_screenshot_viewport_pack", "Puppeteer PDF Screenshot Viewport Pack", "document_conversion", "Create a Puppeteer evidence pack with viewport, screenshot, full-page screenshot, PDF output, media emulation, and browser/version metadata.", "Agents need reproducible rendered-page artifacts for pages that must be archived, compared, or converted.", ["browser_worker", "local_function", "k8s_job"], ["MCP tool", "CLI", "HTTP API"], ["viewport_recorded", "screenshot_hash_recorded", "pdf_hash_recorded", "browser_version_recorded", "media_emulation_recorded"], ["archive_private_page_without_policy", "omit_viewport", "ignore_render_errors"], ["url_hash", "viewport_hash", "screenshot_hash", "pdf_hash", "browser_version"], ["OpenTemplatesHub", "OpenReceiptHub", "OpenContextHub", "OpenVerificationHub"], 47, [URLS["puppeteer.intro"], URLS["puppeteer.screenshots"], URLS["chrome.cdp"]], "render_page_with_declared_viewport_and_capture_screenshot_pdf_metadata", "route_private_page_or_render_error_to_review", "url_hash + viewport_hash + browser_version"),
    action("crawler.crawlee_request_queue_persistence_receipt", "Crawlee Request Queue Persistence Receipt", "search_retrieval", "Record Crawlee request queue/dataset/key-value-store state, unique keys, enqueue/dequeue counts, retry status, and crawl frontier receipts.", "Agents need crawl-frontier evidence instead of repeatedly rediscovering links or losing queue state.", ["browser_worker", "queue_worker", "local_job", "k8s_job"], ["MCP tool", "CLI", "queue command", "dashboard action"], ["request_queue_recorded", "unique_keys_recorded", "enqueue_count_recorded", "retry_count_recorded", "frontier_status_recorded"], ["crawl_private_area", "ignore_duplicate_key", "drop_failed_request_without_dlq"], ["queue_hash", "unique_key_count", "enqueued_count", "handled_count", "failed_count"], ["OpenStateHub", "OpenReceiptHub", "OpenHarnessHub", "OpenVerificationHub"], 48, [URLS["crawlee.introduction"], URLS["crawlee.request_storage"]], "read_crawl_frontier_storage_and_emit_queue_progress_receipt", "route_frontier_expansion_or_repeated_failure_to_review", "queue_name + seed_set_hash + policy_hash"),
    action("crawler.crawlee_autoscaled_browser_pool_guard", "Crawlee Autoscaled Browser Pool Guard", "workflow_orchestration", "Guard crawler concurrency, browser pool/session reuse, memory pressure, proxy policy, retry limits, and autoscaled workload receipts.", "Agents need browser-crawler runtime controls before scaling scraping or browser tasks into many concurrent workers.", ["browser_worker", "keda_worker", "k8s_job", "queue_worker"], ["MCP tool", "CLI", "HTTP API", "dashboard action"], ["concurrency_recorded", "session_pool_recorded", "memory_limit_recorded", "retry_budget_recorded", "policy_recorded"], ["evade_access_controls", "ignore_robots_or_terms", "run_unbounded_concurrency"], ["run_id_hash", "concurrency", "session_count", "retry_budget", "decision"], ["OpenOptimizationHub", "OpenHardeningHub", "OpenReceiptHub", "OpenHarnessHub"], 48, [URLS["crawlee.introduction"], URLS["scrapy.autothrottle"]], "collect_crawler_runtime_limits_session_pool_and_retry_policy", "route_unbounded_or_policy_violating_crawl_to_review", "run_id_hash + seed_set_hash + concurrency_policy_hash"),
    action("crawler.scrapy_autothrottle_compliance_receipt", "Scrapy AutoThrottle Compliance Receipt", "security_compliance", "Record Scrapy AutoThrottle configuration, download delays, latencies, target concurrency, retry pressure, and politeness policy compliance.", "Agents need crawl-politeness receipts before using spider output as approved source collection.", ["local_job", "queue_worker", "k8s_job"], ["CLI", "MCP tool", "dashboard action"], ["autothrottle_enabled", "download_delay_recorded", "latency_recorded", "target_concurrency_recorded", "policy_compliant"], ["disable_throttle_for_public_sites_without_policy", "ignore_429_or_robots", "retry_with_unbounded_pressure"], ["spider_name", "domain_hash", "delay_ms", "target_concurrency", "decision"], ["OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub", "OpenContextHub"], 48, [URLS["scrapy.autothrottle"], URLS["scrapy.overview"]], "inspect_spider_throttle_settings_latency_and_concurrency_metrics", "route_rate_limit_or_policy_violation_to_review", "spider_name + domain_hash + throttle_policy_hash"),
    action("crawler.scrapy_item_pipeline_schema_receipt", "Scrapy Item Pipeline Schema Receipt", "structured_extraction", "Validate Scrapy item outputs through pipeline schema, field completeness, source URL, duplicate key, error, and export receipts.", "Agents need structured extraction receipts before treating spider items as facts or company records.", ["local_job", "queue_worker", "k8s_job"], ["MCP tool", "CLI", "HTTP API"], ["item_schema_valid", "source_url_present", "duplicate_key_checked", "export_status_recorded", "error_count_recorded"], ["emit_item_without_source", "drop_validation_errors", "merge_duplicates_without_key"], ["spider_name", "item_schema_hash", "item_count", "duplicate_count", "error_count"], ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenReconciliationHub"], 47, [URLS["scrapy.overview"], URLS["crawlee.introduction"]], "validate_spider_items_against_schema_and_source_receipts", "route_schema_gap_or_duplicate_conflict_to_review", "spider_name + item_schema_hash + export_hash"),
    action("agent.openai_computer_call_loop_receipt", "OpenAI Computer Call Loop Receipt", "browser_automation", "Record each OpenAI computer-use loop step: task, returned computer_call actions, executed action order, screenshot output, previous response, and stop condition.", "Computer-use agents need action-loop receipts before UI work can be trusted or replayed.", ["browser_worker", "durable_workflow", "local_function", "human_review"], ["MCP tool", "HTTP API", "dashboard action"], ["computer_call_recorded", "actions_order_recorded", "screenshot_output_recorded", "previous_response_recorded", "stop_condition_recorded"], ["skip_screenshot_feedback", "execute_actions_out_of_order", "hide_failed_step"], ["run_id_hash", "call_id_hash", "step_index", "action_count", "decision"], ["OpenAgentHub", "OpenReceiptHub", "OpenHarnessHub", "OpenVerificationHub"], 50, [URLS["openai.computer_use"]], "record_computer_call_actions_execute_order_and_followup_screenshot_receipts", "route_missing_screenshot_or_failed_action_to_human_review", "run_id_hash + call_id_hash + step_index"),
    action("agent.openai_computer_use_allowlist_gate", "OpenAI Computer Use Allowlist Gate", "security_compliance", "Gate OpenAI computer-use actions by allowed domains, allowed action types, isolated browser/container policy, human approval classes, and usage-policy alignment.", "Computer-use agents can reach real sites and forms, so Teleon needs a browser-action boundary before execution.", ["browser_worker", "durable_workflow", "human_review", "cloud_function"], ["MCP tool", "HTTP API", "dashboard action"], ["domain_allowlist_checked", "action_allowlist_checked", "isolation_policy_checked", "human_approval_checked", "policy_alignment_recorded"], ["purchase_without_approval", "authenticated_flow_without_owner", "domain_not_allowlisted"], ["run_id_hash", "domain_hash", "action_type", "approval_status", "decision"], ["OpenHardeningHub", "OpenReviewHub", "OpenReceiptHub", "OpenAgentHub"], 50, [URLS["openai.computer_use"]], "check_domain_action_isolation_and_human_approval_policy_before_execution", "route_sensitive_or_unallowlisted_action_to_human_review", "run_id_hash + domain_hash + action_type + policy_hash"),
    action("agent.anthropic_computer_use_vm_boundary_review", "Anthropic Computer Use VM Boundary Review", "agent_sandbox_environment", "Review computer-use VM/container isolation, internet allowlist, sensitive-data exclusion, privilege scope, and desktop automation boundary.", "Computer-use agents need environment boundaries because they can see and control desktop UIs.", ["browser_worker", "managed_venv", "k8s_job", "human_review"], ["MCP tool", "CLI", "dashboard action"], ["vm_or_container_recorded", "privilege_scope_recorded", "allowlist_recorded", "sensitive_data_exclusion_recorded", "boundary_decision_recorded"], ["run_on_primary_desktop", "expose_sensitive_data", "grant_unbounded_internet"], ["environment_hash", "allowlist_hash", "privilege_scope", "sensitive_data_policy_hash", "decision"], ["OpenSandboxHub", "OpenHardeningHub", "OpenReceiptHub", "OpenReviewHub"], 50, [URLS["anthropic.computer_use"]], "inspect_computer_use_environment_isolation_and_sensitive_data_boundary", "route_unisolated_or_sensitive_environment_to_review", "environment_hash + allowlist_hash + privilege_scope"),
    action("agent.anthropic_prompt_injection_confirmation_gate", "Anthropic Prompt Injection Confirmation Gate", "human_approval_review", "Gate screenshot/page-content prompt-injection signals, classifier results, meaningful-consequence actions, cookie/terms/financial confirmations, and human override receipts.", "Computer-use agents need prompt-injection and affirmative-consent gates before following content found in pages or images.", ["browser_worker", "durable_workflow", "human_review"], ["MCP tool", "HTTP API", "dashboard action"], ["prompt_injection_signal_recorded", "classifier_result_recorded", "meaningful_consequence_checked", "human_confirmation_recorded", "override_recorded"], ["follow_page_instruction_over_user_goal", "accept_terms_without_approval", "financial_action_without_confirmation"], ["run_id_hash", "screenshot_hash", "signal_count", "approval_status", "decision"], ["OpenReviewHub", "OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub"], 50, [URLS["anthropic.computer_use"], URLS["openai.computer_use"]], "scan_screenshot_and_action_context_for_injection_and_consent_requirements", "route_injection_or_consent_action_to_human_review", "run_id_hash + screenshot_hash + action_type + policy_hash"),
    action("agent.stagehand_observe_act_replay_contract", "Stagehand Observe Act Replay Contract", "browser_automation", "Convert Stagehand observe results into reviewed act inputs with selector, method, arguments, cache status, replayability, and error handling receipts.", "Agents need a bridge between natural-language browser actions and deterministic replayable UI actions.", ["browser_worker", "local_function", "k8s_job", "human_review"], ["MCP tool", "CLI", "HTTP API"], ["observe_result_recorded", "method_recorded", "selector_recorded", "act_result_recorded", "replay_policy_recorded"], ["execute_unobserved_sensitive_action", "cache_wrong_selector_without_review", "hide_failed_act_result"], ["url_hash", "observe_hash", "selector_hash", "method", "decision"], ["OpenAgentHub", "OpenHarnessHub", "OpenReceiptHub", "OpenVerificationHub"], 50, [URLS["stagehand.observe"], URLS["stagehand.act"], URLS["stagehand.deterministic_agent"]], "observe_candidate_actions_validate_then_execute_single_step_act_receipt", "route_unexpected_method_or_selector_to_visual_review", "url_hash + observe_hash + method + selector_hash"),
    action("agent.stagehand_extract_schema_receipt", "Stagehand Extract Schema Receipt", "structured_extraction", "Record Stagehand extraction prompt, schema, page context, output validation, source handles, and fallback extraction path.", "Agents need schema-backed browser extraction receipts before converting web pages into Teleon objects.", ["browser_worker", "local_function", "cloud_function", "k8s_job"], ["MCP tool", "HTTP API", "CLI"], ["schema_recorded", "output_validated", "source_url_recorded", "page_context_recorded", "fallback_recorded"], ["extract_without_schema", "omit_source_url", "accept_invalid_output"], ["url_hash", "schema_hash", "field_count", "validation_status", "decision"], ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenReconciliationHub"], 49, [URLS["stagehand.extract"], URLS["stagehand.observe"]], "run_schema_bound_extraction_and_validate_output_receipt", "route_schema_gap_or_validation_failure_to_review", "url_hash + schema_hash + extraction_prompt_hash"),
    action("agent.stagehand_action_cache_cost_guard", "Stagehand Action Cache Cost Guard", "compression_context_budgeting", "Guard Stagehand action cache use, cache hits/misses, cached selector freshness, model-call avoidance, and invalidation policy.", "Agents can save tokens and money by replaying cached browser actions, but stale cached selectors need governance.", ["browser_worker", "local_function", "queue_worker"], ["MCP tool", "CLI", "HTTP API"], ["cache_status_recorded", "selector_freshness_recorded", "model_call_saved_recorded", "invalidation_policy_recorded", "miss_reason_recorded"], ["reuse_stale_cache_after_page_drift", "cache_secret_value", "hide_model_call_cost"], ["cache_key_hash", "cache_status", "selector_hash", "saved_call_count", "decision"], ["OpenCompressionHub", "OpenOptimizationHub", "OpenReceiptHub", "OpenHarnessHub"], 48, [URLS["stagehand.act"], URLS["stagehand.history_tracking"], URLS["stagehand.deterministic_agent"]], "check_action_cache_key_hit_status_selector_freshness_and_cost_receipt", "route_stale_cache_or_secret_cache_to_review", "cache_key_hash + url_hash + selector_hash"),
    action("agent.browser_use_cloud_task_recording_receipt", "Browser Use Cloud Task Recording Receipt", "browser_automation", "Record Browser Use cloud agent task prompt, browser/session mode, recording flag, profile, timeout, keep-alive, proxy setting, and output status.", "Agents need managed-browser task receipts before treating cloud browser output as an audited capability result.", ["browser_worker", "cloud_function", "durable_workflow", "human_review"], ["HTTP API", "MCP tool", "dashboard action"], ["task_prompt_recorded", "session_or_browser_mode_recorded", "recording_flag_recorded", "timeout_recorded", "output_status_recorded"], ["run_cloud_browser_without_task_boundary", "hide_proxy_or_profile_use", "retain_recording_without_policy"], ["task_hash", "session_hash", "mode", "recording_status", "decision"], ["OpenAgentHub", "OpenReceiptHub", "OpenEnvHub", "OpenHardeningHub"], 47, BROWSER_USE, "collect_cloud_agent_browser_session_config_and_recording_manifest", "route_recording_retention_or_profile_scope_to_review", "task_hash + session_hash + workspace_hash"),
    action("agent.browser_use_cdp_session_boundary_guard", "Browser Use CDP Session Boundary Guard", "agent_sandbox_environment", "Guard raw Browser Use browser sessions by CDP endpoint scope, profile ID, workspace, proxy, timeout, recording, and allowed automation client.", "Agents need a boundary between raw browser control and higher-level task agents when CDP sessions are exposed.", ["browser_worker", "cloud_function", "k8s_job", "human_review"], ["HTTP API", "MCP tool", "dashboard action"], ["cdp_scope_recorded", "profile_scope_recorded", "workspace_scope_recorded", "timeout_recorded", "client_allowlist_recorded"], ["share_cdp_endpoint_publicly", "attach_unapproved_client", "reuse_profile_across_tenants"], ["session_hash", "profile_hash", "workspace_hash", "client_hash", "decision"], ["OpenSandboxHub", "OpenEnvHub", "OpenReceiptHub", "OpenHardeningHub"], 48, [URLS["browser_use.quickstart"], URLS["chrome.cdp"]], "review_cdp_session_scope_profile_workspace_timeout_recording_and_client_policy", "route_public_cdp_or_cross_tenant_profile_to_review", "session_hash + profile_hash + client_hash"),
]


QUARANTINE = [
    {
        "item": "browser or computer-use action executed on a real account, purchase flow, terms/cookie consent, destructive UI, or financial workflow without a human approval receipt",
        "url": "https://developers.openai.com/api/docs/guides/tools-computer-use",
        "reason": "Computer-use tools can interact with the same sites, forms, and workflows as a person, so consequential actions require explicit approval and audit evidence.",
        "risk": "unsafe",
        "safe_alternative": "Use computer-use allowlist gates and prompt-injection confirmation gates.",
    },
    {
        "item": "authenticated browser storage state, profile directory, cookies, local storage, CDP endpoint, or cloud browser recording reused across tenants or logged without redaction",
        "url": "https://playwright.dev/docs/auth",
        "reason": "Browser state and recordings can expose private account data and session material.",
        "risk": "privacy",
        "safe_alternative": "Use auth-state redaction reviews and browser session boundary guards.",
    },
    {
        "item": "crawler or browser worker scales concurrency, bypasses throttling, ignores robots/terms/rate limits, or retries after 429 without a politeness policy receipt",
        "url": "https://docs.scrapy.org/en/latest/topics/autothrottle.html",
        "reason": "Ungoverned spidering can create abuse, source bans, incorrect evidence, and legal/compliance risk.",
        "risk": "unsafe",
        "safe_alternative": "Use crawl politeness throttle receipts and autoscaled browser pool guards.",
    },
    {
        "item": "browser test or agent run treats mocked network, blocked assets, HAR replay, service-worker traffic, or API route fulfillment as live production evidence without marking it",
        "url": "https://playwright.dev/docs/network",
        "reason": "Mocked or intercepted browser traffic can invalidate claims about real system behavior unless explicitly recorded.",
        "risk": "unsafe",
        "safe_alternative": "Use network route mock gates and API/UI contract parity checks.",
    },
    {
        "item": "model-driven browser action follows instructions found on a web page, screenshot, image, or document instead of the operator task without injection detection and confirmation",
        "url": "https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool",
        "reason": "Prompt injection through visible content can redirect UI agents into actions the operator did not intend.",
        "risk": "privacy",
        "safe_alternative": "Use prompt-injection confirmation gates and isolated computer-use environments.",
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
    marker = "## Batch 24 - Browser automation, computer use, crawler governance, and visual QA"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(
            text.rstrip()
            + f"\n\n{marker}\n\n"
            + "Official sources used for browser automation actionability, screenshots, traces, WebDriver/BiDi, CDP, Puppeteer, crawler queues/throttling, Stagehand, Browser Use, and computer-use safety gates.\n\n"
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
        "Playwright actionability preflight",
        "Playwright locator contract probe",
        "Playwright auth-state redaction review",
        "Playwright network route mock gate",
        "Playwright API/UI contract parity check",
        "Playwright trace/video artifact retention gate",
        "Selenium explicit wait locator health check",
        "WebDriver session capability grid route receipt",
        "WebDriver BiDi console/network event receipt",
        "CDP target lifecycle guard",
        "CDP DOM/accessibility/network snapshot pack",
        "Puppeteer PDF/screenshot viewport pack",
        "Crawlee request queue persistence receipt",
        "Crawlee autoscaled browser pool guard",
        "Scrapy AutoThrottle compliance receipt",
        "Scrapy item pipeline schema receipt",
        "OpenAI computer-call loop receipt",
        "OpenAI computer-use allowlist gate",
        "Anthropic computer-use VM boundary review",
        "Anthropic prompt-injection confirmation gate",
        "Stagehand observe/act replay contract",
        "Stagehand extract schema receipt",
        "Stagehand action-cache cost guard",
        "Browser Use cloud task recording receipt",
        "Browser Use CDP session boundary guard",
    ]
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["computer-use screenshot/action loop workflow", "browser actionability preflight workflow", "crawler politeness and frontier workflow", "visual artifact retention workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["browser action preflight endpoint", "computer-use approval gate endpoint", "crawler frontier receipt endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["browser automation worker", "computer-use isolated browser worker", "crawler autoscaled browser pool worker", "visual QA artifact worker"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["browser actionability MCP tool", "computer-use approval MCP tool", "browser evidence pack MCP tool"])
    write_json(
        ROOT / "catalog" / "browser-computer-use-patterns.json",
        {"schema": "common-capability-actions.browser_computer_use_patterns.v1", "patterns": patterns, "updated_at": NOW},
    )


def top_actions(actions: list[dict[str, object]], n: int, predicate=lambda a: True) -> list[dict[str, object]]:
    return sorted([a for a in actions if predicate(a)], key=lambda a: (-int(a["teleon_fit_score"]), str(a["action_id"])))[:n]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text(
        "# Top 50 Capability Actions\n\n"
        + "\n".join(f"{i}. `{a['action_id']}` - {a['display_name']} ({a['teleon_fit_score']}/50)" for i, a in enumerate(top_actions(actions, 50), 1))
        + "\n"
    )
    (reports / "top-20-agent-tools.md").write_text(
        "# Top 20 Agent Tools\n\n"
        + "\n".join(f"{i}. `{a['action_id']}` - {a['one_liner']}" for i, a in enumerate(top_actions(actions, 20, lambda a: "MCP tool" in a.get("agent_interfaces", []) or "HTTP API" in a.get("agent_interfaces", [])), 1))
        + "\n"
    )
    (reports / "top-20-quick-demos.md").write_text(
        "# Top 20 Quick Demos\n\n"
        + "\n".join(f"{i}. `{a['action_id']}` - {a['display_name']} ({', '.join(a.get('runtime_classes', [])[:3])})" for i, a in enumerate(top_actions(actions, 20, lambda a: "local_function" in a.get("runtime_classes", []) or "local_job" in a.get("runtime_classes", []) or "browser_worker" in a.get("runtime_classes", [])), 1))
        + "\n"
    )


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{a['action_id']}` ({a['teleon_fit_score']}/50): {a['one_liner']}" for a in ACTIONS)
    top_lines = "\n".join(f"- `{a['action_id']}` - {a['display_name']}" for a in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "browser-computer-use-worker-actions.md").write_text(
        f"""# Browser Automation, Computer Use, Crawler Governance, And Visual QA Actions

Batch completed: `{NOW}`

This slice extends the earlier browser automation catalog with explicit
actionability checks, selector/locator contracts, authenticated browser-state
boundaries, network mock and API/UI parity gates, WebDriver/BiDi and CDP event
receipts, crawler-frontier and politeness controls, Stagehand observe/act
contracts, Browser Use session guards, and computer-use safety gates.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Browser automation should become a governed runtime class with typed
  actionability, locator, network, screenshot, trace, session, and redaction
  receipts.
- Computer-use agents need a screenshot/action loop receipt, isolated runtime
  boundary, domain/action allowlists, prompt-injection detection, and human
  approval for consequential actions.
- Crawler workers need frontier persistence, deduplication, retry/DLQ,
  politeness, AutoThrottle, concurrency, and source-item schema receipts.
- Visual QA and rendered-page evidence need retention/redaction policies;
  traces and screenshots are useful evidence but may contain private data.
- Browser-state reuse is a security boundary. Profiles, cookies, local
  storage, recordings, CDP endpoints, and cloud browser sessions need scoped
  ownership and audit.

## Honest Gaps

- No browser, crawler, computer-use tool, cloud browser, CDP endpoint, website,
  account, authenticated profile, screenshot, paid API, model provider,
  container, or cloud resource was launched or called by this batch.
- Source pages were used as public documentation for candidate capability
  design, not as proof that any local browser integration exists or is safe.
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

Current status: twenty-four bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 24 added browser automation, computer-use, crawler governance, and visual
QA actions. The highest-fit additions include computer-use allowlist gates,
prompt-injection confirmation gates, Playwright actionability and auth-state
reviews, Stagehand observe/act replay contracts, trace artifact retention
gates, and isolated computer-use environment reviews.

Strategic finding:

Teleon should treat browser automation as a high-evidence runtime adapter. The
stable CapabilityTask needs receipts for UI actionability, locator drift,
browser state, screenshot/trace artifacts, network realism, crawl politeness,
and human approval before a browser or computer-use implementation can replace
a deterministic API/tool path.

No packages were installed. No browsers, crawlers, containers, cloud resources,
secrets, paid APIs, model providers, websites, CDP endpoints, or authenticated
profiles were used by this batch.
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
    state["batch_24"] = {
        "slice": SLICE,
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": "reports/browser-computer-use-worker-actions.md",
        "source_focus": [
            "Playwright actionability, screenshots, traces, network interception, API testing, authentication, and best practices",
            "Selenium/WebDriver, WebDriver BiDi, Chrome DevTools Protocol, Puppeteer, Crawlee, and Scrapy",
            "Stagehand observe/act/extract, Browser Use cloud/browser sessions, OpenAI computer use, and Anthropic computer use",
        ],
    }
    state["last_batch"] = {
        "batch": BATCH,
        "completed_at": NOW,
        "slice": SLICE,
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": state["batch_24"]["primary_report"],
        "source_focus": state["batch_24"]["source_focus"],
    }
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 24 - Browser automation, computer use, crawler governance, and visual QA"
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
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Updated `catalog/mcp-patterns.json`.
- Added `catalog/browser-computer-use-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/browser-computer-use-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Browser actions need actionability, selector, target, screenshot, trace,
  and network receipts before promotion.
- Computer-use loops need screenshot/action ordering, domain/action allowlists,
  isolated runtimes, prompt-injection gates, and human approval classes.
- Authenticated browser state, recordings, and CDP endpoints are sensitive
  runtime boundaries.
- Crawler workers need queue persistence, deduplication, retry/DLQ, politeness,
  and source-item schema receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No browser, crawler, website, account, profile, model provider, cloud
  browser, container, cloud resource, paid API, or computer-use runtime was
  called.

Next research slice: {NEXT_SLICE}.
"""
        )

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 24" not in status_text:
        status_path.write_text(
            status_text.rstrip()
            + f"""

## Batch 24

Completed browser automation, computer-use, crawler governance, and visual QA
research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/browser-computer-use-worker-actions.md
```

New high-fit browser/computer-use candidates:

- `browser.playwright_actionability_preflight`
- `browser.playwright_auth_state_redaction_review`
- `browser.playwright_trace_video_artifact_retention_gate`
- `agent.openai_computer_call_loop_receipt`
- `agent.openai_computer_use_allowlist_gate`
- `agent.anthropic_computer_use_vm_boundary_review`
- `agent.anthropic_prompt_injection_confirmation_gate`
- `agent.stagehand_observe_act_replay_contract`
- `browser.cdp_target_lifecycle_guard`
- `crawler.scrapy_autothrottle_compliance_receipt`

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
