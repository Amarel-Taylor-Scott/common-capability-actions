# Browser Automation, Computer Use, Crawler Governance, And Visual QA Actions

Batch completed: `2026-06-09T22:42:31Z`

This slice extends the earlier browser automation catalog with explicit
actionability checks, selector/locator contracts, authenticated browser-state
boundaries, network mock and API/UI parity gates, WebDriver/BiDi and CDP event
receipts, crawler-frontier and politeness controls, Stagehand observe/act
contracts, Browser Use session guards, and computer-use safety gates.

## Sources

- Playwright Installation: https://playwright.dev/docs/intro
- Auto-waiting: https://playwright.dev/docs/actionability
- Screenshots: https://playwright.dev/docs/screenshots
- Trace Viewer: https://playwright.dev/docs/trace-viewer
- Network: https://playwright.dev/docs/network
- API testing: https://playwright.dev/docs/api-testing
- Authentication: https://playwright.dev/docs/auth
- Best Practices: https://playwright.dev/docs/best-practices
- WebDriver: https://www.selenium.dev/documentation/webdriver/
- Waiting Strategies: https://www.selenium.dev/documentation/webdriver/waits/
- WebDriver: https://www.w3.org/TR/webdriver2/
- WebDriver BiDi: https://w3c.github.io/webdriver-bidi/
- Chrome DevTools Protocol: https://chromedevtools.github.io/devtools-protocol/
- Puppeteer: https://pptr.dev/
- Screenshots: https://pptr.dev/guides/screenshots
- Crawlee Introduction: https://crawlee.dev/js/docs/introduction
- Request storage: https://crawlee.dev/docs/guides/request-storage
- Scrapy at a glance: https://docs.scrapy.org/en/latest/intro/overview.html
- AutoThrottle extension: https://docs.scrapy.org/en/latest/topics/autothrottle.html
- Browser Use Quick start: https://docs.browser-use.com/
- Introducing Stagehand: https://docs.stagehand.dev/
- Act: https://docs.stagehand.dev/v3/basics/act
- Extract: https://docs.stagehand.dev/v3/basics/extract
- Observe: https://docs.stagehand.dev/v3/basics/observe
- Deterministic Agent Scripts: https://docs.stagehand.dev/v3/best-practices/deterministic-agent
- Computer Use Agents: https://docs.stagehand.dev/v3/best-practices/computer-use-agents
- History Tracking: https://docs.stagehand.dev/v3/best-practices/history-tracking
- Computer use: https://developers.openai.com/api/docs/guides/tools-computer-use
- Computer use tool: https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool

## New Actions

- `browser.playwright_actionability_preflight` (50/50): Preflight a planned browser action against visibility, stability, hit-target, enabled, editable, timeout, and force-override rules before execution.
- `browser.playwright_locator_contract_probe` (49/50): Probe page locators by role, label, text, test ID, and fallback CSS/XPath, then emit a drift-aware locator contract receipt.
- `browser.playwright_auth_state_redaction_review` (50/50): Review browser storage state, cookies, local storage, session owner, retention, redaction, and reuse policy before authenticated browser automation.
- `browser.playwright_network_route_mock_gate` (49/50): Gate Playwright network interception, request blocking, route fulfillment, HAR replay, WebSocket capture, and service-worker visibility before a browser test or agent run.
- `browser.playwright_api_ui_contract_parity_check` (48/50): Compare APIRequestContext responses with rendered UI state, validating status, schema, source handles, and visible result parity.
- `browser.playwright_trace_video_artifact_retention_gate` (50/50): Gate browser trace, screenshot, video, console, network, and attachment artifact retention with redaction and failure-only policies.
- `browser.selenium_explicit_wait_locator_health_check` (48/50): Check Selenium locator health using explicit waits, timeout budgets, expected conditions, stale-element handling, and implicit-wait conflict detection.
- `browser.webdriver_session_capability_grid_route_receipt` (47/50): Record WebDriver capabilities, browser version, platform, remote endpoint, grid node, session lifecycle, and teardown status.
- `browser.webdriver_bidi_console_network_event_receipt` (48/50): Record WebDriver BiDi console, log, browsing context, network, script, and error events during browser automation.
- `browser.cdp_target_lifecycle_guard` (49/50): Guard CDP browser/page targets, websocket debugger URLs, attach/detach events, tab activation, close behavior, and multi-client replacement risk.
- `browser.cdp_dom_accessibility_network_snapshot_pack` (49/50): Capture a CDP-backed DOM, accessibility, network, page, runtime, and tracing metadata pack for a browser state.
- `browser.puppeteer_pdf_screenshot_viewport_pack` (47/50): Create a Puppeteer evidence pack with viewport, screenshot, full-page screenshot, PDF output, media emulation, and browser/version metadata.
- `crawler.crawlee_request_queue_persistence_receipt` (48/50): Record Crawlee request queue/dataset/key-value-store state, unique keys, enqueue/dequeue counts, retry status, and crawl frontier receipts.
- `crawler.crawlee_autoscaled_browser_pool_guard` (48/50): Guard crawler concurrency, browser pool/session reuse, memory pressure, proxy policy, retry limits, and autoscaled workload receipts.
- `crawler.scrapy_autothrottle_compliance_receipt` (48/50): Record Scrapy AutoThrottle configuration, download delays, latencies, target concurrency, retry pressure, and politeness policy compliance.
- `crawler.scrapy_item_pipeline_schema_receipt` (47/50): Validate Scrapy item outputs through pipeline schema, field completeness, source URL, duplicate key, error, and export receipts.
- `agent.openai_computer_call_loop_receipt` (50/50): Record each OpenAI computer-use loop step: task, returned computer_call actions, executed action order, screenshot output, previous response, and stop condition.
- `agent.openai_computer_use_allowlist_gate` (50/50): Gate OpenAI computer-use actions by allowed domains, allowed action types, isolated browser/container policy, human approval classes, and usage-policy alignment.
- `agent.anthropic_computer_use_vm_boundary_review` (50/50): Review computer-use VM/container isolation, internet allowlist, sensitive-data exclusion, privilege scope, and desktop automation boundary.
- `agent.anthropic_prompt_injection_confirmation_gate` (50/50): Gate screenshot/page-content prompt-injection signals, classifier results, meaningful-consequence actions, cookie/terms/financial confirmations, and human override receipts.
- `agent.stagehand_observe_act_replay_contract` (50/50): Convert Stagehand observe results into reviewed act inputs with selector, method, arguments, cache status, replayability, and error handling receipts.
- `agent.stagehand_extract_schema_receipt` (49/50): Record Stagehand extraction prompt, schema, page context, output validation, source handles, and fallback extraction path.
- `agent.stagehand_action_cache_cost_guard` (48/50): Guard Stagehand action cache use, cache hits/misses, cached selector freshness, model-call avoidance, and invalidation policy.
- `agent.browser_use_cloud_task_recording_receipt` (47/50): Record Browser Use cloud agent task prompt, browser/session mode, recording flag, profile, timeout, keep-alive, proxy setting, and output status.
- `agent.browser_use_cdp_session_boundary_guard` (48/50): Guard raw Browser Use browser sessions by CDP endpoint scope, profile ID, workspace, proxy, timeout, recording, and allowed automation client.

## Highest-Fit Candidates

- `agent.anthropic_computer_use_vm_boundary_review` - Anthropic Computer Use VM Boundary Review
- `agent.anthropic_prompt_injection_confirmation_gate` - Anthropic Prompt Injection Confirmation Gate
- `agent.openai_computer_call_loop_receipt` - OpenAI Computer Call Loop Receipt
- `agent.openai_computer_use_allowlist_gate` - OpenAI Computer Use Allowlist Gate
- `agent.stagehand_observe_act_replay_contract` - Stagehand Observe Act Replay Contract
- `browser.playwright_actionability_preflight` - Playwright Actionability Preflight
- `browser.playwright_auth_state_redaction_review` - Playwright Auth State Redaction Review
- `browser.playwright_trace_video_artifact_retention_gate` - Playwright Trace Video Artifact Retention Gate
- `agent.stagehand_extract_schema_receipt` - Stagehand Extract Schema Receipt
- `browser.cdp_dom_accessibility_network_snapshot_pack` - CDP DOM Accessibility Network Snapshot Pack
- `browser.cdp_target_lifecycle_guard` - CDP Target Lifecycle Guard
- `browser.playwright_locator_contract_probe` - Playwright Locator Contract Probe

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
