# Browser Automation, Web Extraction, And Visual QA Worker Actions

Completed: `2026-06-09T17:04:11Z`

Research slice: browser automation, public-page crawling, rendered extraction,
screenshot receipts, browser traces, network evidence, visual QA, accessibility
checks, and safe continuous page monitoring.

## New Actions

- `browser.public_page_render_snapshot` (50): Render an authorized public URL in a browser worker and emit DOM, title, text, screenshot, network, timing, and source-hash receipts.
- `browser.full_page_screenshot_receipt` (48): Capture a full-page screenshot with viewport, browser version, clip policy, file hash, and redaction status.
- `browser.element_screenshot_receipt` (47): Capture a screenshot of a selected element with locator, bounding box, visibility assertion, and artifact hash.
- `browser.visual_diff_assertion` (50): Compare screenshots against approved baselines with diff thresholds, deterministic style rules, environment metadata, and review routing.
- `browser.dom_text_extract_schema` (49): Extract visible text, selected attributes, headings, links, and timestamps from rendered DOM into a typed schema with source handles.
- `browser.link_discovery_crawl_queue` (48): Discover, normalize, deduplicate, prioritize, and enqueue public links from pages, sitemaps, and allowed crawl seeds.
- `browser.robots_policy_check` (50): Fetch and evaluate robots.txt/crawl policy before crawling or browser-rendering public URLs, recording allow/deny and crawl-delay context.
- `browser.crawl_politeness_throttle` (49): Apply per-origin concurrency, delay, retry, auto-throttle, and budget limits before fetching or rendering public pages.
- `browser.network_request_capture` (49): Capture page request/response metadata, status codes, selected headers, resource types, and timing without storing sensitive payloads.
- `browser.har_mock_replay_gate` (47): Gate browser tests or agent browser flows against approved network mocks/HAR-like fixtures with request coverage and live-call detection.
- `browser.websocket_frame_capture` (46): Capture WebSocket open/close events and redacted frame metadata for pages that update live without full reloads.
- `browser.form_flow_dry_run` (48): Exercise form-filling workflows against fixtures, staging pages, or no-submit mode and emit field, validation, and submit-intent receipts.
- `browser.trace_artifact_pack` (50): Persist browser traces with action log, screenshots, DOM snapshots, console, network summary, metadata, and artifact hashes.
- `browser.accessibility_scan_receipt` (49): Run automated accessibility checks for a page or component and record rule set, violations, incomplete checks, scope, and manual-review needs.
- `browser.lighthouse_budget_check` (49): Collect Lighthouse reports for selected URLs and assert performance/accessibility/SEO budgets with local artifact receipts.
- `browser.pdf_render_capture` (46): Render an authorized web page to PDF with page format, print CSS, browser version, output hash, and source URL receipt.
- `browser.dynamic_content_wait_strategy` (48): Apply explicit waits, locator assertions, network waits, and timeout policy for dynamic pages before extraction or screenshot capture.
- `browser.cdp_dom_network_snapshot` (48): Use Chrome DevTools Protocol domains to capture selected DOM, Network, Performance, Console, and Page evidence for a browser run.
- `browser.download_artifact_receipt` (47): Wait for a browser-triggered download, save the artifact, hash it, infer content type, and attach source page/context receipts.
- `browser.multi_tab_window_guard` (46): Track popup, new tab, and window handles during browser flows so actions stay scoped to the intended page.
- `browser.rendered_page_change_monitor` (50): Periodically render authorized pages and compare DOM, screenshot, title, network, and extracted-record hashes for change events.

## Top Teleon Candidates

1. `browser.public_page_render_snapshot` - Public Page Render Snapshot (50)
2. `browser.rendered_page_change_monitor` - Rendered Page Change Monitor (50)
3. `browser.robots_policy_check` - Robots Policy Check (50)
4. `browser.trace_artifact_pack` - Trace Artifact Pack (50)
5. `browser.visual_diff_assertion` - Visual Diff Assertion (50)
6. `browser.accessibility_scan_receipt` - Accessibility Scan Receipt (49)
7. `browser.crawl_politeness_throttle` - Crawl Politeness Throttle (49)
8. `browser.dom_text_extract_schema` - DOM Text Extract Schema (49)
9. `browser.lighthouse_budget_check` - Lighthouse Budget Check (49)
10. `browser.network_request_capture` - Network Request Capture (49)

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

- browser or crawler worker that bypasses robots, terms, access controls, paywalls, or private dashboards
- proxy rotation, fingerprint evasion, or CAPTCHA bypass packaged as a standard crawl capability
- credential, cookie, or browser-session reuse across accounts without explicit authorization and scoping
- real form submit, purchase, email send, account change, or payment action from a browser worker without approval
- screenshot, trace, HAR, or downloaded artifact storage with unredacted secrets, PII, tokens, cookies, or private payloads

## Primary Sources

- https://playwright.dev/docs/screenshots
- https://playwright.dev/docs/test-snapshots
- https://playwright.dev/docs/trace-viewer
- https://playwright.dev/docs/network
- https://playwright.dev/docs/test-assertions
- https://playwright.dev/docs/accessibility-testing
- https://playwright.dev/docs/api/class-apirequestcontext
- https://playwright.dev/docs/downloads
- https://playwright.dev/docs/api/class-page#page-pdf
- https://pptr.dev/guides/screenshots
- https://pptr.dev/guides/page-interactions
- https://www.selenium.dev/documentation/webdriver/waits/
- https://www.selenium.dev/documentation/webdriver/interactions/windows/
- https://crawlee.dev/js/docs/introduction
- https://docs.scrapy.org/en/latest/intro/overview.html
- https://docs.scrapy.org/en/latest/topics/request-response.html
- https://docs.scrapy.org/en/latest/topics/autothrottle.html
- https://chromedevtools.github.io/devtools-protocol/
- https://github.com/GoogleChrome/lighthouse-ci/blob/main/docs/configuration.md
- https://github.com/dequelabs/axe-core/blob/develop/README.md
- https://developers.google.com/search/docs/crawling-indexing/robots/intro

## Honest Gaps

- No browser, crawler, accessibility engine, Lighthouse runner, or WebDriver
  process was installed or executed.
- No public website was crawled by a local script.
- No cookies, credentials, sessions, paid APIs, cloud resources, or containers
  were used.
