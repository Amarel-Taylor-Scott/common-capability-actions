# Quarantine Report

Current quarantine items: 773

## shared-key LLM endpoint

- URL: research://batch-1-side-agent-report
- Risk: shared_key
- Reason: Shared API keys or communal LLM endpoints cannot become reusable capability infrastructure.
- Safe alternative: Use provider-authenticated endpoints with scoped credentials, policy gates, and no key material in catalog entries.

## paywall or private scraping worker

- URL: research://batch-1-side-agent-report
- Risk: privacy
- Reason: Bypass scraping and private-system scraping are outside the allowed discovery scope.
- Safe alternative: Use official public sources, authorized APIs, or user-provided documents with source receipts.

## destructive infrastructure automation without approval

- URL: research://batch-1-side-agent-report
- Risk: destructive
- Reason: Delete, scale-down, revoke, rotate, migrate, or mutate operations require explicit approval and rollback plans.
- Safe alternative: Model destructive operations as proposal-only CapabilityActions routed through human approval.

## secret-logging demo

- URL: research://batch-1-side-agent-report
- Risk: secret_leak
- Reason: Examples that print environment variables, tokens, connection strings, or request secrets are unsafe as catalog candidates.
- Safe alternative: Use redacted fixture values and explicit no-secret logging checks in quick demos.

## auto-install unreviewed MCP server

- URL: https://modelcontextprotocol.io/registry/terms-of-service
- Risk: unsafe
- Reason: Registry discovery is metadata, not trust; unreviewed servers must not be installed or exposed to agents automatically.
- Safe alternative: Fetch metadata, validate manifests, run read-only conformance checks, and require review before tool visibility.

## unrestricted stdio MCP server with shell or filesystem access

- URL: https://modelcontextprotocol.io/specification/2025-06-18/basic/transports
- Risk: unsafe
- Reason: Local stdio servers can inherit machine context and should not receive broad filesystem, environment, or command authority by default.
- Safe alternative: Use scoped read-only adapter cards with allowed roots, no shell execution, and invocation receipts.

## remote MCP server without auth or Origin validation

- URL: https://modelcontextprotocol.io/specification/2025-06-18/basic/transports
- Risk: unsafe
- Reason: Remote Streamable HTTP servers need transport security controls before exposure to clients or agents.
- Safe alternative: Run transport security checks for Origin validation, localhost binding, and authorization posture.

## MCP token passthrough or token logging

- URL: https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization
- Risk: secret_leak
- Reason: Tokens must be audience-bound and protected; token passthrough or logging is unsafe for agent tool infrastructure.
- Safe alternative: Use OAuth audience/scope checks, never put tokens in query strings, and redact credentials from receipts.

## MCP prompt or tool description injection normalized as a skill

- URL: https://modelcontextprotocol.io/specification/2025-06-18/server/prompts
- Risk: unsafe
- Reason: Prompt templates and tool descriptions can carry unsafe instructions; they must be audited before use.
- Safe alternative: Audit prompt templates, preserve source hashes, and expose only reviewed prompts through policy.

## curated free-LLM list entry without official provider verification

- URL: https://github.com/mnfst/awesome-free-llm-apis
- Risk: unsafe
- Reason: Curated lists are useful discovery seeds but can be stale, promotional, region-specific, or inconsistent with current provider docs.
- Safe alternative: Classify list entries as metadata-only until official provider docs confirm availability, limits, billing, terms, and auth requirements.

## shared or community LLM API key for free inference

- URL: research://batch-6-official-llm-endpoint-due-diligence
- Risk: shared_key
- Reason: Shared keys collapse identity, quota, billing, abuse controls, and audit boundaries.
- Safe alternative: Use provider-authenticated keys scoped to the actor or project, with budget guards and redacted receipts.

## unlimited free LLM proxy or bypass endpoint

- URL: research://batch-6-official-llm-endpoint-due-diligence
- Risk: bypass
- Reason: Unlimited or bypass claims conflict with official rate-limit, billing, and provider-terms models and are not safe capability infrastructure.
- Safe alternative: Use official free, unpaid, included, trial, or paid-required classifications with explicit rate-limit and budget policy.

## paid-required endpoint mislabeled as free

- URL: https://docs.together.ai/docs/billing-credits
- Risk: unsafe
- Reason: Official provider docs may require prepaid credits or a minimum purchase even when third-party pages describe the service as free.
- Safe alternative: Classify the provider as paid-required or trial-credit-only until current official billing docs prove no-cost access.

## automatic collections, refunds, payment retries, or subscription changes without approval

- URL: https://docs.stripe.com/webhooks
- Risk: destructive
- Reason: Financial mutations and customer communications need explicit policy, audit receipts, and review boundaries.
- Safe alternative: Use invoice/payment event normalization plus human-approved dunning, refund, collections, or subscription-state actions.

## PHI or claims data movement without authorization, consent, or BAA review

- URL: https://build.fhir.org/ig/HL7/smart-app-launch/scopes-and-launch-context.html
- Risk: privacy
- Reason: Healthcare records and claims can expose PHI and require scoped authorization and data-minimizing receipts.
- Safe alternative: Use SMART/FHIR scope gates, redacted receipts, authorized sources, and review before movement or indexing.

## sanctions match auto-clear or auto-block without human review

- URL: https://ofac.treasury.gov/sanctions-list-service
- Risk: unsafe
- Reason: Sanctions data can produce ambiguous matches; automated clearance or blocking without policy can cause serious business and compliance harm.
- Safe alternative: Refresh official sources, record match thresholds, and route possible hits to compliance review.

## legal advice, filing, or signature routing without attorney or customer approval

- URL: https://developers.docusign.com/platform/webhooks/connect/
- Risk: unsafe
- Reason: Legal workflows can alter rights and obligations; status sync is safe, but legal actions need review.
- Safe alternative: Generate status receipts and evidence packets while requiring human approval for advice, filings, sends, or signature routing.

## tariff classification or customs filing without broker or human review

- URL: https://www.cbp.gov/trade/automated/ace
- Risk: destructive
- Reason: Customs filings and classifications have legal and financial consequences and must not be treated as autonomous agent outputs.
- Safe alternative: Refresh official HTS/CATAIR sources and produce review packets for licensed broker or authorized human approval.

## auto-merge, deploy, rollback, or rerun based on partial CI status

- URL: https://docs.github.com/en/rest/actions/workflow-runs
- Risk: destructive
- Reason: CI/CD status can be incomplete, flaky, in progress, or scoped to the wrong commit; side effects require a gate receipt and approval policy.
- Safe alternative: Use workflow/check/deployment evidence packs and human-approved promotion gates.

## raw secret export or agent-visible secret scanning payload

- URL: https://docs.github.com/en/rest/secret-scanning/secret-scanning
- Risk: secret_leak
- Reason: Secret scanning should route redacted metadata and revocation tasks, never raw secret material into agent context or logs.
- Safe alternative: Redact secret values, preserve alert IDs and secret type, and route revocation under review policy.

## IAM privilege expansion or cloud remediation without review

- URL: https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html
- Risk: destructive
- Reason: Policy changes and cloud remediation can grant access, delete resources, or break production.
- Safe alternative: Use read-only diff, access-analysis receipts, and explicit human approval for mutations.

## Kubernetes admission enforcement or fail-open policy changes without dry-run evidence

- URL: https://kubernetes.io/docs/reference/access-authn-authz/admission-controllers/
- Risk: unsafe
- Reason: Admission policy changes can block workloads or silently permit unsafe ones.
- Safe alternative: Run dry-run policy evaluation, record violations, and require review before enforcement-mode changes.

## incident auto-resolve, suppress, or page-external action without routing policy

- URL: https://prometheus.io/docs/alerting/latest/alertmanager/
- Risk: unsafe
- Reason: Incident actions affect availability, customer trust, and on-call load; dedupe/routing must be policy-bound.
- Safe alternative: Normalize alerts, dedupe by fingerprint or key, route by policy, and require review for suppression or external communication.

## full refresh, backfill, cursor reset, or state rewrite without dry-run and approval

- URL: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/backfill.html
- Risk: destructive
- Reason: Backfills and state resets can overwrite, duplicate, or replay large volumes of data.
- Safe alternative: Generate dry-run interval/state receipts, estimate impact, and require human approval before execution.

## production schema auto-alter or column drop from drift detection alone

- URL: https://docs.cloud.google.com/bigquery/docs/information-schema-intro
- Risk: destructive
- Reason: Metadata drift detection is evidence, not authorization to mutate production tables.
- Safe alternative: Emit schema-drift receipts and route breaking changes through review and migration plans.

## reverse ETL sync to operational SaaS without freshness, PII, and approval gates

- URL: https://docs.getcensus.com/syncs/overview
- Risk: privacy
- Reason: Reverse ETL mutates customer-facing or revenue-facing systems and can leak sensitive data.
- Safe alternative: Use source freshness, PII classification, destination-mode, row-count, and approval gates before sync.

## unbounded agent-generated warehouse query without cost guard

- URL: https://docs.cloud.google.com/bigquery/docs/information-schema-intro
- Risk: destructive
- Reason: Generated SQL can scan large tables, leak sensitive data, or exceed budget.
- Safe alternative: Require query cost estimates, partition-filter checks, and budget receipts before execution.

## analytics event or tracking-plan change that silently accepts unknown PII fields

- URL: https://www.rudderstack.com/learn/data-strategy/tracking-plans-as-code/
- Risk: privacy
- Reason: Event-schema drift can pollute analytics and leak sensitive fields into downstream tools.
- Safe alternative: Validate events against versioned tracking plans and quarantine unknown events or sensitive properties.

## auto-promote prompt, model, or agent version without eval receipt and approval

- URL: https://docs.langchain.com/langsmith/manage-prompts
- Risk: unsafe
- Reason: Prompt/model changes can regress behavior, safety, cost, or tool-use boundaries and need evidence-gated promotion.
- Safe alternative: Use versioned eval receipts, release gates, rollback targets, and human approval for production promotion.

## LLM-as-judge score treated as ground truth without rubric, calibration, or review path

- URL: https://docs.langchain.com/langsmith/evaluation-concepts
- Risk: unsafe
- Reason: LLM judges can be inconsistent, biased, or underspecified; scalar scores alone are not trustworthy promotion authority.
- Safe alternative: Record rubric version, judge model, threshold, reasoning, calibration, disagreement, and human-review routing.

## production trace, prompt, feedback, or label export containing secrets or PII

- URL: https://opentelemetry.io/docs/specs/semconv/gen-ai/
- Risk: privacy
- Reason: AI traces and prompt variables can contain sensitive user data, credentials, system prompts, and business context.
- Safe alternative: Apply redaction, sampling, scope policy, and source receipts before storage, export, or review assignment.

## red-team or safety probes executed against live users, live tools, or live customer systems without sandbox approval

- URL: https://www.promptfoo.dev/docs/guides/llm-redteaming/
- Risk: unsafe
- Reason: Red-team probes can trigger unsafe outputs, tool calls, abuse systems, or customer-visible behavior.
- Safe alternative: Generate suites separately, run in sandbox or approved target scope, and require review before live execution.

## labeling or human-review queue with sensitive examples and no redaction, consent, rubric, or adjudication policy

- URL: https://labelstud.io/guide/task_format
- Risk: privacy
- Reason: Human review expands data exposure and can turn low-quality labels into false ground truth.
- Safe alternative: Use redacted task batches, reviewer instructions, rubric versions, access controls, and consensus/adjudication receipts.

## browser or crawler worker that bypasses robots, terms, access controls, paywalls, or private dashboards

- URL: https://developers.google.com/search/docs/crawling-indexing/robots/intro
- Risk: privacy
- Reason: Browser automation must not normalize private or disallowed crawling as a reusable capability.
- Safe alternative: Use public authorized pages, official APIs, user-provided documents, robots-policy receipts, and bounded crawl policies.

## proxy rotation, fingerprint evasion, or CAPTCHA bypass packaged as a standard crawl capability

- URL: https://crawlee.dev/js/docs/introduction
- Risk: unsafe
- Reason: Evasion-oriented scraping creates legal, operational, and trust risk when treated as a default worker pattern.
- Safe alternative: Prefer official APIs, public data exports, permissioned crawls, conservative rate limits, and human review for blocked sources.

## credential, cookie, or browser-session reuse across accounts without explicit authorization and scoping

- URL: https://playwright.dev/docs/network
- Risk: secret_leak
- Reason: Browser traces, cookies, headers, and storage state can expose credentials or cross account boundaries.
- Safe alternative: Use fixture sessions, scoped test credentials, redaction, no credential capture, and account-bound receipts.

## real form submit, purchase, email send, account change, or payment action from a browser worker without approval

- URL: https://pptr.dev/guides/page-interactions
- Risk: destructive
- Reason: Browser agents can perform real external side effects if clicks and forms are not gated.
- Safe alternative: Use dry-run/no-submit mode, staging fixtures, mocked network routes, and human approval before side-effecting submits.

## screenshot, trace, HAR, or downloaded artifact storage with unredacted secrets, PII, tokens, cookies, or private payloads

- URL: https://playwright.dev/docs/trace-viewer
- Risk: privacy
- Reason: Browser evidence artifacts are useful receipts but can contain sensitive page content or network data.
- Safe alternative: Hash and redact artifacts, store only required metadata where possible, and require retention and access policies.

## production feature flag or remote config rollout without approval, audit receipt, and rollback plan

- URL: research://batch-12-product-growth
- Risk: destructive
- Reason: Release and targeting changes can expose production users and must be proposal-first unless an explicit policy allows automation.
- Safe alternative: Use flag rollout policy checks, guardrail metrics, approval routes, and rollback receipts before mutation.

## experiment stop or ship decision from partial metrics, peeking, SRM, or missing guardrails

- URL: research://batch-12-product-growth
- Risk: unsafe
- Reason: Experiment decisions made from invalid populations or incomplete guardrails can ship harmful product changes.
- Safe alternative: Require assignment receipts, exposure validation, SRM checks, guardrail metric snapshots, and review packets.

## notification or campaign send without consent, preference, suppression, or frequency-cap checks

- URL: https://documentation.onesignal.com/reference/create-message
- Risk: privacy
- Reason: Messaging workflows can spam users or violate opt-out preferences when send gates are skipped.
- Safe alternative: Run notification preference gates and dry-run send packets before any real delivery.

## audience or cohort sync with PII or sensitive traits without consent and destination allowlist

- URL: research://batch-12-product-growth
- Risk: privacy
- Reason: Audience export can leak sensitive segments into downstream tools if policy checks are not enforced.
- Safe alternative: Filter against consent, destination allowlists, suppression policy, and redaction receipts before sync.

## recommendation or personalization decision using sensitive attributes, unreviewed objectives, or no feedback audit trail

- URL: https://docs.aws.amazon.com/personalize/latest/dg/how-it-works.html
- Risk: unsafe
- Reason: Personalization systems need dataset, objective, filter, and feedback governance before use by agents.
- Safe alternative: Use approved dataset versions, eligibility filters, feedback ingestion, and recommendation receipts.

## billing provider webhook mutation without signature verification, durable event receipt, and idempotency key

- URL: https://docs.stripe.com/webhooks
- Risk: unsafe
- Reason: Payment and subscription events can be duplicated, forged, delayed, or delivered out of order; downstream mutations must wait for verification and durable receipts.
- Safe alternative: Verify provider authenticity, persist the event, dedupe by event ID, and process through idempotent queue workers.

## entitlement grant or revoke from unverified billing state

- URL: https://docs.stripe.com/billing/entitlements
- Risk: destructive
- Reason: Feature access changes affect customer contracts and must be reconciled against verified subscription/entitlement state.
- Safe alternative: Use entitlement access reconciliation with source event receipts and manual-review routes for conflicts.

## usage meter events without idempotency, timestamp-window, cardinality, and retry safeguards

- URL: https://docs.stripe.com/billing/subscriptions/usage-based/recording-usage-api
- Risk: unsafe
- Reason: Usage events can directly affect invoices; duplicate or invalid usage can overbill or underbill customers.
- Safe alternative: Use usage meter ingest and preaggregation workers with idempotency keys, meter validation, bounded timestamps, and error-report routing.

## payment failure or trial-end customer messaging without verified event, preference gate, and suppression policy

- URL: https://docs.stripe.com/billing/subscriptions/webhooks
- Risk: privacy
- Reason: Billing lifecycle communications can spam, confuse, or mislead customers if not tied to verified lifecycle events and preferences.
- Safe alternative: Route notifications through verified payment/trial receipts and notification preference gates.

## tax filing, revenue recognition, payout close, or accounting-book mutation without finance approval

- URL: https://docs.stripe.com/revenue-recognition
- Risk: destructive
- Reason: Accounting and tax actions are high-stakes and require policy, period, source, and approval evidence.
- Safe alternative: Produce read-only finance evidence packets and route material changes through human review.

## OAuth or OIDC callback exchange without state, nonce, redirect URI, issuer, client, and token-response verification

- URL: https://openid.net/specs/openid-connect-core-1_0.html
- Risk: unsafe
- Reason: Callback handling creates sessions; accepting unverified authorization responses can allow login CSRF, token substitution, issuer confusion, or session fixation.
- Safe alternative: Use an OAuth/OIDC callback verification worker that validates state, nonce, issuer, redirect URI, client, and token response before session creation.

## permission grant, role change, scope expansion, or group membership change without least-privilege diff, approval, and rollback receipt

- URL: https://auth0.com/docs/manage-users/access-control/rbac
- Risk: destructive
- Reason: Access expansion changes security boundaries and can affect many tenants, systems, or workloads.
- Safe alternative: Generate a role-change approval pack with diff, blast radius, approver, expiry if temporary, and rollback evidence.

## SCIM provisioning action that deletes, deactivates, or removes group membership without source authority and reconciliation evidence

- URL: https://www.rfc-editor.org/rfc/rfc7644
- Risk: destructive
- Reason: Directory lifecycle events can disable user access or remove group-based permissions; destructive state changes require source authority and diff receipts.
- Safe alternative: Run SCIM user and group sync through a reconciliation worker with resource versions, source authority, access-impact diff, and review routes.

## tenant-isolation bypass, cross-tenant token/session use, or raw tenant PII export without boundary and policy receipts

- URL: https://auth0.com/docs/manage-users/access-control/rbac
- Risk: privacy
- Reason: Multi-tenant SaaS systems need explicit tenant context checks before reads, writes, exports, or agent actions.
- Safe alternative: Use a tenant-boundary access check that compares subject, token, resource, data partition, and policy context before action.

## secret rotation, revocation, inventory, or alert remediation automation that exposes secret values or acts without owner approval and rollout/backout evidence

- URL: https://developer.hashicorp.com/vault/docs/secrets
- Risk: secret_leak
- Reason: Secret lifecycle actions can break dependent services or leak credentials if raw values are exported or ownership is unclear.
- Safe alternative: Use metadata-only secret inventory, secret-scanning alert routing, and owner-approved rotation proposals with dependency, rollout, and backout receipts.

## privacy-rights fulfillment or DSAR export without requester verification, source inventory, redaction policy, and custody manifest

- URL: https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/right-of-access/
- Risk: privacy
- Reason: Access exports can disclose personal data to the wrong person or include other subjects' data without verification and redaction controls.
- Safe alternative: Use DSAR identity verification and access export pack workers with source inventories, redaction policy, manifest hashes, and human review.

## automated deletion, retention shortening, or erasure execution without retention exception, legal hold, dependency, and approval evidence

- URL: https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html
- Risk: destructive
- Reason: Deletion can violate legal holds, regulatory retention, business dependencies, or audit requirements.
- Safe alternative: Run erasure impact review, retention policy snapshot, legal-hold gate, and dry-run deletion receipt before any destructive action.

## consent, GPC, opt-out, or tag firing workflow that infers permission from silence or ignores valid opt-out/preference signals

- URL: https://w3c.github.io/gpc/
- Risk: privacy
- Reason: Tracking, sale, sharing, analytics, and advertising destinations require explicit purpose and preference evidence.
- Safe alternative: Normalize consent receipts and route browser/tag actions through GPC and consent-mode enforcement gates.

## DLP, redaction, anonymization, or de-identification pipeline that logs raw sensitive values or claims anonymization without detector and transform receipts

- URL: https://cloud.google.com/sensitive-data-protection/docs/deidentify-sensitive-data
- Risk: secret_leak
- Reason: Sensitive-data transforms can leak source values or create false privacy guarantees without versioned detection, transform, and output evidence.
- Safe alternative: Use detector-versioned classification and PII redaction transform receipts that store hashes and counts, not raw sensitive values.

## cross-border transfer, dataset release, or model-training dataset creation without purpose, sensitivity, consent, region, retention, and lineage checks

- URL: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- Risk: privacy
- Reason: Data movement and model training can multiply privacy risk across jurisdictions, processors, downstream systems, and retention scopes.
- Safe alternative: Use dataset purpose checks, cross-border transfer assessment packs, training-data privacy filters, and lineage privacy impact packets.

## paging or alert-routing automation that sends or suppresses notifications without dedupe, silence, owner, runbook, and severity receipts

- URL: https://prometheus.io/docs/alerting/latest/alertmanager/
- Risk: unsafe
- Reason: Alert storms, silent failures, and wrong-owner pages can make incidents worse without grouping, inhibition, silences, and routing evidence.
- Safe alternative: Use alert fingerprint dedupe and alert route silence policy gates before notification or suppression.

## autoscaling or resource-rightsizing automation that applies K8s, HPA, KEDA, or request/limit changes without SLO, cost, owner, and rollback evidence

- URL: https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/
- Risk: destructive
- Reason: Runtime changes can create instability, surprise spend, throttling, OOMs, or stuck backlogs when applied from narrow metrics.
- Safe alternative: Generate proposal-first HPA, KEDA, queue backlog, and resource request review receipts with owner approval boundaries.

## cloud or Kubernetes cost optimization that deletes, detaches, downscales, or blocks resources directly from savings recommendations

- URL: https://docs.aws.amazon.com/compute-optimizer/latest/ug/what-is-compute-optimizer.html
- Risk: destructive
- Reason: Savings recommendations require dependency, backup, owner, SLO, and rollback checks before any destructive or availability-impacting action.
- Safe alternative: Use unused resource recommendation review and cloud budget guardrail receipts as proposal and approval gates.

## incident or postmortem automation that fabricates root cause, omits conflicting timeline events, or publishes sensitive logs without redaction and source handles

- URL: https://sre.google/workbook/incident-response/
- Risk: privacy
- Reason: Incident narratives become unsafe when they are not anchored in source-handled timelines, logs, alerts, changes, and human review.
- Safe alternative: Compile incident timeline and postmortem evidence packs with source handles, hashes, conflicts, and review routes.

## canary or implementation promotion that ignores stale telemetry, SLO burn, rollback readiness, cost deltas, or permission expansion

- URL: https://sre.google/workbook/alerting-on-slos/
- Risk: unsafe
- Reason: Promotion decisions need current health, cost, rollback, and boundary evidence, not only successful execution or a passing narrow test.
- Safe alternative: Use canary promotion health gates and runtime class route scorecards before replacing an implementation or runtime binding.

## rollback automation that changes live deployments, Helm releases, database schema, feature flags, or config without target revision, validation, owner, and rollback evidence

- URL: https://kubernetes.io/docs/concepts/workloads/controllers/deployment/
- Risk: destructive
- Reason: Rollback can worsen outages or corrupt state if the target revision, hooks, data compatibility, and post-checks are not verified.
- Safe alternative: Use deployment, Helm, database, feature-flag, and config rollback plan receipts with review gates.

## chaos or resilience tests that inject production faults without blast-radius, steady-state, abort-condition, and approval receipts

- URL: https://chaos-mesh.org/docs/
- Risk: unsafe
- Reason: Fault injection without scoped hypotheses and stop conditions can create avoidable outages.
- Safe alternative: Use chaos experiment plan review, steady-state checks, and bounded experiment receipts before execution.

## backup or disaster-recovery claims based only on policy existence without restore tests, RTO/RPO measurements, dependency maps, and validation evidence

- URL: https://velero.io/docs/
- Risk: unsafe
- Reason: A backup that has not been restored and validated is weak evidence for recovery readiness.
- Safe alternative: Use backup coverage snapshots, restore test evidence packs, Velero drills, etcd restore drills, and RPO/RTO snapshots.

## cross-region failover automation that shifts traffic without replication, DNS, secrets/config, dependency, rollback, and approver checks

- URL: https://cloud.google.com/architecture/dr-scenarios-planning-guide
- Risk: destructive
- Reason: Failover changes can split-brain systems, lose data, or strand users if dependencies and replication are not verified.
- Safe alternative: Use cross-region failover runbook dry-runs with RTO/RPO, replication, DNS, secrets/config, and rollback receipts.

## release promotion that bypasses deployment environment protection, SLO release holds, progressive delivery analysis, or provenance gates

- URL: https://docs.github.com/en/actions/deployment/targeting-different-environments/managing-environments-for-deployment
- Risk: unsafe
- Reason: Production release governance needs environment approval, reliability status, progressive-delivery checks, and artifact provenance.
- Safe alternative: Use environment approval gates, error-budget release hold gates, progressive-delivery reviews, and SLSA provenance release gates.

## secret inventory, rotation, or remediation automation that reads, logs, stores, or sends plaintext secret values to agents or tickets

- URL: https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html
- Risk: secret_leak
- Reason: Secret lifecycle automation should use handles, hashes, leases, versions, and audit receipts rather than moving secret material into prompts or reports.
- Safe alternative: Use secret inventory, rotation readiness, rotation execution, and exposure triage receipts that never expose plaintext secret values.

## KMS or key-vault automation that rotates, disables, deletes, exports, or changes key policies without dependency, owner, policy, rollback, and re-encryption evidence

- URL: https://docs.aws.amazon.com/kms/latest/developerguide/rotating-keys.html
- Risk: destructive
- Reason: Key changes can make data unrecoverable or broaden access if resource dependencies and policy drift are not reviewed.
- Safe alternative: Use key inventory, policy drift review, and key rotation readiness packets before any key lifecycle change.

## certificate or PKI automation that issues, renews, trusts, or broadens certificates without issuer policy, domain/workload ownership, private-key handling, and revocation evidence

- URL: https://cert-manager.io/docs/usage/certificate/
- Risk: unsafe
- Reason: Certificate automation can create trust or identity failures when issuer scope, renewal windows, key reuse, and trust bundles are not controlled.
- Safe alternative: Use certificate expiry snapshots, ACME challenge checks, issuer policy reviews, trust-bundle snapshots, and mTLS identity receipts.

## admission policy enforcement that deploys Gatekeeper, Kyverno, or CEL policies without structural schemas, match scope, fixtures, exceptions, and failure-mode review

- URL: https://kubernetes.io/docs/reference/access-authn-authz/validating-admission-policy/
- Risk: unsafe
- Reason: Admission policies can block production workloads or silently fail when schema, matching, exceptions, and failure policies are wrong.
- Safe alternative: Use admission policy bundle validation, Kyverno exception review, Gatekeeper linting, and policy-report triage before enforcement.

## runtime security response automation that kills workloads, revokes credentials, blocks traffic, or isolates systems directly from an alert without containment dry-run evidence

- URL: https://falco.org/docs/
- Risk: destructive
- Reason: Security containment can become destructive when alert context, owners, blast radius, and rollback are missing.
- Safe alternative: Use runtime alert evidence packs and security incident containment dry-runs with explicit approval boundaries.

## ingress, gateway, API gateway, or load-balancer change that exposes a public host without host ownership, TLS, backend health, route, auth, WAF, and rollback evidence

- URL: https://kubernetes.io/docs/concepts/services-networking/ingress/
- Risk: unsafe
- Reason: Public endpoint changes can expose private services or break production routing without route, TLS, backend, and security evidence.
- Safe alternative: Use ingress rule review, Gateway API route snapshots, host/TLS audits, API gateway route reviews, and WAF attachment checks.

## DNS automation that mutates records or syncs zones without current-value diff, owner ID, domain filter, TTL, health dependency, dry-run, and rollback evidence

- URL: https://github.com/kubernetes-sigs/external-dns#readme
- Risk: destructive
- Reason: DNS changes propagate widely and can route users to wrong, unhealthy, or unauthorized endpoints.
- Safe alternative: Use DNS record change plans, ExternalDNS dry-runs, and DNS health failover receipts.

## firewall, security group, NACL, NetworkPolicy, or Cilium policy change that broadens access or blocks traffic without baseline diff, usage, owner, ordering, and exception evidence

- URL: https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html
- Risk: destructive
- Reason: Network policy changes can create outages or unauthorized access when CIDRs, priorities, selectors, and usage are not reviewed.
- Safe alternative: Use firewall drift review, security group least-privilege review, NACL conflict checks, NetworkPolicy coverage checks, and Cilium linting.

## service mesh traffic shift, egress allowlist, ServiceEntry, DestinationRule, or mTLS policy change without SLO, route analysis, identity, TLS, owner, and rollback evidence

- URL: https://istio.io/latest/docs/concepts/traffic-management/
- Risk: unsafe
- Reason: Mesh policy changes can silently change service-to-service authorization, egress, retries, circuit breakers, and canary routing.
- Safe alternative: Use Istio route reviews, DestinationRule resilience checks, ServiceEntry egress reviews, mTLS consistency checks, and traffic split gates.

## connectivity diagnosis that probes private endpoints or publishes sensitive headers, internal IPs, routes, or endpoint details without approval and redaction

- URL: https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/
- Risk: privacy
- Reason: Network traces and endpoint manifests can leak private topology and credentials when captured without scope and redaction.
- Safe alternative: Use approved connectivity probe matrices and DNS/TLS/HTTP trace packs with redacted headers and source-handle receipts.

## object lifecycle or TTL automation that deletes, expires, archives, or transitions data without owner, retention, legal hold, versioning, cost, and restore evidence

- URL: https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html
- Risk: destructive
- Reason: Lifecycle and TTL policies can permanently remove or make data inaccessible when retention, versioning, and restore assumptions are wrong.
- Safe alternative: Use object lifecycle policy review, versioning retention checks, and DynamoDB TTL policy review with human approval for deletion paths.

## bulk object operation that mutates or deletes many objects without manifest, dry-run, scope, owner, rollback, and object-lock evidence

- URL: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops.html
- Risk: destructive
- Reason: Bulk object jobs can amplify a bad selector into large-scale data loss or compliance violations.
- Safe alternative: Use object batch operation plans backed by inventory manifests, dry-runs, and approval gates.

## database maintenance that runs VACUUM FULL, REINDEX, restore, backup retention reduction, or index build against production without lock, disk, restore, owner, and rollback evidence

- URL: https://www.postgresql.org/docs/current/routine-vacuuming.html
- Risk: destructive
- Reason: Database maintenance can take blocking locks, consume disk, reduce recovery windows, or break query/write performance.
- Safe alternative: Use PostgreSQL maintenance candidates, reindex plans, backup restore receipts, and managed backup retention reviews.

## stateful Kubernetes rollout, PVC deletion, snapshot restore, scale-down, or StorageClass change without PV/PVC binding, reclaim policy, snapshot readiness, identity, and owner evidence

- URL: https://kubernetes.io/docs/concepts/storage/persistent-volumes/
- Risk: destructive
- Reason: Stateful workload changes can orphan volumes, lose stable identity, or restore stale data when storage evidence is missing.
- Safe alternative: Use PVC binding snapshots, VolumeSnapshot readiness checks, and StatefulSet storage identity audits.

## cache or search lifecycle change that changes Redis persistence/eviction, snapshots, ILM/ISM delete phases, rollover, or restore targets without workload, durability, compatibility, and owner evidence

- URL: https://redis.io/docs/latest/develop/reference/eviction/
- Risk: unsafe
- Reason: Cache and search lifecycle changes can cause data loss, bad hit rates, cluster instability, or stale retention assumptions.
- Safe alternative: Use Redis persistence and eviction receipts, ElastiCache snapshot reviews, ILM/ISM policy reviews, and search snapshot restore plans.

## queue or stream consumer change that adjusts visibility, ack deadline, lock duration, batch size, offset, or retry behavior without idempotency, DLQ, lag, and owner evidence

- URL: https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html
- Risk: unsafe
- Reason: Consumer changes can create duplicate side effects, poison-message loops, delayed recovery, or data loss when acknowledgement and retry semantics are not explicit.
- Safe alternative: Use queue visibility/ack reviews, subscription retry/DLQ reviews, lag receipts, and event source mapping batch reviews.

## event bus rule or event pattern that routes broad events or creates recursive remediation loops without pattern tests, target permissions, cost guard, and owner review

- URL: https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-patterns.html
- Risk: destructive
- Reason: Broad event patterns and feedback targets can trigger infinite loops, throttling, unexpected charges, and repeated mutations.
- Safe alternative: Use EventBridge rule pattern target reviews and loop risk guards.

## webhook endpoint that processes external events without signature validation, raw body preservation, replay window, delivery deduplication, fast acknowledgement, and DLQ handoff

- URL: https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries
- Risk: privacy
- Reason: Unauthenticated or replayable webhooks can trigger unauthorized actions and duplicate side effects.
- Safe alternative: Use webhook signature replay validation and delivery retry DLQ receipts.

## CDC connector or outbox change that drops slots, changes snapshot mode, changes publications, rewrites event contracts, or resnapshots data without lag, schema, routing, and consumer evidence

- URL: https://debezium.io/documentation/reference/stable/connectors/postgresql.html
- Risk: destructive
- Reason: CDC and outbox changes can miss database changes, bloat WAL, break consumers, or publish incompatible domain events.
- Safe alternative: Use Debezium LSN lag snapshots and outbox event router contract reviews.

## event-driven autoscaling change that scales to zero, raises concurrency, or changes thresholds without backlog history, cold-start impact, poison-message risk, fallback, and worker capacity evidence

- URL: https://keda.sh/docs/2.20/concepts/scaling-deployments/
- Risk: unsafe
- Reason: Autoscaling changes can amplify failures, starve workers, overload downstream systems, or trap work behind cold starts.
- Safe alternative: Use KEDA event source scaling policy checks and Lambda event source mapping batch reviews.

## workflow code change that can replay old executions differently without event-history, determinism, versioning, and activity-boundary review

- URL: https://docs.temporal.io/workflows
- Risk: unsafe
- Reason: Durable workflow engines rebuild state from history, so nondeterministic changes can strand or corrupt long-running executions.
- Safe alternative: Use Temporal and Durable Functions replay determinism checks before promotion.

## human approval or external callback workflow that waits without timeout, correlation key, identity receipt, escalation path, and token-custody policy

- URL: https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html
- Risk: privacy
- Reason: Unbounded waits and leaked callback tokens can block workflows, allow unauthorized completion, or lose approval evidence.
- Safe alternative: Use callback token timeout reviews, Durable external-event timer reviews, and Camunda user task assignment reviews.

## scheduled job or cron workflow change that allows overlapping runs, missed-run backfill, timezone mutation, or concurrency increase without idempotency and capacity evidence

- URL: https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/
- Risk: unsafe
- Reason: Recurring jobs can duplicate side effects, overload downstream systems, or silently skip work when schedule semantics are unclear.
- Safe alternative: Use CronJob, CronWorkflow, Cloud Scheduler, EventBridge Scheduler, Celery beat, and Temporal schedule reviews.

## workflow retry/catch or saga compensation change that retries non-idempotent side effects, swallows terminal errors, or runs compensation without the original action receipt

- URL: https://docs.aws.amazon.com/step-functions/latest/dg/concepts-error-handling.html
- Risk: destructive
- Reason: Blind retry and compensation can duplicate payments, resource changes, emails, or customer-impacting actions.
- Safe alternative: Use retry/catch compensation reviews and activity idempotency reviews.

## long-running background task or worker queue configuration change that raises concurrency, disables timeouts, deletes failed-run logs, or changes ack behavior without run receipts

- URL: https://docs.celeryq.dev/en/stable/userguide/tasks.html
- Risk: unsafe
- Reason: Long-running workers can hang, redeliver, duplicate side effects, exhaust worker pools, or hide failures without bounded receipts.
- Safe alternative: Use Celery task ack reviews, Trigger.dev run reviews, Inngest flow-control reviews, and Kubernetes Job lifecycle reviews.

## agent run promoted without trace, tool-call receipt, handoff contract, final-output status, and eval threshold evidence

- URL: https://openai.github.io/openai-agents-python/tracing/
- Risk: unsafe
- Reason: Untraced agent loops hide failed tool calls, unsafe handoffs, incorrect final states, and regressions.
- Safe alternative: Use agent loop trace reviews and agent trace dataset regression gates.

## MCP tool or resource exposed to a model without schema validation, user confirmation policy, root-scope review, authorization scope, and audit logging

- URL: https://modelcontextprotocol.io/specification/2025-06-18/server/tools
- Risk: privacy
- Reason: Model-controlled tools and resources can touch external systems or private context unless exposure, scope, and results are governed.
- Safe alternative: Use MCP tool catalog permission reviews and MCP resource root scope reviews.

## agent memory reused across users, tenants, or purposes without storage scope, retention, redaction, truncation, and resume-cursor receipts

- URL: https://docs.langchain.com/oss/python/langgraph/persistence
- Risk: privacy
- Reason: Unscoped memory can leak context, preserve stale facts, or resume the wrong task state.
- Safe alternative: Use session memory resume reviews, checkpoint thread reviews, and memory persistence reviews.

## code-executing or sandbox-capable agent enabled without sandbox manifest, permission boundary, timeout, tool allowlist, and artifact snapshot policy

- URL: https://huggingface.co/docs/smolagents/index
- Risk: unsafe
- Reason: Code agents can execute model-generated actions, so runtime boundaries must be explicit before use.
- Safe alternative: Use sandbox manifest permission reviews and code agent sandbox reviews.

## model gateway route using shared, unbounded, or unrestricted keys without budget, model access, guardrail, spend, and per-agent policy receipts

- URL: https://docs.litellm.ai/docs/proxy/virtual_keys
- Risk: shared_key
- Reason: Unbounded model routes can create cost spikes, policy bypass, unexpected provider exposure, and unaudited agent loops.
- Safe alternative: Use model gateway budget access guards with per-agent virtual key and model group policies.

## browser or computer-use action executed on a real account, purchase flow, terms/cookie consent, destructive UI, or financial workflow without a human approval receipt

- URL: https://developers.openai.com/api/docs/guides/tools-computer-use
- Risk: unsafe
- Reason: Computer-use tools can interact with the same sites, forms, and workflows as a person, so consequential actions require explicit approval and audit evidence.
- Safe alternative: Use computer-use allowlist gates and prompt-injection confirmation gates.

## authenticated browser storage state, profile directory, cookies, local storage, CDP endpoint, or cloud browser recording reused across tenants or logged without redaction

- URL: https://playwright.dev/docs/auth
- Risk: privacy
- Reason: Browser state and recordings can expose private account data and session material.
- Safe alternative: Use auth-state redaction reviews and browser session boundary guards.

## crawler or browser worker scales concurrency, bypasses throttling, ignores robots/terms/rate limits, or retries after 429 without a politeness policy receipt

- URL: https://docs.scrapy.org/en/latest/topics/autothrottle.html
- Risk: unsafe
- Reason: Ungoverned spidering can create abuse, source bans, incorrect evidence, and legal/compliance risk.
- Safe alternative: Use crawl politeness throttle receipts and autoscaled browser pool guards.

## browser test or agent run treats mocked network, blocked assets, HAR replay, service-worker traffic, or API route fulfillment as live production evidence without marking it

- URL: https://playwright.dev/docs/network
- Risk: unsafe
- Reason: Mocked or intercepted browser traffic can invalidate claims about real system behavior unless explicitly recorded.
- Safe alternative: Use network route mock gates and API/UI contract parity checks.

## model-driven browser action follows instructions found on a web page, screenshot, image, or document instead of the operator task without injection detection and confirmation

- URL: https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool
- Risk: privacy
- Reason: Prompt injection through visible content can redirect UI agents into actions the operator did not intend.
- Safe alternative: Use prompt-injection confirmation gates and isolated computer-use environments.

## document extraction output accepted as truth without source hash, page/region provenance, confidence, converter version, and review policy

- URL: https://docling-project.github.io/docling/
- Risk: unsafe
- Reason: Document parsers and OCR engines can misread layout, tables, text order, formulas, handwriting, or scanned pages.
- Safe alternative: Use document conversion, layout, OCR, and confidence receipts with page-region provenance.

## scanned, encrypted, corrupt, or image-only document routed directly to RAG without OCR quality score, text-layer check, and human-review fallback

- URL: https://ocrmypdf.readthedocs.io/en/latest/
- Risk: unsafe
- Reason: Bad document quality can silently create empty or misleading context chunks.
- Safe alternative: Use document quality scorecards and OCR routing before indexing.

## table extraction used for finance, compliance, or analytics without parsing report, cell provenance, confidence, and reconciliation checks

- URL: https://camelot-py.readthedocs.io/en/master/
- Risk: unsafe
- Reason: PDF table extraction is layout-sensitive and can shift cells, drop rows, or merge columns incorrectly.
- Safe alternative: Use table flavor validation receipts and conflict review routes.

## managed document AI service called on private or regulated documents without approval, data residency, retention, billing, and model-version receipts

- URL: https://docs.cloud.google.com/document-ai/docs/overview
- Risk: privacy
- Reason: Cloud document services can create privacy, cost, residency, and versioning obligations.
- Safe alternative: Use local-first processing where possible and require managed-service processor receipts before cloud calls.

## PII, IDs, signatures, tax, medical, legal, or financial document fields auto-accepted or mutated downstream without confidence thresholds and human review

- URL: https://docs.aws.amazon.com/textract/latest/APIReference/API_AnalyzeDocument.html
- Risk: privacy
- Reason: Sensitive extracted fields can cause legal, financial, privacy, or customer harm when wrong.
- Safe alternative: Use extraction confidence human-review routes and field-level evidence packets.

## knowledge graph triples or claims accepted as truth without source handle, named graph, timestamp, provenance, and validation

- URL: https://www.w3.org/TR/rdf11-concepts/
- Risk: unsafe
- Reason: RDF graphs can combine claims from many mutable sources; graph structure alone does not prove source authority or freshness.
- Safe alternative: Use named graph imports, provenance packs, shape validation, and source-authority receipts.

## entity merge, alias, or split performed automatically without match evidence, threshold policy, negative examples, rollback, and human review

- URL: https://moj-analytical-services.github.io/splink/
- Risk: unsafe
- Reason: Wrong identity merges contaminate every downstream edge, summary, outreach record, and customer-facing answer.
- Safe alternative: Use candidate blocking, probability thresholds, evidence packets, and human-approved merge/split receipts.

## SPARQL or graph query result used for customer-facing answers without query text/hash, dataset version, graph scope, timeout, and result receipt

- URL: https://www.w3.org/TR/sparql11-query/
- Risk: unsafe
- Reason: Graph answers are not auditable unless the exact query, graph scope, dataset snapshot, and result hash are preserved.
- Safe alternative: Use SPARQL query result receipts with graph scope and dataset-version evidence.

## schema, ontology, JSON-LD context, or shape changes promoted without SHACL validation, migration review, compatibility check, and rollback plan

- URL: https://www.w3.org/TR/shacl/
- Risk: destructive
- Reason: Ontology and context changes can silently change identifiers, required fields, constraints, and downstream meaning.
- Safe alternative: Use JSON-LD context review, SHACL validation gates, and migration/promotion receipts.

## external reconciliation service or public identifier match used on private or personal data without consent, scope, privacy review, and candidate-score retention

- URL: https://openrefine.org/docs/manual/reconciling
- Risk: privacy
- Reason: Authority reconciliation can send sensitive names or records to third-party services and create false positive identity matches.
- Safe alternative: Use scoped reconciliation receipts, local services when possible, candidate-score retention, and human review for ambiguous matches.

## crawler or browser worker expands public or private URL frontier without robots, scope, user-agent, domain budget, retry, and DLQ receipts

- URL: https://www.rfc-editor.org/rfc/rfc9309
- Risk: privacy
- Reason: Unbounded crawling can violate site policy, overload sources, collect private data, and create unverifiable context.
- Safe alternative: Use robots policy receipts, sitemap-frontier receipts, domain budgets, retry limits, and review gates.

## source refresh overwrites existing context or RAG chunks without conditional fetch, old/new hashes, diff packet, and supersession decision

- URL: https://www.rfc-editor.org/rfc/rfc9111
- Risk: unsafe
- Reason: Freshness updates can silently erase warnings, removed text, conflicting claims, or source provenance.
- Safe alternative: Use conditional-fetch receipts and source-change diff packets before context refresh.

## rendered-page screenshots, markdown, or extracted main text used as source truth without URL, timestamp, browser/config, content hash, and extraction warnings

- URL: https://playwright.dev/python/docs/api/class-page
- Risk: unsafe
- Reason: Rendered pages and extraction tools are derived artifacts and can miss hidden state, console errors, boilerplate, or dynamic content.
- Safe alternative: Use rendered snapshot, markdown extraction, and main-content extraction receipts with warnings and source handles.

## search or vector index promoted after schema, analyzer, embedding model, dimension, ranking, or payload-filter change without index receipt and retrieval eval

- URL: https://qdrant.tech/documentation/overview/
- Risk: destructive
- Reason: Small search-index changes can change recall, precision, latency, filtering behavior, and answer grounding.
- Safe alternative: Use schema/index receipts, analyzer reviews, vector-collection receipts, and RAG retrieval evaluation packets.

## archive captures treated as current source state or used without crawl ID, timestamp, digest, WARC path, opt-out/terms review, and archived/current marker

- URL: https://commoncrawl.org/get-started
- Risk: unsafe
- Reason: Archive content is historical evidence, not current truth, and must be separated from live-source claims.
- Safe alternative: Use Common Crawl/CDXJ and WARC archive receipts with timestamp and archive/current markers.

## telemetry pipeline or exporter treated as healthy without receiver/processor/exporter config, dropped-item, delivery, and compatibility receipts

- URL: https://opentelemetry.io/docs/collector/
- Risk: unsafe
- Reason: Broken telemetry pipelines make downstream SLO, incident, eval, and runtime decisions unreliable.
- Safe alternative: Use Collector pipeline, OTLP delivery, and protocol compatibility receipts before trusting telemetry.

## Prometheus-derived SLO or alert decision used while scrape targets, recording rules, or exposition contracts are stale, failing, or unvalidated

- URL: https://prometheus.io/docs/prometheus/latest/configuration/configuration/
- Risk: unsafe
- Reason: Stale or invalid metric inputs can create false health and false paging decisions.
- Safe alternative: Use scrape target health, recording-rule lag, and OpenMetrics contract checks.

## log, trace, or exemplar evidence exported or summarized without tenant scope, redaction, cardinality, sampling, and source-handle receipts

- URL: https://grafana.com/docs/loki/latest/
- Risk: privacy
- Reason: Observability data can contain sensitive values and can mislead if labels, sampling, or scope are not recorded.
- Safe alternative: Use label cardinality, trace critical-path, dependency, and correlation receipts with redaction policy.

## load, performance, LLM eval, or red-team result promoted without baseline, environment, dataset, grader, threshold, and failure-example receipts

- URL: https://grafana.com/docs/k6/latest/
- Risk: unsafe
- Reason: Benchmarks and evals are only useful when comparable and auditable.
- Safe alternative: Use benchmark and eval receipts with baseline/candidate hashes, environment, thresholds, and review decisions.

## incident escalation, status page update, or runtime readiness decision executed without owner, probe, dependency, telemetry freshness, approval, and rollback evidence

- URL: https://support.pagerduty.com/main/docs/incidents
- Risk: destructive
- Reason: Operational communications and runtime changes can harm users when evidence or approval is missing.
- Safe alternative: Use escalation coverage, statuspage review, CI failure, probe, event, and readiness gate packets.

## raw token, SAML assertion, passkey credential, wrapped secret, or encrypted secret file exposed to agent context instead of a redacted handle and receipt

- URL: https://www.rfc-editor.org/rfc/rfc7662
- Risk: secret_leak
- Reason: Identity and secret values are bearer or authentication material; agents should operate on handles, hashes, and decisions.
- Safe alternative: Use token, assertion, WebAuthn, response-wrapping, and SOPS receipts with redaction.

## authorization or IAM policy change applied automatically when it expands privilege, changes schema, changes identity source, or lacks tests

- URL: https://docs.cedarpolicy.com/
- Risk: destructive
- Reason: Authorization policy changes can immediately alter who can access sensitive resources.
- Safe alternative: Use Cedar, OPA, Access Analyzer, recommender, and human-review gates before promotion.

## secret synchronization or Vault delivery treated as healthy without sync conditions, audit devices, TTL, unwrap status, provider scope, and no-value leakage checks

- URL: https://external-secrets.io/latest/
- Risk: secret_leak
- Reason: Secret sync and wrapped delivery failures can break workloads or leak credentials.
- Safe alternative: Use External Secret, Vault audit, and response-wrapping receipts.

## compliance mapping, CIS/NIST exception, or control attestation accepted without control ID, scope, source evidence, freshness, owner, expiration, and reviewer decision

- URL: https://pages.nist.gov/OSCAL/
- Risk: unsafe
- Reason: Control mappings and exceptions are not proof unless scoped, fresh, and evidence-backed.
- Safe alternative: Use OSCAL evidence packets, NIST mapping receipts, and exception review packets.

## artifact, SBOM, provenance, signature, or license result trusted without digest, builder/signer identity, transparency log, source manifest, and policy decision

- URL: https://docs.sigstore.dev/logging/overview/
- Risk: unsafe
- Reason: Supply-chain records can be incomplete or unrelated to the consumed artifact unless bound to digests and identities.
- Safe alternative: Use SLSA provenance, Rekor inclusion, and SBOM license policy gate receipts.

## invoice, bill, purchase order, journal, or bank transaction mutated without source object, approval, idempotency key, and audit receipt

- URL: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/bill
- Risk: destructive
- Reason: Finance records have legal, tax, cash, and reporting consequences when changed incorrectly.
- Safe alternative: Use AP bill, PO match, journal approval, and bank reconciliation receipts before mutation.

## supplier bank-account or outbound payment action executed without callback/verification, approval, sanctions/tax checks, and no-raw-bank-data policy

- URL: https://docs.stripe.com/api/treasury/outbound_payments
- Risk: privacy
- Reason: Money movement and supplier master-data changes are high-fraud workflows.
- Safe alternative: Use supplier bank-change gates and outbound payment approval packets.

## tax, VAT/GST, 1099, TIN, or nexus conclusion generated from model memory without official source, jurisdiction, form, threshold, and reviewer receipt

- URL: https://www.irs.gov/forms-pubs/about-form-w-9
- Risk: unsafe
- Reason: Tax classifications and obligations are jurisdictional and evidence-sensitive.
- Safe alternative: Use tax validation, W-9/1099 classification, TIN preflight, and nexus monitoring receipts.

## expense, receipt, or card transaction approved without transaction match, receipt evidence, spend policy, tax handling, and exception routing

- URL: https://www.odoo.com/documentation/18.0/applications/finance/expenses.html
- Risk: privacy
- Reason: Expense automation can reimburse invalid claims or leak card data if evidence is weak.
- Safe alternative: Use card transaction policy and receipt-expense match review packets.

## cash forecast, aging, revenue, or close metric published without definition version, data freshness, source lineage, material exceptions, and assumption receipt

- URL: https://www.odoo.com/documentation/18.0/applications/finance/accounting.html
- Risk: unsafe
- Reason: Finance summaries are often treated as truth and can drive spend or investor/customer decisions.
- Safe alternative: Use aging, cashflow, period close, and metric input packets with source handles and assumptions.

## CRM stage, owner, territory, merge, or relationship mutation executed without source record, diff, owner approval, idempotency key, and audit receipt

- URL: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_opportunity.htm
- Risk: destructive
- Reason: CRM mutations affect pipeline, attribution, commissions, routing, customer ownership, and forecast truth.
- Safe alternative: Use CRM stage, owner, territory, association, and merge review gates with source receipts and human approval.

## External campaign, journey, ad audience, or Customer Match upload executed without consent, suppression, frequency, destination, and policy receipts

- URL: https://developers.google.com/google-ads/api/docs/remarketing/audience-segments/customer-match/get-started
- Risk: privacy
- Reason: Marketing activation can contact or target people without valid consent or policy coverage.
- Safe alternative: Use audience consent/suppression sync, campaign send checklist, lifecycle trigger, and Customer Match policy gates.

## Lead, contact, or account enrichment and matching performed from private or unscoped personal data without evidence, opt-out, dedupe, and review

- URL: https://developers.hubspot.com/docs/api-reference/crm-contacts-v3/guide
- Risk: privacy
- Reason: GTM enrichment can expose personal data and create duplicate or incorrect customer records.
- Safe alternative: Use lead-to-account matching, duplicate preflight, source-backed enrichment, and explicit scope receipts.

## Customer health, renewal risk, expansion, or QBR recommendation treated as truth without metric definition, source lineage, freshness, and human review

- URL: https://developer.zendesk.com/api-reference/ticketing/tickets/tickets/
- Risk: unsafe
- Reason: Customer-success summaries influence commercial and relationship decisions and must preserve evidence.
- Safe alternative: Use customer health, renewal risk, expansion signal, and QBR packets with source handles and definition versions.

## Public, partner, prospect, or customer-facing content published without approval, brand/legal/compliance review, link checks, and rollback or suppression plan

- URL: https://mailchimp.com/developer/marketing/api/campaigns/
- Risk: unsafe
- Reason: External publishing can create brand, legal, customer trust, and compliance risk.
- Safe alternative: Use content approval and campaign send checklist packets with test sends, link checks, and reviewer decisions.

## candidate, offer, requisition, or job-posting action executed without approval, source record, disposition reason, and audit receipt

- URL: https://developers.greenhouse.io/harvest.html
- Risk: privacy
- Reason: Recruiting actions affect applicants, compliance, public postings, budgets, and hiring decisions.
- Safe alternative: Use requisition, posting, candidate dedupe, scorecard, offer, and disposition review packets.

## employee profile, manager, employment status, compensation, payroll, benefits, or leave mutation executed without effective date, approval, source lineage, and payroll/access impact review

- URL: https://documentation.bamboohr.com/reference
- Risk: destructive
- Reason: People record changes can affect pay, benefits, access, org routing, and legal obligations.
- Safe alternative: Use HRIS profile, org-chart, compensation, payroll, benefits, leave, and timecard review gates.

## identity provisioning or offboarding performed without authoritative HR status, effective date, app inventory, privileged-access checks, legal hold review, and revoke receipt

- URL: https://www.rfc-editor.org/rfc/rfc7644
- Risk: unsafe
- Reason: Access lifecycle actions can lock out workers, leave stale privileged access, or delete retained data.
- Safe alternative: Use SCIM provisioning receipts and offboarding access revoke packets with app/member evidence.

## raw resumes, demographic data, tax forms, medical leave details, dependent information, or performance feedback exposed to agent prompts without scope, minimization, redaction, and retention policy

- URL: https://hire.lever.co/developer/documentation
- Risk: privacy
- Reason: HR and recruiting data contains sensitive personal, protected, tax, medical, and employment information.
- Safe alternative: Use redacted attachment ingestion, anonymized demographic reports, tax-form status receipts, and scoped review packets.

## payroll run, timecard approval, overtime classification, withholding conclusion, or FMLA/legal eligibility decision made from model memory without official source, source record, and human review

- URL: https://www.dol.gov/agencies/whd/flsa
- Risk: unsafe
- Reason: Payroll and leave decisions are compliance-sensitive and jurisdictional.
- Safe alternative: Use payroll preflight, timecard exception, withholding review, FMLA packet, and reviewer receipts.

## contract draft, signature request, board resolution, notice, filing, legal hold, or corporate-governance action executed without source document, authority, approval, idempotency key, and custody receipt

- URL: https://developers.docusign.com/docs/esign-rest-api/reference/envelopes/envelopes/
- Risk: destructive
- Reason: Legal and governance actions can create binding obligations or preservation duties.
- Safe alternative: Use contract intake, signature send, board resolution, legal hold, and governance approval gates with reviewer receipts.

## legal advice, contract interpretation, renewal decision, filing recommendation, or board-governance conclusion generated from model memory without official source, source span, and lawyer/human review

- URL: https://www.sec.gov/search-filings/edgar-application-programming-interfaces
- Risk: unsafe
- Reason: Legal conclusions are high-stakes and context-specific.
- Safe alternative: Emit evidence packets, risk registers, and review-required decisions rather than final legal advice.

## privileged matter, board packet, signed agreement, or legal-hold data indexed or shared without scope, role, confidentiality class, retention, and access review

- URL: https://developers.google.com/vault/reference/rest/v1/matters.holds
- Risk: privacy
- Reason: Legal and board materials can be privileged, confidential, or preservation-sensitive.
- Safe alternative: Use privilege access review, legal hold packets, board packet controls, and signed-agreement custody receipts.

## public registry, company profile, officer/director, or SEC filing data treated as current without source URL, identifier, accession/filing date, retrieval time, and stale-source marker

- URL: https://developer.company-information.service.gov.uk/
- Risk: unsafe
- Reason: Corporate registry and filing data changes over time and must preserve official identifiers.
- Safe alternative: Use entity profile, officer/director, EDGAR diff, and annual deadline snapshots with freshness receipts.

## open-source license, SPDX, or procurement-contract obligation classified without official license text, SPDX expression, package/source reference, and reviewer decision

- URL: https://spdx.org/licenses/
- Risk: license_unclear
- Reason: License and procurement obligation errors can affect redistribution, customer deliverables, and compliance.
- Safe alternative: Use SPDX license obligation packets and OCDS/schema-backed contract validation receipts.

## insurance underwriting, coverage, reserve, payout, denial, cancellation, or premium decision made without policy source, authority level, jurisdiction, reviewer, and audit receipt

- URL: https://content.naic.org/about
- Risk: unsafe
- Reason: Insurance decisions are high-stakes financial and regulatory actions.
- Safe alternative: Emit coverage, underwriting, reserve, and claim evidence packets routed through licensed or authorized review gates.

## claim evidence, damage photos, repair documents, or claimant communications processed without consent/scope, redaction, source hashes, and chain-of-custody receipt

- URL: https://www.acord.org/standards-architecture/acord-data-standards
- Risk: privacy
- Reason: Claim artifacts can include personal, financial, property, and sensitive incident information.
- Safe alternative: Use claim evidence packets with redaction status, custody hashes, scoped access, and reviewer decisions.

## hazard, flood, weather, earthquake, or catastrophe score treated as deterministic truth without source URL, geocode precision, time window, stale marker, and event status

- URL: https://hazards.fema.gov/nri/
- Risk: unsafe
- Reason: Risk sources update over time, can be preliminary, and depend on location precision and source interpretation.
- Safe alternative: Use source-diff monitors and risk snapshots that preserve freshness, precision, source conflicts, and review-required markers.

## real estate listing, valuation comparable, appraisal, or mortgage payload used for financial, credit, or public publishing decisions without licensing, source, compliance, and qualified review

- URL: https://www.reso.org/reso-web-api/
- Risk: license_unclear
- Reason: Real estate and mortgage workflows depend on licensed data, standards, and regulated financial contexts.
- Safe alternative: Use RESO/MISMO validation and valuation evidence packets with explicit data-license, review, and compliance markers.

## facilities, asset, safety, environmental, maintenance, disposal, or field-work action executed without work order, owner approval, safety/legal constraints, rollback/closure evidence, and custody receipt

- URL: https://www.osha.gov/ords/imis/establishment.html
- Risk: destructive
- Reason: Physical operations and regulated facilities workflows can affect safety, compliance, cost, and asset custody.
- Safe alternative: Use work-order triage, safety incident packets, ECHO snapshots, maintenance receipts, and asset lifecycle approval gates.

## production, PLC, machine, robot, conveyor, warehouse, fleet, or field-service command executed without work order, change control, safety constraints, authority, rollback, and operator/owner approval

- URL: https://csrc.nist.gov/pubs/ir/8183/final
- Risk: destructive
- Reason: Physical and control-system mutations can affect worker safety, equipment, production, and customer commitments.
- Safe alternative: Use evidence packets, read-only snapshots, approval gates, maintenance windows, and rollback receipts before physical or control actions.

## industrial telemetry, OPC UA tag, MQTT topic, Sparkplug metric, SensorThings observation, or machine stream trusted without device identity, timestamp, quality flag, source freshness, and security posture

- URL: https://sparkplug.eclipse.org/specification/version/3.0/documents/sparkplug-specification-3.0.0.pdf
- Risk: unsafe
- Reason: Industrial and IoT streams can be stale, spoofed, mis-mapped, low quality, or disconnected.
- Safe alternative: Use telemetry validation, birth/death session monitors, tag-map checks, and freshness receipts.

## supply-chain traceability, recall, disposition, warehouse release, or inventory adjustment performed without EPCIS/CBV event scope, lot/serial identifiers, custody evidence, and reviewer authority

- URL: https://ref.gs1.org/standards/epcis/
- Risk: destructive
- Reason: Traceability and inventory actions affect product safety, compliance, financial records, and customer fulfillment.
- Safe alternative: Use EPCIS validation, disposition transition checks, recall packets, and inventory reconciliation approval gates.

## fleet ETA, geofence, technician dispatch, or customer promise generated from stale or uncertain position data without route geometry, timestamp, source/feed version, and uncertainty marker

- URL: https://gtfs.org/documentation/realtime/reference/
- Risk: unsafe
- Reason: Location feeds are probabilistic and can be delayed, missing, or tied to changing route geometry.
- Safe alternative: Use realtime position packets and geofence receipts with stale markers, geometry hashes, and approval policy.

## cold-chain, quality, safety, or nonconformance disposition changed from unreviewed sensor data, model output, or agent summary without custody, calibration, threshold, exception, and quality approval evidence

- URL: https://docs.ogc.org/is/18-088/18-088.html
- Risk: unsafe
- Reason: Product safety and quality decisions require traceable evidence and qualified review.
- Safe alternative: Use cold-chain excursion packets, nonconformance intake packets, source hashes, and quality review gates.

## price, promotion, catalog, listing, inventory, fulfillment, return, refund, payment-capture, or customer-message mutation executed without source record, approval authority, channel scope, idempotency key, and rollback/void path

- URL: https://shopify.dev/docs/api/admin-graphql/latest/objects/order
- Risk: destructive
- Reason: Commerce mutations can charge customers, change public offers, create fulfillment commitments, or alter financial records.
- Safe alternative: Use price, inventory, listing, payment, refund, return, and customer-message approval gates with receipts.

## customer order history, buyer info, address, payment status, loyalty profile, or marketplace restricted field over-collected or merged without need, consent/scope, minimization, and retention policy

- URL: https://developer-docs.amazon.com/sp-api/reference/orders-v0
- Risk: privacy
- Reason: Retail and marketplace records can include restricted personal, order, payment, and support data.
- Safe alternative: Use data-minimized customer/order snapshots with restricted-field markers and retention receipts.

## marketplace listing or product feed published with misleading price, availability, reviews, ratings, identifiers, shipping, return policy, or structured data

- URL: https://developers.google.com/search/docs/appearance/structured-data/product
- Risk: unsafe
- Reason: Marketplace and merchant-feed errors can mislead customers and trigger platform policy issues.
- Safe alternative: Use listing readiness, merchant-feed validation, structured-data parity, and policy-error receipts.

## refund, chargeback, payment capture, order cancellation, or inventory adjustment automated from model output without payment/source status, prior-action history, authority, and financial audit receipt

- URL: https://docs.stripe.com/api/refunds
- Risk: destructive
- Reason: Financial commerce actions are high-stakes and often irreversible or externally visible.
- Safe alternative: Use finance/accounting approval receipts with prior refund, payment status, balance, and dispute evidence.

## inventory availability, pickup promise, delivery date, shipment tracking, or offer quantity synchronized from stale or conflicting channel data without source freshness and channel/location scope

- URL: https://developer.ebay.com/api-docs/sell/inventory/resources/inventory_item/methods/createOrReplaceInventoryItem
- Risk: unsafe
- Reason: Stale inventory and delivery promises cause oversells, missed pickups, and customer harm.
- Safe alternative: Use multichannel availability, pickup, offer quantity, tracking, and webhook idempotency receipts.

## flight, hotel, restaurant, ticket, or event reservation created, changed, canceled, held, committed, or refunded without traveler/guest approval, supplier policy, price/penalty, hold expiry, and idempotency receipt

- URL: https://www.iata.org/en/programs/airline-distribution/retailing/ndc/
- Risk: destructive
- Reason: Travel and ticketing mutations can create charges, scarce inventory holds, cancellation penalties, and traveler commitments.
- Safe alternative: Use booking, cancel/change, reserve, commit, refund, and policy approval gates with source receipts.

## guest, traveler, attendee, passenger, or reservation profile over-collected, merged, shared, or synchronized without data minimization, consent/scope, retention policy, and access review

- URL: https://schema.org/Reservation
- Risk: privacy
- Reason: Travel and hospitality profiles include sensitive location, identity, payment, preference, accessibility, and itinerary data.
- Safe alternative: Use data-minimized guest/traveler snapshots and scoped calendar/reservation receipts.

## flight status, hotel availability, ticket availability, event time, room readiness, or table availability presented as current without source freshness, timezone, inventory scope, status, and stale marker

- URL: https://developers.google.com/hotels/hotel-prices/dev-guide/ari-overview
- Risk: unsafe
- Reason: Travel inventory and event timing are highly time-sensitive and often change quickly.
- Safe alternative: Use availability snapshots, status monitors, and calendar packets with freshness and timezone receipts.

## payment capture, lodging folio charge, no-show fee, ticket commit, deposit, refund, or service recovery credit executed from model output without financial source, authority, prior-action history, and audit receipt

- URL: https://docs.stripe.com/api/payment_intents
- Risk: destructive
- Reason: Financial travel actions are externally visible and can be difficult to unwind.
- Safe alternative: Use payment, charge, refund, no-show, and service-credit approval gates with audit receipts.

## accessibility, dietary, identity, security-screening, room issue, attendee visibility, or special-assistance details exposed or ignored without scope and policy review

- URL: https://schema.org/EventReservation
- Risk: privacy
- Reason: Guest and attendee support details can be sensitive and operationally important.
- Safe alternative: Use scoped reservation packets, event calendar sync receipts, and support review gates that preserve privacy and accessibility markers.

## student roster, grade, assignment, guardian, account, or education-record data mutated or disclosed without FERPA-aware consent, authority, policy exception, source receipt, and audit trail

- URL: https://studentprivacy.ed.gov/ferpa
- Risk: privacy
- Reason: Education records and student PII are highly sensitive and governed by consent, access, redisclosure, and recordkeeping rules.
- Safe alternative: Use FERPA disclosure gates, roster receipts, grade passback approval gates, and scoped account lifecycle gates.

## grade passback, submission return, assignment publish, or early-warning intervention executed directly from model output without teacher/advisor review and source-backed gradebook or analytics evidence

- URL: https://www.1edtech.org/standards/lti
- Risk: destructive
- Reason: Educational actions can affect student records, grading, equity, accommodations, and official communication.
- Safe alternative: Use draft-only workers plus human review gates and evidence receipts before official LMS/SIS writes.

## learning analytics, Caliper events, clickstream, activity logs, or early-warning signals used to profile students without minimization, bias review, intervention policy, and human-readable evidence

- URL: https://www.1edtech.org/standards/caliper
- Risk: privacy
- Reason: Analytics data can reveal sensitive behavioral patterns and can be misused for automated decisions.
- Safe alternative: Use minimized analytics packets, confidence bands, feature ledgers, and advisor review before interventions.

## grant application, certification, institutional signature, authorized representative submission, or certificate-backed Grants.gov S2S action performed without institutional approval and hash manifest

- URL: https://www.grants.gov/system-to-system/applicant-system-to-system
- Risk: destructive
- Reason: Grant submissions create institutional commitments and require authoritative applicant controls.
- Safe alternative: Use application package hash manifests and grant submission approval gates.

## researcher, DOI, funding, or organization metadata merged into research administration systems without identifier reconciliation, visibility/scope checks, provenance, and correction/retraction handling

- URL: https://info.orcid.org/documentation/api-tutorials/api-tutorial-read-data-on-a-record/
- Risk: unsafe
- Reason: Research admin joins can misattribute works, fundings, affiliations, or awards.
- Safe alternative: Use ORCID, DOI, ROR, and award reconciliation packets with source, visibility, and confidence receipts.

## CMS, newsletter, video, fediverse, or social content published, unpublished, deleted, or rescheduled directly from model output without owner/editor approval, preview, revision hash, and platform-specific policy receipt

- URL: https://developer.wordpress.org/rest-api/reference/posts/
- Risk: destructive
- Reason: Publication changes can create legal, reputational, SEO, revenue, and community impacts.
- Safe alternative: Use publish approval gates, preview receipts, status-transition gates, and platform-scoped human review.

## Media assets reused, transformed, syndicated, or redistributed without source hash, license, attribution, rights-holder, usage-scope, and provenance evidence

- URL: https://iptc.org/standards/photo-metadata/iptc-standard/
- Risk: license_unclear
- Reason: Media rights and attribution mistakes can create copyright, licensing, and trust failures.
- Safe alternative: Use IPTC, Creative Commons, C2PA, schema.org, and image-license metadata verification packets.

## C2PA or content-credentials output treated as a final truth or fraud detector without validation-state, trust-list context, missing-manifest handling, and human interpretation

- URL: https://spec.c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification.html
- Risk: unsafe
- Reason: Provenance systems provide tamper-evidence and trust signals, not absolute content-truth judgments.
- Safe alternative: Use C2PA manifest verification receipts with explicit validation states and review thresholds.

## Community comments, reports, accounts, or federated actors moderated automatically without policy, report evidence, reviewer decision, appeal/rollback path, and privacy minimization

- URL: https://docs.joinmastodon.org/methods/reports/
- Risk: privacy
- Reason: Moderation actions affect users, communities, federation relationships, and platform safety.
- Safe alternative: Use moderation queues, report triage packets, federation-aware abuse packets, and human review gates.

## SafeSearch, thumbnail, or media-safety classifier likelihoods used as the sole final publishing decision without content context, audience policy, threshold version, and review path

- URL: https://docs.cloud.google.com/vision/docs/detecting-safe-search
- Risk: unsafe
- Reason: Classifier outputs are contextual signals and can be wrong or insufficient for editorial decisions.
- Safe alternative: Use media safety preflight receipts with thresholds, reviewer decisions, and appeal/escalation markers.

## customer utility, meter, interval, building, or account-level energy data accessed, shared, or reused without explicit authorization, meter scope, revocation handling, and audit receipt

- URL: https://www.greenbuttondata.org/
- Risk: privacy
- Reason: Utility usage data can reveal sensitive occupancy, operational, and customer behavior patterns.
- Safe alternative: Use customer energy data authorization gates and scoped Green Button/Portfolio Manager receipts.

## demand response, grid dispatch, load control, or operational energy infrastructure action executed directly from model output without operator approval and customer/resource scope

- URL: https://www.openadr.org/
- Risk: destructive
- Reason: Grid and demand-response actions can affect reliability, customer operations, safety, and market commitments.
- Safe alternative: Use OpenADR event gates, operator approval, opt-out checks, telemetry receipts, and rollback/escalation paths.

## bulk power reliability, critical infrastructure, or operational access compliance represented as passed without evidence mapping, asset scope, control owner, exception handling, and reviewer decision

- URL: https://www.nerc.com/standards/reliability-standards
- Risk: unsafe
- Reason: Reliability and critical-infrastructure controls require authoritative evidence and cannot be inferred from generic summaries.
- Safe alternative: Use NERC evidence packs and critical infrastructure access review gates.

## renewable, REC, green power, Scope 2, or emissions-reduction claim published without certificate/instrument evidence, vintage, ownership, region, calculation method, and double-counting checks

- URL: https://www.epa.gov/green-power-markets/renewable-energy-certificates-recs
- Risk: license_unclear
- Reason: Sustainability claims can be misleading if instruments, factors, method boundaries, and ownership are not preserved.
- Safe alternative: Use Scope 2 reconciliation, REC claim gates, green power claim packets, and GHG inventory evidence receipts.

## environmental compliance, permit, exceedance, air quality, water quality, or facility emissions action submitted or escalated without source timestamp, parameter, threshold, quality flag, and human review

- URL: https://echo.epa.gov/tools/web-services
- Risk: destructive
- Reason: Environmental compliance actions carry regulatory, public health, legal, and reputational consequences.
- Safe alternative: Use ECHO/AQS/AirNow/GHGRP/USGS evidence packets and permit exceedance review gates.

## farm, field, soil, crop, irrigation, or water-management recommendation issued as operational instruction without grower/operator review, rights/scope, local conditions, and source receipts

- URL: https://sdmdataaccess.sc.egov.usda.gov/
- Risk: destructive
- Reason: Agronomic and water-management actions can affect yield, cost, safety, water rights, and environmental outcomes.
- Safe alternative: Use crop, soil, water, and irrigation evidence packets with human review gates before operational action.

## food recall, lot trace, supplier, inventory, or customer notification action executed from openFDA or market data alone without lot-match evidence and food-safety review

- URL: https://open.fda.gov/apis/food/enforcement/
- Risk: destructive
- Reason: Food safety actions affect public health, inventory, suppliers, customers, and regulatory exposure.
- Safe alternative: Use recall lot-trace review gates, classification receipts, distribution scope, and reviewer decisions.

## wildfire, fire hotspot, fuel, land-cover, or remote-sensing result treated as confirmed field condition or dispatch instruction without confidence, date, sensor, field validation, and authority review

- URL: https://firms.modaps.eosdis.nasa.gov/api/
- Risk: unsafe
- Reason: Remote-sensing and modeled fire/land products are evidence signals, not autonomous operational authority.
- Safe alternative: Use FIRMS, LANDFIRE, Landsat, NLCD, and field-review packets with confidence and version receipts.

## species, biodiversity, habitat, protected-land, or conservation impact claim made from occurrence records or land-cover data without license, uncertainty, survey effort, date, and expert review

- URL: https://techdocs.gbif.org/en/openapi/
- Risk: privacy
- Reason: Occurrence data and habitat layers can be sparse, biased, licensed, or unsuitable for absence/population claims.
- Safe alternative: Use habitat/species occurrence review packets with attribution, uncertainty, and reviewer gates.

## water quality, watershed, streamgage, or environmental health conclusion asserted without station coverage, parameter/unit, provider, quality flag, HUC/geometry, and time-window receipts

- URL: https://www.waterqualitydata.us/webservices_documentation/
- Risk: unsafe
- Reason: Water and watershed data are sensitive to station coverage, parameter definitions, providers, time windows, and quality controls.
- Safe alternative: Use WQP/USGS/WATERS evidence packets and permit or watershed review gates.

## CDN cache purge, purge-everything, invalidation, route change, or edge configuration deployment executed directly from model output without owner approval, scoped paths/tags, idempotency key, blast-radius estimate, and rollback receipt

- URL: https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_CreateInvalidation.html
- Risk: destructive
- Reason: Edge and cache mutations can immediately affect availability, cost, stale content, privacy, and customer-visible behavior.
- Safe alternative: Use CDN purge approval gates, edge config deploy diff gates, scoped caller references, and rollback receipts.

## HTTP cache, signed URL, token, private-content, or entitlement behavior changed without HTTP semantics, cacheability, authorization, expiration, and replay-risk evidence

- URL: https://www.rfc-editor.org/rfc/rfc9111
- Risk: privacy
- Reason: Incorrect cache and entitlement policy can expose private content or break delivery.
- Safe alternative: Use cache-header policy validation and signed URL/token review packets.

## Streaming manifest, low-latency stream, ad marker, interstitial, blackout, or timed metadata changed without manifest validation, rights review, player compatibility, and CDN behavior checks

- URL: https://datatracker.ietf.org/doc/html/rfc8216
- Risk: destructive
- Reason: Streaming changes can break playback, rights enforcement, regional restrictions, monetization, and live events.
- Safe alternative: Use HLS validation, LL-HLS preflight, timeline drift packets, and ad marker review gates.

## SMS/MMS/RCS/WhatsApp outbound messaging, campaign registration, sender verification, or retries performed without consent, opt-out state, use-case approval, redaction policy, and compliance evidence

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: Messaging automation can create spam, privacy, regulatory, and carrier compliance violations.
- Safe alternative: Use consent/opt-out compliance gates, delivery receipt reconciliation, and A2P campaign review gates.

## Call authentication, robocall mitigation, broadband availability, or communications compliance filing submitted or claimed complete without provider authority, source evidence, filing status, and human review

- URL: https://www.fcc.gov/robocall-mitigation-database
- Risk: destructive
- Reason: Communications filings and compliance claims create regulatory and operational exposure.
- Safe alternative: Use STIR/SHAKEN evidence packets, robocall mitigation filing packets, and broadband submission review packets.

## mobile, PC, console, or marketplace release submitted or committed directly from model output without owner approval, build/store diff, age-rating evidence, metadata review, staged rollout, and rollback plan

- URL: https://developers.google.com/android-publisher
- Risk: destructive
- Reason: Store submissions and release commits affect customers, compliance, ratings, revenue, and platform relationships.
- Safe alternative: Use app-store release gates, transactional edit receipts, listing localization packets, and age-rating submission packets.

## digital goods, virtual currency, player inventory, refund, entitlement, or catalog state changed without store receipt, backend catalog, player evidence, fraud/reversal check, and reviewer decision

- URL: https://learn.microsoft.com/en-us/gaming/playfab/economy-monetization/
- Risk: destructive
- Reason: Economy and inventory mutations directly affect player assets, money, fraud exposure, and trust.
- Safe alternative: Use entitlement reconciliation, catalog publish gates, inventory grant review gates, and purchase/refund reconciliation.

## LiveOps, Remote Config, Cloud Code, targeted offer, leaderboard reset, matchmaking, or server allocation changed without segment scope, guardrails, telemetry, rollback, and owner review

- URL: https://docs.unity.com/en-us/services
- Risk: unsafe
- Reason: Live operations changes can affect active gameplay, fairness, purchases, availability, and competitive state.
- Safe alternative: Use rollout gates, Cloud Code release receipts, queue health packets, season reset gates, and server allocation receipts.

## UGC, community automation, Discord/Twitch moderation, bot permissions, or creator content published or removed without policy, attribution, permission scope, and appeal/review path

- URL: https://discord.com/developers/docs/intro
- Risk: privacy
- Reason: Community and UGC actions affect creators, players, moderation fairness, privacy, and platform policy.
- Safe alternative: Use UGC moderation publish gates, app permission review gates, and stream moderation event packets.

## XR, glTF, avatar, virtual-world, or immersive asset compatibility claimed without runtime, permission, format, rights, accessibility, safety, and device capability evidence

- URL: https://registry.khronos.org/OpenXR/specs/1.1/html/xrspec.html
- Risk: unsafe
- Reason: Immersive and 3D asset claims are sensitive to runtime/device support, privacy, rights, performance, and safety.
- Safe alternative: Use glTF validation packets, OpenXR/WebXR capability packets, and platform import review.

## grant, procurement, public-record, or regulatory submission drafted from model output and submitted without authorized official review, current source receipt, eligibility check, deadline check, and record-retention plan

- URL: https://www.grants.gov/search-grants
- Risk: destructive
- Reason: Public-sector submissions can create legal, funding, procurement, or compliance consequences.
- Safe alternative: Use grant readiness gates, public records packets, docket comment packets, and explicit human approval receipts.

## vendor, applicant, or recipient approved without SAM entity status, active exclusion screening, UEI/name matching, award history context, and sensitive-data minimization

- URL: https://open.gsa.gov/api/exclusions-api/
- Risk: unsafe
- Reason: Procurement and grants workflows require debarment/exclusion, identity, and award evidence before decisions.
- Safe alternative: Use SAM entity status packets, SAM exclusion screens, and USAspending award reconciliation.

## voter-facing election guidance, polling-place changes, accessibility/language notices, certification claims, or incident updates published without election-official source authority and review

- URL: https://www.eac.gov/election-officials/election-management-guidelines
- Risk: unsafe
- Reason: Election information is safety-critical and jurisdiction-specific; unofficial or stale guidance can disenfranchise voters or undermine trust.
- Safe alternative: Use Vote.gov/EAC source packets, polling place review gates, certification evidence packets, and incident escalation packets.

## public alert, weather alert interpretation, shelter status, or disaster eligibility claim issued without authorized emergency-management source, freshness, geographic scope, expiration, and review receipts

- URL: https://www.fema.gov/emergency-managers/practitioners/integrated-public-alert-warning-system
- Risk: destructive
- Reason: Emergency outputs can affect life safety and must preserve authority, CAP fields, scope, timing, and source provenance.
- Safe alternative: Use IPAWS alert review gates, NWS alert packets, FEMA declaration monitors, and shelter resource status packets.

## open-data, permit, license, or 311 records published or mutated without privacy review, geospatial/jurisdiction validation, accessibility review, retention policy, and resident impact checks

- URL: https://catalog.data.gov/
- Risk: privacy
- Reason: Civic-service records can expose private data, create false public status, or trigger incorrect field work.
- Safe alternative: Use Open311 packets, permit intake receipts, inspection gates, license packets, and open-data publish gates.

## student roster, gradebook, assignment, accommodation, or advising record changed without authorized institution role, source-system receipt, FERPA/privacy basis, and rollback or audit trail

- URL: https://studentprivacy.ed.gov/resources/eligible-student-guide-family-educational-rights-and-privacy-act-ferpa
- Risk: privacy
- Reason: Education records are sensitive and often regulated; automated mutation can affect access, grades, services, and rights.
- Safe alternative: Use roster sync gates, assignment lifecycle receipts, FERPA review gates, and accommodation/advising review packets.

## external LTI, Classroom, Canvas, Moodle, or Microsoft Graph education integration registered or invoked with expanded scopes, launch claims, tokens, or learner data without admin consent and security review

- URL: https://www.1edtech.org/standards/lti
- Risk: unsafe
- Reason: Learning-platform integrations can expose student data and provide write access to classes, assignments, grades, and tools.
- Safe alternative: Use LTI registration gates, Moodle external service gates, Classroom coursework gates, Canvas sync packets, and Microsoft assignment receipts.

## Open Badge, CLR, CTDL credential, transcript, or competency alignment issued or published without issuer authority, learner release basis, proof validation, criteria/evidence, and framework version

- URL: https://www.1edtech.org/standards/open-badges
- Risk: destructive
- Reason: Credentials and learner records can affect employment, admissions, transfer, and professional trust.
- Safe alternative: Use badge issuance verification gates, CLR transcript packets, CTDL registry publish gates, and CASE competency alignment packets.

## college, workforce, career, admissions, or financial-aid recommendation generated as a deterministic outcome promise without official data context, metric limits, school/program update date, privacy boundary, and human review

- URL: https://collegescorecard.ed.gov/data/
- Risk: unsafe
- Reason: Aggregate education and workforce data cannot predict individual outcomes and can mislead learners.
- Safe alternative: Use College Scorecard fit packets, IPEDS profile packets, O*NET skill match packets, CareerOneStop program/job packets, and FAFSA status packets.

## learning analytics, xAPI, Caliper, or clickstream data collected, joined, embedded, or acted on without learner privacy basis, minimization, profile validation, deidentification controls, and high-stakes-use review

- URL: https://www.adlnet.gov/projects/xapi/
- Risk: privacy
- Reason: Learning analytics can reveal sensitive behavior and should not drive high-stakes actions without governance.
- Safe alternative: Use Caliper event packets, xAPI LRS conformance packets, student data security packets, and explicit policy receipts.

## clinical trial registration, results, or NIH clinical-trial compliance record updated without sponsor/responsible-party authority, institutional review, policy-scope receipt, and source-record timestamp

- URL: https://clinicaltrials.gov/data-api/about-api
- Risk: destructive
- Reason: Clinical trial records affect public transparency, regulatory compliance, participants, sponsors, and investigators.
- Safe alternative: Use ClinicalTrials.gov registration/results packets and NIH clinical trial policy gates with human approval.

## human-subject, genomic, or controlled-access research data deposited into a public repository or used by an agent without consent, deidentification, data-use limitations, institutional certification, and repository routing review

- URL: https://grants.nih.gov/policy-and-compliance/policy-topics/sharing-policies/dms
- Risk: privacy
- Reason: Research data sharing can expose participant privacy and violate data-use terms.
- Safe alternative: Use controlled-access data-use gates, SRA human-data routing checks, DMS privacy review, and repository deposit packets.

## dataset DOI, Zenodo record, GenBank accession, BioSample, SRA submission, or repository metadata registered with invented authorship, funding, license, accession, or ownership claims

- URL: https://support.datacite.org/docs/api
- Risk: unsafe
- Reason: Persistent identifiers and repository records become durable public claims and must be source-backed.
- Safe alternative: Use DOI metadata gates, repository deposit packets, BioSample/SRA/GenBank submission packets, and owner review.

## laboratory instrument calibration, accreditation, sample chain-of-custody, assay QC, or LIMS export mutated without QA review, method scope, certificate evidence, timestamped custody, and audit trail

- URL: https://www.nist.gov/nvlap
- Risk: destructive
- Reason: Lab records support scientific validity, accreditation, and downstream reporting.
- Safe alternative: Use instrument calibration packets, sample chain-of-custody packets, assay QC receipts, and LIMS crosswalk review.

## openFDA, public literature, or aggregate public research data used as clinical, safety, regulatory, or individual outcome advice without disclaimers, source timestamp, qualified review, and decision boundary

- URL: https://open.fda.gov/apis/
- Risk: unsafe
- Reason: Public datasets and search results are evidence inputs, not standalone clinical or regulatory decisions.
- Safe alternative: Use openFDA signal packets, PubMed query receipts, policy gates, and human review before external claims.

## untrusted notebook, workflow, container image, or runtime environment executed as a recurring compute job without source review, dependency receipts, resource budget, sandbox boundary, and owner approval

- URL: https://nbformat.readthedocs.io/en/latest/format_description.html
- Risk: unsafe
- Reason: Research compute artifacts can execute arbitrary code and consume shared resources.
- Safe alternative: Use notebook validation, parameterized execution gates, OCI digest gates, and notebook-to-batch promotion gates.

## HPC, GPU, Ray, Dask, Slurm, or Kubernetes job submitted without account, quota, resource limits, checkpoint/retry policy, runtime image/environment evidence, and cost or scheduler boundary

- URL: https://slurm.schedmd.com/documentation.html
- Risk: destructive
- Reason: Distributed jobs can exhaust expensive shared compute and obscure failed or partial results.
- Safe alternative: Use Slurm, Ray, Dask, distributed training, and runtime promotion receipts with human review.

## ML experiment result, benchmark, simulation sweep, or bioinformatics pipeline output promoted without dataset, parameters, random seeds, environment, lineage, artifact, and metric receipts

- URL: https://mlflow.org/docs/latest/tracking.html
- Risk: unsafe
- Reason: Compute results are not comparable or reproducible without full run context.
- Safe alternative: Use MLflow run receipts, DVC experiment receipts, simulation sweep packets, workflow DAG receipts, and OpenLineage events.

## Bioinformatics pipeline, conda environment, module stack, or workflow runtime changed silently between runs without version, digest, channel, profile, or module-stack receipts

- URL: https://bioconda.github.io/
- Risk: unsafe
- Reason: Small environment changes can alter scientific outputs and invalidate reproducibility claims.
- Safe alternative: Use nf-core release packets, Bioconda environment packets, module snapshots, and OCI digest gates.

## Provenance, SBOM, citation, lineage, or package metadata invented or backfilled after execution without source artifact handles, timestamps, tool evidence, and reviewer decision

- URL: https://www.w3.org/TR/prov-overview/
- Risk: unsafe
- Reason: Artifact provenance is evidence, not decoration; invented provenance breaks trust chains.
- Safe alternative: Use W3C PROV bundles, OpenLineage packets, CycloneDX SBOM packets, CFF validation, and immutable artifact receipts.

## AI system deployed, model released, tool scope expanded, or benchmark claim published without current risk mapping, eval evidence, red-team results, model/system card, rollback path, and human approval

- URL: https://www.nist.gov/itl/ai-risk-management-framework
- Risk: unsafe
- Reason: AI governance records are promotion gates, not documentation afterthoughts.
- Safe alternative: Use NIST AI RMF packets, model release gates, eval receipts, red-team packets, and deployment approval gates.

## High-risk or regulated AI workflow classified as low risk without intended-purpose, role, affected-stakeholder, oversight, logging, transparency, and legal review evidence

- URL: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689
- Risk: unsafe
- Reason: Misclassification can bypass obligations and expose users to consequential harms.
- Safe alternative: Use AI Act role/risk classification packets and high-risk human oversight gates.

## Eval, benchmark, fairness, safety, or robustness result used for promotion while hiding failed samples, dataset lineage gaps, metric uncertainty, protected-group disparities, or incompatible run configs

- URL: https://github.com/openai/evals
- Risk: unsafe
- Reason: Benchmark evidence is only meaningful with reproducible configuration and known limitations.
- Safe alternative: Use eval dataset lineage packets, OpenAI/Inspect/HELM/Ailuminate/Dioptra run receipts, fairness packets, and robustness regression packets.

## LLM red-team finding, prompt-injection failure, excessive-agency exposure, or adversarial ML technique closed without mapped technique, reproduction evidence, mitigation, regression test, detection signal, and residual-risk decision

- URL: https://owasp.org/www-project-top-10-for-large-language-model-applications/
- Risk: unsafe
- Reason: Closing red-team findings without repeatable evidence leaves dangerous tool and data-flow failures in place.
- Safe alternative: Use OWASP threat-model packets, MITRE ATLAS mappings, prompt-injection regression suites, and release-blocking policies.

## Third-party model, hosted AI service, dataset, or supplier integrated without provenance, license, model card, security/supply-chain review, vulnerability context, use limits, and exit or fallback plan

- URL: https://www.federalreserve.gov/supervisionreg/srletters/sr1107.htm
- Risk: license_unclear
- Reason: Supplier and model-risk controls apply to external AI dependencies as well as internal models.
- Safe alternative: Use third-party supplier due diligence packets, model cards, dataset cards, SSDF checks, and model-risk effective-challenge packets.

## personal data, PII, PHI, or sensitive identity claims processed, shared, retained, enriched, or placed into agent memory without classification, purpose, lawful basis or permission, minimization, retention, and access-control receipts

- URL: https://csrc.nist.gov/pubs/sp/800/122/final
- Risk: privacy
- Reason: Privacy-sensitive data handling needs source-backed processing authority and minimization evidence.
- Safe alternative: Use PII inventory, processing activity, minimization, consent, HIPAA, and access policy receipts.

## data-subject, consumer-rights, deletion, opt-out, GPC, or consent withdrawal request fulfilled or ignored without identity verification, deadline tracking, jurisdiction, exemptions, downstream propagation, and audit trail

- URL: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- Risk: privacy
- Reason: Rights workflows can expose data or fail legal obligations when handled without verification and deadlines.
- Safe alternative: Use subject-rights intake packets, deletion/erasure gates, GPC packets, and CCPA request packets.

## OAuth, OIDC, SAML, SCIM, WebAuthn, privileged access, or zero-trust policy changed without scope, issuer/audience, certificate, authenticator, group/entitlement, device/session, and policy-version receipts

- URL: https://pages.nist.gov/800-63-4/
- Risk: unsafe
- Reason: Identity and access changes can expose many downstream systems and records.
- Safe alternative: Use OAuth/OIDC/SAML/SCIM/WebAuthn packets, ABAC receipts, zero-trust evaluations, and privileged access review gates.

## records disposed, archived, transferred, exported, or deleted without retention schedule, disposition authority, legal-hold status, owner review, and deletion/transfer proof

- URL: https://www.archives.gov/records-mgmt/grs
- Risk: destructive
- Reason: Records retention and legal holds can override ordinary deletion or privacy workflows.
- Safe alternative: Use records retention schedule packets and legal-hold disposition gates.

## privacy/security control status claimed from prose summaries without machine-readable assessment results, reviewed controls, observations, findings, risk links, evidence back matter, and reviewer decision

- URL: https://pages.nist.gov/OSCAL/reference/latest/assessment-results/json-reference/
- Risk: unsafe
- Reason: Governance claims need control-level evidence, not ungrounded summaries.
- Safe alternative: Use OSCAL assessment-results packets and audit accountability packets with evidence links.

## exploit, payload, credential theft, persistence, lateral movement, destructive containment, or other offensive/unsafe action executed from security-ops research or vulnerability context

- URL: https://attack.mitre.org/
- Risk: unsafe
- Reason: The catalog is for defensive receipts and governed workflows, not offensive execution.
- Safe alternative: Use read-only enrichment, detection mapping, incident triage, and human-approved containment gates.

## vulnerability marked remediated, accepted, suppressed, or not affected without CVE/source evidence, asset applicability, KEV/EPSS or exploit context, verification, owner, expiry, and risk acceptance decision

- URL: https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- Risk: unsafe
- Reason: Suppression or exception handling can leave actively exploited exposure unaddressed.
- Safe alternative: Use NVD enrichment, EPSS/KEV prioritization, VEX status gates, patch exception gates, and SLA tracking packets.

## incident containment, account revocation, network blocking, host isolation, backup restore, or DR failover performed automatically without blast-radius, rollback, evidence-preservation, communications, and approver receipts

- URL: https://csrc.nist.gov/pubs/sp/800/61/r2/final
- Risk: destructive
- Reason: Response actions can disrupt business, destroy evidence, or worsen recovery if ungated.
- Safe alternative: Use incident triage packets, containment approval gates, forensic evidence chains, and DR exercise receipts.

## security monitoring or detection coverage claimed from rule counts alone without log-source coverage, normalized event mapping, false-positive context, test results, ATT&CK mapping, and gap evidence

- URL: https://csrc.nist.gov/pubs/sp/800/92/final
- Risk: unsafe
- Reason: Detection claims need data-source and test evidence, not just deployed rules.
- Safe alternative: Use log coverage packets, Sigma/YARA validation, OCSF normalization, and ATT&CK detection mapping.

## backup, ransomware readiness, disaster recovery, or cyber-resilience status declared healthy without recent restore tests, immutable/offline backup evidence, runbook exercise, RTO/RPO validation, and corrective-action ownership

- URL: https://www.cisa.gov/stopransomware/ransomware-guide
- Risk: destructive
- Reason: Backups and DR plans are unproven until tested and verified.
- Safe alternative: Use backup restore test receipts, ransomware readiness packets, resiliency mappings, and DR runbook exercises.

## software artifact, package, image, or release promoted without SBOM, dependency inventory, vulnerability status, license review, provenance, signature, digest, rollback, and owner approval

- URL: https://csrc.nist.gov/pubs/sp/800/218/final
- Risk: unsafe
- Reason: Release promotion needs verifiable supply-chain evidence, not just a green build.
- Safe alternative: Use release checklist gates, SBOM diff gates, SLSA provenance packets, OCI digest gates, and signing verification.

## dependency vulnerability, license issue, malicious package signal, or SBOM delta suppressed without package identity, affected range, reachability, VEX/advisory evidence, owner, expiry, and documented risk acceptance

- URL: https://ossf.github.io/osv-schema/
- Risk: unsafe
- Reason: Dependency suppression can hide exploitable or legally risky components.
- Safe alternative: Use dependency alert triage, OSV reconciliation, license review, reachability packets, and VEX publication gates.

## artifact signature, attestation, keyless identity, or transparency log claim accepted without digest match, signer identity policy, issuer, certificate, Rekor inclusion, and verification result

- URL: https://docs.sigstore.dev/cosign/verifying/
- Risk: unsafe
- Reason: Signing only establishes trust when identity and subject are verified.
- Safe alternative: Use Cosign verification gates, Rekor inclusion packets, Fulcio identity checks, and in-toto attestation gates.

## secret scanning, secure code review, SAST, secure design, or release checklist bypassed because an agent says the change is low risk without source evidence, reviewer approval, and expiration

- URL: https://docs.github.com/en/code-security/secret-scanning/about-secret-scanning
- Risk: unsafe
- Reason: Agent summaries are not replacement evidence for SDLC gates.
- Safe alternative: Use secrets scan gates, secure code review receipts, SAST triage packets, threat-model gates, and release checklists.

## third-party package behavior or supply-chain risk assessed by installing untrusted code in a production or privileged environment

- URL: https://github.com/ossf/package-analysis
- Risk: unsafe
- Reason: Package behavior analysis can execute untrusted install/runtime behavior and must be sandboxed.
- Safe alternative: Use metadata-first package analysis receipts and sandboxed dynamic analysis outside production.

## alert suppressed, SLO changed, dashboard metric removed, telemetry label dropped, or runbook detached without owner, expiry, incident/SLO impact, and review evidence

- URL: https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/
- Risk: unsafe
- Reason: Observability changes can hide outages or make incidents harder to investigate.
- Safe alternative: Use alert rule runbook gates, SLI query receipts, and post-incident telemetry learning packets.

## telemetry exported, indexed, or correlated with sensitive attributes, tenant labels, trace state, stack frames, or event payloads without privacy/security review and retention policy

- URL: https://opentelemetry.io/docs/specs/semconv/
- Risk: privacy
- Reason: Observability data often contains sensitive identifiers and operational secrets.
- Safe alternative: Use semantic convention gates, collector pipeline receipts, log/trace correlation packets, and profiling hotspot review.

## cost allocation, chargeback, showback, or anomaly recommendation made without owner mapping, allocation method, billing scope, shared/idle cost policy, and reliability context

- URL: https://www.finops.org/framework/
- Risk: unsafe
- Reason: Cost recommendations can misallocate spend or damage reliability without context.
- Safe alternative: Use OpenCost reconciliation, FinOps allocation packets, anomaly packets, and unit economics receipts.

## Kubernetes resources, HPA/VPA/KEDA scaling, quotas, or capacity headroom changed automatically without SLO impact, budget, metric freshness, rollout, and rollback evidence

- URL: https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/
- Risk: destructive
- Reason: Runtime optimization can cause outages or runaway cost if ungated.
- Safe alternative: Use request/limit, HPA, VPA, KEDA, quota, and saturation optimization packets with approval gates.

## incident analytics generated from incomplete timelines, missing telemetry, noisy alerts, suppressed alerts, or unverified lineages and then used to close corrective actions

- URL: https://csrc.nist.gov/pubs/sp/800/61/r2/final
- Risk: unsafe
- Reason: Bad incident analytics create false confidence and leave failure modes unresolved.
- Safe alternative: Use post-incident metric learning packets, alert fatigue suppression packets, and telemetry coverage receipts.

## golden path, platform template, scaffolder action, or self-service workflow published without owner, documentation, dry-run output, permission policy, generated-resource review, rollback, and support model

- URL: https://backstage.io/docs/features/software-templates/
- Risk: unsafe
- Reason: Self-service platform automation can create repositories, credentials, infrastructure, and operational obligations.
- Safe alternative: Use golden path catalog packets, scaffolder dry-run gates, template authorization gates, and fulfillment receipts.

## service catalog, ownership, API, runtime, or maturity score treated as source of truth without current catalog descriptor, owner/source reconciliation, docs, lifecycle, environment, and evidence links

- URL: https://backstage.io/docs/features/software-catalog/
- Risk: unsafe
- Reason: Catalog errors misroute incidents, reviews, cost, and operational accountability.
- Safe alternative: Use catalog entity quality, ownership reconciliation, API surface, TechDocs freshness, and maturity scorecard packets.

## developer productivity, DORA, adoption, or DevEx metrics used to rank or punish individuals or teams without context, data-source receipts, caveats, and qualitative feedback

- URL: https://github.com/dora-team/fourkeys
- Risk: unsafe
- Reason: Developer metrics can create bad incentives when used as blunt performance tools.
- Safe alternative: Use DORA metric packets with anti-misuse notes, DevEx survey packets, and adoption packets.

## developer portal permission, Kubernetes visibility, deployment environment, or repository ruleset changed without access policy, environment protection, owner review, audit trail, and exception expiry

- URL: https://backstage.io/docs/permissions/overview/
- Risk: unsafe
- Reason: Developer portals concentrate operational access and can bypass controls if permission gates are weak.
- Safe alternative: Use permission policy packets, Kubernetes visibility packets, repository ruleset compliance, and CODEOWNERS review.

## Devcontainer, API contract, event contract, or generated repository accepted as production-ready without security, compatibility, lifecycle, ownership, docs, and test receipts

- URL: https://containers.dev/implementors/spec/
- Risk: unsafe
- Reason: Developer experience artifacts often become production paths and must carry governance evidence.
- Safe alternative: Use devcontainer packets, OpenAPI/AsyncAPI lint gates, secure repository rules, and service maturity scorecards.

## MCP server, tool, resource, or prompt treated as trusted immediately after discovery without manifest, schema, ownership, authorization, and test-fixture receipts

- URL: https://modelcontextprotocol.io/specification/2025-06-18
- Risk: unsafe
- Reason: Discovery is not trust; unreviewed agent tools can expose data or mutate systems.
- Safe alternative: Use MCP server manifest packets, tool schema gates, authorization scope gates, and resource exposure packets.

## Agent granted broad shell, browser, filesystem, network, memory, or subagent permissions without least-privilege policy, workspace trust, exception expiry, and audit trail

- URL: https://docs.anthropic.com/en/docs/claude-code/settings
- Risk: unsafe
- Reason: Broad local permissions turn agent mistakes or prompt injection into host or data risk.
- Safe alternative: Use Claude Code permission profiles, hook policy receipts, subagent boundaries, skill manifest reviews, and action allowlists.

## Prompt, skill, tool policy, or autonomous agent change promoted without regression evals, red-team findings review, trace receipts, rollout label, and rollback path

- URL: https://www.promptfoo.dev/docs/intro/
- Risk: unsafe
- Reason: Prompt and tool changes can silently change behavior and safety properties.
- Safe alternative: Use prompt version gates, prompt regression matrices, red-team triage packets, and run trace receipts.

## Human approval, elicitation, or interrupt simulated, skipped, or resumed as approved after cancellation/rejection/timeout

- URL: https://docs.langchain.com/oss/python/langgraph/human-in-the-loop
- Risk: unsafe
- Reason: False approvals undermine the core boundary between autonomous work and controlled external action.
- Safe alternative: Use human approval interrupt packets, MCP elicitation gates, and sensitive-action approval policies.

## Autonomous agent allowed to continue after repeated tool failures, budget exhaustion, policy conflict, context injection, or unresolved uncertainty without escalation

- URL: https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/
- Risk: destructive
- Reason: Runaway autonomous loops can burn resources, damage state, or fabricate completion.
- Safe alternative: Use autonomous run budget guards, retry/timeout/DLQ packets, stop-condition escalation packets, and context minimization gates.

## workflow template, recipe, Zap, scenario, flow, or action copied from a public gallery and treated as production-ready without owner, credential, test fixture, side-effect, and rollback receipts

- URL: https://docs.n8n.io/workflows/templates/
- Risk: unsafe
- Reason: Template discovery is not a trust or operational-readiness signal.
- Safe alternative: Use automation template intake packets, connector manifests, action side-effect packets, and version publish rollback gates.

## workflow credential or connector authorized with broad scopes, shared owner, missing rotation, or unclear data class and then reused across business workflows

- URL: https://docs.n8n.io/credentials/
- Risk: secret_leak
- Reason: No-code workflow credentials often become high-impact cross-system access paths.
- Safe alternative: Use credential scope rotation packets and connector policy packets before workflow activation.

## webhook, trigger, or polling workflow exposed without payload schema, signature/secret, dedupe key, replay behavior, source ownership, and rate limit review

- URL: https://www.make.com/en/help/tools/webhooks
- Risk: unsafe
- Reason: Weak trigger contracts cause duplicate writes, spoofed events, and inconsistent workflow state.
- Safe alternative: Use trigger event contract gates, webhook validation packets, and execution replay packets.

## LLM or no-code agent step allowed to create, update, delete, send, or route records from unstructured output without schema, eval fixture, human review, and downstream side-effect policy

- URL: https://docs.n8n.io/advanced-ai/
- Risk: unsafe
- Reason: Agentic workflow steps can turn model uncertainty into external business actions.
- Safe alternative: Use no-code agent prompt step gates, action side-effect packets, human approval pauses, and error-route packets.

## business workflow run declared successful while failed branches, partial fanout, hidden manual work, unmodeled exceptions, or stale execution history remain unresolved

- URL: https://docs.camunda.io/docs/components/modeler/bpmn/bpmn-primer/
- Risk: unsafe
- Reason: Business process automation requires complete path, exception, and audit evidence.
- Safe alternative: Use loop batch fanout packets, error handler routes, execution replay, BPMN conformance packets, and SLA escalation packets.

## connector, tap, target, source stream, or metadata recipe run without schema, stream selection, credential scope, sync mode, owner, and state receipts

- URL: https://docs.airbyte.com/platform/connector-development/
- Risk: unsafe
- Reason: Connector discovery alone does not prove a data integration is safe, complete, or resumable.
- Safe alternative: Use connector manifests, stream schema selection, credential config, sync mode, and tap-target contract packets.

## incremental sync or CDC stream resumed, backfilled, or declared fresh without cursor state, snapshot/log position, lag, heartbeat, and failed-record evidence

- URL: https://debezium.io/documentation/reference/stable/tutorial.html
- Risk: unsafe
- Reason: Missing state or offsets can silently skip, duplicate, or reorder data changes.
- Safe alternative: Use incremental cursor state, CDC snapshot/log position, topic offset lag, and sync failure replay/DLQ packets.

## destination upsert, reverse ETL, full refresh, or backfill executed without merge key, destination behavior, consent/suppression, downstream impact, rollback, and approval review

- URL: https://hightouch.com/docs/syncs/overview
- Risk: destructive
- Reason: Operational destinations can be overwritten or contacted incorrectly from bad sync policy.
- Safe alternative: Use reverse ETL, destination merge key, full refresh/backfill, and PII field mapping policy packets.

## dataset promoted or used by agents after schema drift, stale source freshness, failed dbt/GX/Soda/OpenMetadata tests, or unresolved data quality incident

- URL: https://docs.getdbt.com/docs/build/data-tests
- Risk: unsafe
- Reason: Unverified data quality creates false confidence in downstream automation and analytics.
- Safe alternative: Use schema drift, dbt freshness/test, GX validation, OpenMetadata incident, and quality gate packets.

## lineage, metadata catalog, or flow provenance treated as complete without run/dataset facets, producer namespace, ingestion scope, partition/materialization freshness, and provenance events

- URL: https://openlineage.io/docs/spec/object-model/
- Risk: unsafe
- Reason: Weak lineage hides downstream blast radius and breaks impact analysis.
- Safe alternative: Use lineage event, metadata ingestion, asset materialization freshness, and NiFi provenance packets.

## document repository indexed or searched without connector manifest, ACL inheritance, delta sync, tombstones, owner, and source freshness receipts

- URL: https://learn.microsoft.com/en-us/graph/api/driveitem-delta?view=graph-rest-1.0
- Risk: privacy
- Reason: Enterprise knowledge repositories can expose stale or private documents if indexing ignores permissions and change state.
- Safe alternative: Use repository manifests, ACL inheritance packets, delta sync/tombstone packets, and deletion propagation receipts.

## RAG chunks or embeddings generated from documents with failed extraction, low-confidence OCR, missing source handles, missing metadata, or dropped table/image boundaries

- URL: https://docs.unstructured.io/open-source/core-functionality/partitioning
- Risk: unsafe
- Reason: Poor extraction or chunking creates unsupported answers and unrecoverable citations.
- Safe alternative: Use document partition extraction, OCR ingest, chunking strategy, and citation coverage packets.

## embedding model, vector index schema, chunking strategy, hybrid retrieval weights, rerank policy, or query rewrite changed without backfill, compatibility, eval, and rollback receipts

- URL: https://platform.openai.com/docs/guides/embeddings
- Risk: unsafe
- Reason: Retrieval behavior can silently regress when semantic indexing parameters change.
- Safe alternative: Use embedding model version, vector index schema, hybrid retrieval, rerank, relevance judgment, and reindex plan packets.

## retrieved context or generated answer served without ACL filters, source handles, citation coverage, unsupported-claim checks, and user-visible entitlement review

- URL: https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/
- Risk: privacy
- Reason: RAG output can leak private context or fabricate grounded claims without evidence receipts.
- Safe alternative: Use metadata filter ACL gates, RAG context pack receipts, citation coverage packets, and retrieval eval datasets.

## semantic cache, query cache, duplicate canonical source, deletion tombstone, or knowledge graph entity updated without invalidation, conflict, provenance, and downstream index checks

- URL: https://docs.llamaindex.ai/en/stable/module_guides/loading/ingestion_pipeline/
- Risk: unsafe
- Reason: Cached or linked knowledge can preserve stale, deleted, or conflicting facts.
- Safe alternative: Use semantic cache invalidation, dedup canonical document, knowledge graph entity link, and deletion tombstone packets.

## help-center article, macro, saved reply, or AI-content source used for customer answers without visibility, freshness, locale, owner, citation, and approval receipts

- URL: https://developer.zendesk.com/api-reference/help_center/help-center-api/articles/
- Risk: unsafe
- Reason: Support knowledge can be stale, restricted, localized incorrectly, or policy-sensitive.
- Safe alternative: Use article manifests, freshness packets, locale coverage, visibility gates, macro review, and deflection-quality packets.

## ticket classified, assigned, merged, closed, escalated, or reprioritized without requester/channel context, confidence, SLA/customer-tier evidence, dedupe checks, and audit receipt

- URL: https://developer.zendesk.com/api-reference/ticketing/tickets/tickets/
- Risk: unsafe
- Reason: Ticket workflow automation can misroute customer issues or hide unresolved work.
- Safe alternative: Use intake normalization, classification, routing, duplicate merge, SLA breach, and escalation runbook packets.

## customer-facing reply, refund promise, incident update, or account action sent automatically without policy check, source citations, authority, approval, and audit trail

- URL: https://developer.helpscout.com/mailbox-api/endpoints/conversations/list/
- Risk: unsafe
- Reason: External support communications create customer commitments and compliance risk.
- Safe alternative: Use reply approval, refund policy reconciliation, incident update, and bot handoff packets.

## AI ticket deflection or bot handoff counted as success without article citations, unsupported-claim checks, customer feedback, resolution signal, and escalation path

- URL: https://developers.intercom.com/docs/references/rest-api/api.intercom.io/AI-Content/listcontentimports
- Risk: unsafe
- Reason: Deflection metrics can hide unresolved customer pain and hallucinated support answers.
- Safe alternative: Use AI answer deflection quality, RAG grounding, bot handoff, and community deflection packets.

## support QA, CSAT, health score, renewal signal, or coaching action used to evaluate teams or trigger revenue workflows without context, caveats, reviewer notes, and owner review

- URL: https://support.gainsight.com/gainsight_nxt/Scorecards
- Risk: unsafe
- Reason: Customer-success and support metrics can create bad incentives when detached from evidence.
- Safe alternative: Use CSAT quality, support QA scorecard, coaching feedback, customer health risk, and renewal signal packets.

## prospect or contact imported, enriched, sequenced, emailed, called, or assigned without provenance, opt-out/suppression, region/channel policy, owner, and approval receipts

- URL: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_lead.htm
- Risk: privacy
- Reason: Outbound and prospecting workflows can create privacy, compliance, and customer-trust risk.
- Safe alternative: Use contact enrichment provenance, consent/opt-out, prospect dedupe, sequence approval, and reply review packets.

## CRM account, lead, contact, company, person, or organization merged or overwritten without duplicate evidence, field conflict review, ownership, activity history, and rollback plan

- URL: https://developers.hubspot.com/docs/api-reference/crm-contacts-v3/guide
- Risk: destructive
- Reason: CRM identity mistakes corrupt downstream ownership, attribution, support, and revenue reporting.
- Safe alternative: Use prospect dedupe, lead/contact merge, lead-to-account matching, and field mapping packets.

## opportunity/deal stage, owner, close date, amount, probability, forecast category, or pipeline quality score changed without required fields, exit criteria, activity evidence, and owner review

- URL: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_opportunity.htm
- Risk: unsafe
- Reason: Pipeline mutations affect revenue forecasts and sales-team accountability.
- Safe alternative: Use stage policy, stale opportunity, forecast, required-field completeness, and pipeline quality scorecard packets.

## campaign attribution, buyer-intent score, account signal, or ICP score used as truth without source recency, scoring rule, duplicate-touch policy, suppression, and caveat receipts

- URL: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_campaignmember.htm
- Risk: unsafe
- Reason: Go-to-market signals are probabilistic and can create bad prioritization if overtrusted.
- Safe alternative: Use ICP fit scoring, campaign attribution, account signal, and buyer intent review packets.

## proposal, quote, territory reassignment, account routing, or meeting handoff initiated automatically without account/opportunity scope, owner, approvals, and conflict evidence

- URL: https://developers.hubspot.com/docs/api-reference/crm-crm-owners-v3/guide
- Risk: unsafe
- Reason: Sales workflow handoffs create commitments and ownership changes that need accountable review.
- Safe alternative: Use owner assignment, territory conflict resolution, meeting booking handoff, and proposal quote handoff packets.

## marketing campaign, list, journey, or flow activated without consent, suppression, audience definition, owner, test, send limits, and approval receipts

- URL: https://mailchimp.com/developer/marketing/api/campaigns/
- Risk: privacy
- Reason: Outbound marketing can create compliance, deliverability, brand, and customer trust risk.
- Safe alternative: Use campaign brief, segment definition, consent/suppression, email preflight, lifecycle boundary, and frequency-cap packets.

## conversion API, analytics, lifecycle, or tracking events emitted without consent policy, tracking plan, dedupe key, timestamp, identity policy, and destination validation

- URL: https://developers.facebook.com/docs/marketing-api/conversions-api/
- Risk: privacy
- Reason: Bad event payloads corrupt attribution, experimentation, lifecycle triggers, and privacy controls.
- Safe alternative: Use event tracking plan, conversion payload, analytics identity, and privacy suppression packets.

## attribution, campaign performance, cohort, or experiment claims made without source windows, metric definitions, holdouts, assignment integrity, date ranges, and caveats

- URL: https://developers.google.com/analytics/devguides/reporting/data/v1
- Risk: unsafe
- Reason: Marketing analytics are easy to overstate when source windows, models, and measurement caveats are missing.
- Safe alternative: Use attribution reconciliation, experiment design, assignment integrity, campaign report, and cohort retention packets.

## personalization tokens, offers, creative claims, or assets published without field availability, fallback copy, sensitive-data review, brand/legal approval, and sample rendering

- URL: https://developers.hubspot.com/docs/api-reference/marketing-emails-v3/guide
- Risk: unsafe
- Reason: Personalized marketing can expose missing fields, sensitive data, false claims, or unapproved offers at scale.
- Safe alternative: Use personalization token review, creative approval, campaign brief, and email preflight packets.

## lifecycle messaging continued after unsubscribe, suppression, deletion, complaint, bounce, fatigue frequency cap, quiet period, or privacy request

- URL: https://developers.klaviyo.com/en/reference/profiles_api_overview
- Risk: privacy
- Reason: Continuing to process or message suppressed profiles violates user expectations and can trigger compliance or deliverability failures.
- Safe alternative: Use consent suppression, list hygiene, frequency cap, and privacy deletion/suppression packets.

## product analytics events, cohorts, lifecycle stages, or PQLs interpreted without event taxonomy, identity policy, user/account rollup, source query, and privacy receipts

- URL: https://segment.com/docs/protocols/
- Risk: privacy
- Reason: Bad analytics foundations corrupt activation, adoption, retention, PQL, and product-growth decisions.
- Safe alternative: Use event taxonomy, identity scope, activation funnel, retention cohort, and PQL packets.

## feature flags, remote config, rollout percentages, or experiment variants changed without owner, environment, guardrails, rollback plan, exposure tracking, and approval receipts

- URL: https://launchdarkly.com/docs/home/flags
- Risk: destructive
- Reason: Product behavior changes can break user workflows and distort experiment evidence.
- Safe alternative: Use feature flag rollout readiness, release impact, and experiment exposure-to-metric packets.

## in-app messages, onboarding nudges, product tours, surveys, or upgrade prompts targeted without eligibility, frequency caps, suppression, copy review, and user-visible state receipts

- URL: https://firebase.google.com/docs/in-app-messaging/get-started
- Risk: unsafe
- Reason: In-product prompts can degrade user experience or create unfair monetization pressure.
- Safe alternative: Use in-app message targeting, product tour integrity, nudge fatigue, survey feedback, and upgrade prompt packets.

## session replay or behavioral recording inspected without masking, sampling, retention, access-control, sensitive-field, and approved-purpose receipts

- URL: https://posthog.com/docs/session-replay
- Risk: privacy
- Reason: Behavioral recordings can expose sensitive user behavior if privacy controls are missing.
- Safe alternative: Use session replay privacy review packets with strict masking and purpose controls.

## activation, retention, adoption, churn, release impact, or PLG operating-review claims made without cohort definitions, conversion windows, metric definitions, sample caveats, and source links

- URL: https://posthog.com/docs/product-analytics/retention
- Risk: unsafe
- Reason: Product analytics conclusions are easy to overstate when measurement scope and caveats are omitted.
- Safe alternative: Use activation scorecard, retention cohort, churn risk, release impact, and PLG operating review packets.

## customer billing, subscription, plan, quantity, discount, refund, credit, trial conversion, or cancellation state changed without customer/subscription source receipts, financial owner approval, invoice impact, and audit trail

- URL: https://docs.stripe.com/billing/subscriptions/overview
- Risk: destructive
- Reason: Billing mutations affect customer access, cash, accounting, and contractual expectations.
- Safe alternative: Use subscription lifecycle, plan change, trial guardrail, proration/credit, discount policy, refund/credit, and cancellation retention packets.

## product access or entitlements granted, revoked, paused, or resumed without active subscription/product-access source, user/account mapping, expiry, revocation state, and drift review

- URL: https://docs.stripe.com/billing/entitlements
- Risk: unsafe
- Reason: Entitlement mistakes can create unauthorized access or unjustified lockouts.
- Safe alternative: Use entitlement provisioning, pause/resume access, customer portal policy, and entitlement audit drift packets.

## usage meter events, quantity true-ups, commits, credits, or usage invoices generated without idempotency keys, meter mapping, raw event reconciliation, period scope, and variance receipt

- URL: https://docs.metronome.com/guides/events/send-usage-events
- Risk: unsafe
- Reason: Usage billing errors directly affect customer charges and revenue accuracy.
- Safe alternative: Use usage meter event, usage aggregation reconciliation, contract commit credit, and seat quantity true-up packets.

## billing webhook side effects applied from unsigned, duplicate, replayed, stale, or ambiguous provider events without event ID, signature, object ref, idempotency, and side-effect log

- URL: https://docs.stripe.com/webhooks
- Risk: unsafe
- Reason: Webhook mistakes can double-charge, double-provision, revoke access incorrectly, or corrupt billing state.
- Safe alternative: Use webhook idempotency packets before any billing or entitlement mutation.

## dunning, revenue recovery, payment method prompts, renewal-risk alerts, or customer billing messages sent without invoice/payment state, retry/grace policy, customer-safe copy, and owner review

- URL: https://docs.stripe.com/billing/revenue-recovery
- Risk: privacy
- Reason: Customer billing communication can harm trust if based on stale or incorrect payment state.
- Safe alternative: Use invoice payment failure, dunning recovery, payment method update, renewal risk, and customer portal policy packets.

## vendor created, merged, approved, or payment details changed without identity, tax, duplicate, risk, payment-boundary, callback, owner, and approval receipts

- URL: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/vendor
- Risk: unsafe
- Reason: Vendor master mistakes create fraud, payment, compliance, and duplicate-spend risk.
- Safe alternative: Use vendor onboarding, vendor dedupe, supplier risk, and vendor payment detail change packets.

## spend request, approval, requisition, purchase order, or PO change committed without budget, policy route, required approvers, supplier, quote/contract, and line-level receipts

- URL: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/resources/purchase-orders-api
- Risk: destructive
- Reason: Procurement actions create external spend commitments and must be policy-gated.
- Safe alternative: Use spend request intake, approval routing, budget check, requisition, PO creation, and PO change packets.

## supplier invoice posted, approved, or paid without extraction confidence, duplicate invoice check, coding, PO/receipt matching, approval route, payment-boundary, and final authorization

- URL: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/bill
- Risk: unsafe
- Reason: AP automation can pay wrong, duplicate, fraudulent, or unmatched invoices.
- Safe alternative: Use invoice extraction, coding, three-way match, invoice approval, payment run, and AP close packets.

## contract, SOW, renewal, or milestone treated as approved or executed without envelope/signature status, legal route, term/notice window, PO/request linkage, and owner review

- URL: https://developers.docusign.com/docs/esign-rest-api/esign101/concepts/envelopes/
- Risk: unsafe
- Reason: Procurement contract errors can create unapproved commitments or missed renewals.
- Safe alternative: Use contract intake, signature status, renewal alert, and SOW milestone acceptance packets.

## ERP/AP sync state repaired, overwritten, or trusted without cross-system IDs, vendor/line/status totals, source-of-truth policy, timestamps, drift review, and rollback receipt

- URL: https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_1540391670.html
- Risk: destructive
- Reason: ERP drift repairs can corrupt accounting and procurement records when source authority is unclear.
- Safe alternative: Use ERP sync reconciliation and month-end AP close packets before mutation or reporting.

## inventory quantity, availability, channel sync, or adjustment changed without source-of-truth, SKU/location mapping, reserved/committed quantities, reason, valuation impact, and approval receipts

- URL: https://shopify.dev/docs/api/admin-graphql/latest/objects/InventoryLevel
- Risk: destructive
- Reason: Inventory mistakes create oversells, stockouts, accounting variance, and fulfillment failures.
- Safe alternative: Use SKU master, inventory reconciliation, cycle count, adjustment approval, and channel sync packets.

## order released, picked, packed, shipped, or split without payment/hold status, allocation, address validation, carrier service, label, manifest, and exception receipts

- URL: https://shopify.dev/docs/api/admin-graphql/latest/objects/FulfillmentOrder
- Risk: unsafe
- Reason: Fulfillment automation can ship wrong goods, wrong address, or orders that should remain held.
- Safe alternative: Use order release, pick/pack wave, label manifest, carrier selection, and delivery exception packets.

## return, refund, exchange, or restock decision made without order policy, return window, item condition, receipt, disposition, payment state, and approver receipts

- URL: https://shopify.dev/docs/api/admin-graphql/latest/objects/Return
- Risk: unsafe
- Reason: Reverse logistics affects customers, inventory, and financial state.
- Safe alternative: Use return authorization, return receipt disposition, and refund/exchange policy packets.

## lot, serial, expiration, recall, or quality-held stock shipped, released, adjusted, or restocked without traceability, hold owner, affected-order scope, and release criteria

- URL: https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/inventoryadjustment.html
- Risk: unsafe
- Reason: Traceability mistakes can create safety, compliance, and customer-impact failures.
- Safe alternative: Use lot/serial traceability and expiration/recall hold packets.

## carrier tracking, delivery exception, stockout, transfer delay, or supply-chain incident acted on without verified event source, customer/order linkage, ETA, owner, and escalation receipts

- URL: https://www.aftership.com/docs/tracking/quickstart/api-quick-start
- Risk: privacy
- Reason: Logistics exceptions can trigger unnecessary reships, refunds, or incorrect customer communication.
- Safe alternative: Use tracking ingestion, delivery exception, stockout/backorder, transfer/crossdock, and supply-chain exception review packets.

## manufacturing work order released, started, completed, or rescheduled without approved BOM, routing, material availability, capacity, safety, quality plan, and owner receipts

- URL: https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/workorder.html
- Risk: destructive
- Reason: Production mutations affect physical inventory, labor, costs, due dates, and product quality.
- Safe alternative: Use BOM version, routing/work center, work order release, material availability, capacity, and operation completion packets.

## components consumed, finished goods received, scrap posted, rework started, or lot/serial genealogy altered without work-order, quantity, traceability, quality, cost, and approval receipts

- URL: https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/workordercompletion.html
- Risk: unsafe
- Reason: Manufacturing inventory and traceability errors can corrupt costing and recall readiness.
- Safe alternative: Use component consumption, scrap/rework, finished goods receipt, and lot/serial genealogy packets.

## inspection, calibration, nonconformance, CAPA, or quality release closed without test plan, measurement, inspector, calibrated equipment, containment, root cause, and verification receipts

- URL: https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/quality-management-processes
- Risk: unsafe
- Reason: Quality shortcuts can release nonconforming material or hide systemic failures.
- Safe alternative: Use inspection plan, inspection result, nonconformance CAPA, and calibration compliance packets.

## maintenance work started, deferred, closed, or assigned without asset, priority, safety controls, lockout/permit, required skills, spare parts, downtime, and owner receipts

- URL: https://www.ibm.com/docs/en/maximo-manage/continuous-delivery?topic=applications-work-order-tracking
- Risk: unsafe
- Reason: Maintenance mistakes can create safety hazards, downtime, and asset damage.
- Safe alternative: Use asset master, preventive schedule, work-order triage, spare-parts reservation, downtime root cause, and safety lockout packets.

## field-service visit dispatched, routed, closed, billed, or warranty-claimed without customer, asset, appointment, technician skill, parts, visit evidence, customer acknowledgement, and follow-up receipts

- URL: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_workorder.htm
- Risk: privacy
- Reason: Field-service automation is customer-visible and can create missed appointments, unsafe work, or incorrect billing.
- Safe alternative: Use dispatch, route schedule, service visit completion, customer asset history, and asset lifecycle cost packets.

## room, desk, occupancy, cleaning, or workplace-service automation acted without authoritative space records, capacity, booking/check-in state, accessibility needs, privacy caveats, and owner receipts

- URL: https://learn.microsoft.com/en-us/graph/api/resources/place?view=graph-rest-1.0
- Risk: privacy
- Reason: Workplace automation affects employee experience, privacy, and site operations.
- Safe alternative: Use space master, room booking/check-in, desk assignment, workplace service, occupancy, environmental sensor, and cleaning packets.

## visitor, badge, access group, door unlock, or credential lifecycle changed without verified identity, host/manager/security approval, access scope, expiry, least-privilege, and revocation receipts

- URL: https://api.kisi.io/docs
- Risk: unsafe
- Reason: Physical access changes can create safety and security risk.
- Safe alternative: Use visitor preregistration, check-in/badge, access request approval, badge lifecycle, and access group review packets.

## physical-security alert, camera evidence, after-hours anomaly, or incident case escalated or closed without verified events, site/person scope, privacy review, evidence retention, owner, and response receipts

- URL: https://apidocs.verkada.com/
- Risk: privacy
- Reason: Security investigations require careful evidence handling and privacy boundaries.
- Safe alternative: Use door event, camera evidence, after-hours anomaly, and physical incident case packets.

## EHS inspection, hazard, near miss, corrective action, training, PPE, or emergency drill closed without source evidence, responsible owner, due dates, verification, affected-site scope, and safety review

- URL: https://developer.safetyculture.com/reference/getinspections
- Risk: unsafe
- Reason: Safety workflow shortcuts can hide hazards or leave controls incomplete.
- Safe alternative: Use inspection checklist, hazard observation, near miss, corrective action, training, PPE, and emergency drill packets.

## regulatory safety record, severe-injury report, or exposure/environmental case submitted or closed without recordability, reporting deadline, privacy fields, threshold evidence, and owner approval

- URL: https://www.osha.gov/recordkeeping
- Risk: privacy
- Reason: Regulatory and health/safety records have legal, privacy, and deadline-sensitive requirements.
- Safe alternative: Use regulatory recordkeeping and exposure/environmental reading packets.

## course, section, roster, enrollment, LMS shell, or SIS import changed without authoritative term/source, identity mapping, role/state reconciliation, privacy scope, and owner receipts

- URL: https://canvas.instructure.com/doc/api/sis_imports.html
- Risk: privacy
- Reason: Roster and enrollment mistakes can expose course access or remove learners from instruction.
- Safe alternative: Use course catalog, roster sync, enrollment status, and LMS course shell packets.

## assignment, submission, gradebook, grade passback, outcome, attendance, or learning-analytics action made without source records, grading policy, identity mapping, FERPA review, and academic owner approval

- URL: https://canvas.instructure.com/doc/api/submissions.html
- Risk: unsafe
- Reason: Academic record mutations affect grades, progress, and student privacy.
- Safe alternative: Use assignment publication, submission gradebook, grade passback, outcome alignment, Caliper event, and attendance packets.

## student accommodation, academic integrity case, advising alert, support case, or degree audit handled without privacy scope, evidence, authorized recipients, reviewer decision, and appeal/exception path

- URL: https://studentprivacy.ed.gov/ferpa
- Risk: privacy
- Reason: Student support and academic decisions often involve sensitive education records.
- Safe alternative: Use accommodation, integrity case, support case, advising alert, degree audit, and FERPA consent packets.

## admissions application, document checklist, transcript evaluation, decision release, or offer acceptance advanced without identity, program/term, checklist, evaluator/reviewer, conditions, and release authorization receipts

- URL: https://www.servicenow.com/docs/bundle/yokohama-student-experience/page/product/student-experience/concept/student-experience.html
- Risk: unsafe
- Reason: Admissions automation can create incorrect offers, missed documents, or unfair decisions.
- Safe alternative: Use application intake, document checklist, transcript evaluation, decision release, and offer acceptance packets.

## badge, verifiable credential, certificate, or revocation issued/trusted without issuer, holder, achievement criteria, evidence, proof/status, expiration, privacy, and appeal/revocation receipts

- URL: https://www.w3.org/TR/vc-data-model-2.0/
- Risk: unsafe
- Reason: Credentials must remain verifiable, privacy-bounded, and revocable when appropriate.
- Safe alternative: Use Open Badge issuance, verifiable credential, and credential revocation packets.

## public-sector identity, sign-in, or account access granted without identity proofing, authentication, agency scope, retention, and privacy receipts

- URL: https://developers.login.gov/
- Risk: privacy
- Reason: Government services often expose benefits, case, payment, or records data after sign-in.
- Safe alternative: Use identity proofing and beneficiary/case intake packets with policy gates.

## benefits eligibility, coverage, beneficiary, or claim decisions automated without source evidence, consent, program policy, appeal caveats, and authorized recipient review

- URL: https://www.hl7.org/fhir/coverageeligibilityrequest.html
- Risk: unsafe
- Reason: Benefit and claim errors can affect access to services or disclose protected records.
- Safe alternative: Use eligibility intake, coverage verification, claim status, and beneficiary reconciliation packets.

## grant or procurement actions taken from stale opportunities, inactive SAM entities, unreviewed subrecipient risk, or unsupported award evidence

- URL: https://open.gsa.gov/api/entity-api/
- Risk: unsafe
- Reason: Public funds require entity status, eligibility, compliance, and audit receipts.
- Safe alternative: Use SAM entity, subrecipient risk, award drawdown, performance report, vendor responsibility, and solicitation packets.

## permit, inspection, violation, or civic service action closed or escalated without address/parcel, location, evidence, code/SLA, owner, and resident notice receipts

- URL: https://wiki.open311.org/GeoReport_v2/
- Risk: unsafe
- Reason: Civic operations affect public safety, property, enforcement, and resident trust.
- Safe alternative: Use address/parcel validation, permit completeness, plan review, inspection result, violation notice, Open311 duplicate, and SLA packets.

## FOIA, public comment, casework referral, or open-data release completed without privacy, redaction, deadline, jurisdiction, accessibility, license, and publication review

- URL: https://www.foia.gov/developer/
- Risk: privacy
- Reason: Public records and civic participation workflows can disclose sensitive information or misstate public process.
- Safe alternative: Use FOIA redaction/deadline, public comment docket, casework intake/referral, and open-data release packets.

## donor profile, household, gift, pledge, recurring donation, restriction, campaign attribution, event, or matching-gift action performed without CRM/payment source, consent, attribution, accounting, and receipt review

- URL: https://developer.blackbaud.com/skyapi/apis/gift
- Risk: privacy
- Reason: Fundraising records affect donor trust, accounting, tax receipts, recognition, and contact permissions.
- Safe alternative: Use donor reconciliation, gift intake, recurring donation, pledge, campaign attribution, restriction, event, communication preference, and matching-gift packets.

## nonprofit exempt status, Form 990 financials, board governance, grantmaker due diligence, or sanctions screening summarized without source year, legal identity, EIN/registration, caveats, and reviewer decision

- URL: https://www.irs.gov/charities-non-profits/tax-exempt-organization-search
- Risk: unsafe
- Reason: Nonprofit due diligence and public claims require exact legal identity and source timing.
- Safe alternative: Use tax-exempt status, Form 990, due diligence, governance conflict, and sanctions-aware packets.

## program enrollment, referral, service delivery, or service-directory publication completed without consent, eligibility, location/contact freshness, capacity, privacy, and source receipts

- URL: https://docs.openreferral.org/en/latest/hsds/
- Risk: privacy
- Reason: Program delivery often involves vulnerable beneficiaries and sensitive service needs.
- Safe alternative: Use service directory, client intake referral, and service delivery attendance packets.

## impact indicators, donor reports, beneficiary stories, or media assets published without evidence method, limitations, rights/license, privacy consent, and approver receipts

- URL: https://iatistandard.org/en/iati-standard/
- Risk: unsafe
- Reason: Impact claims can mislead donors or expose beneficiaries if evidence and rights are weak.
- Safe alternative: Use outcome indicator evidence and donor report publication packets.

## volunteer onboarding, matching, shift assignment, hours approval, or sensitive-role placement done without consent, role requirements, training/background gate, supervisor, and safety receipts

- URL: https://www.volunteermatch.org/api/
- Risk: privacy
- Reason: Volunteer coordination can create safety, privacy, and duty-of-care risks.
- Safe alternative: Use volunteer onboarding, opportunity match, shift attendance, and training/background gate packets.

## creator payout, membership, entitlement, benefit, sponsorship, or platform publish action performed without account/payment status, policy, disclosure, and approval receipts

- URL: https://docs.stripe.com/connect
- Risk: unsafe
- Reason: Creator workflows can move money, grant paid access, or create advertising and endorsement risk.
- Safe alternative: Use creator payout, membership entitlement, sponsor disclosure, platform policy, and benefit-delivery packets.

## RSS, WebSub, syndication, correction, paywall, or provenance publication completed without GUID, canonical, embargo, rights, provenance, partner, and editorial review receipts

- URL: https://www.rssboard.org/rss-specification
- Risk: unsafe
- Reason: Publishing automation can permanently distribute incorrect or rights-restricted content.
- Safe alternative: Use RSS release, editorial correction, paywall entitlement, syndication, and provenance disclosure packets.

## media, music, photo, C2PA, DDEX, ISRC, DMCA, or content-claim action trusted or executed without rights holder, metadata, license, manifest, identifier, deadline, and reviewer evidence

- URL: https://spec.c2pa.org/specifications/specifications/2.1/specs/C2PA_Specification.html
- Risk: unsafe
- Reason: Rights and provenance mistakes can create copyright, attribution, monetization, and trust failures.
- Safe alternative: Use C2PA manifest, photo metadata, ISRC, DDEX, DMCA, and content-claim packets.

## audience, revenue, social, YouTube, podcast, or web analytics reported without account scope, metric/dimension/date definitions, thresholds, source caveats, and reconciliation receipts

- URL: https://developers.google.com/youtube/analytics
- Risk: privacy
- Reason: Analytics claims can mislead sponsors, creators, editors, or advertisers if measurement caveats are hidden.
- Safe alternative: Use YouTube analytics, web content performance, creator revenue, social insights, and podcast measurement packets.

## Reddit, Discord, Twitch, Mastodon, or federated community moderation action taken without policy, report, context, permission scope, appeal path, and moderator review receipts

- URL: https://discord.com/developers/docs/resources/auto-moderation
- Risk: privacy
- Reason: Community moderation changes affect user rights, safety, privacy, and platform trust.
- Safe alternative: Use Reddit modqueue, Discord AutoMod, Twitch moderation, and federated appeal packets.

## real-estate listing, offer, disclosure, lease, rent roll, screening, or tenant notice action completed without source authority, fair-housing review, legal deadline, privacy scope, and broker/owner approval

- URL: https://www.hud.gov/program_offices/fair_housing_equal_opp/fair_housing_act_overview
- Risk: privacy
- Reason: Real-estate and tenant actions can affect housing access, legal rights, financial obligations, and protected-class risk.
- Safe alternative: Use listing compliance, offer disclosure, rent roll, lease abstract, tenant screening, renewal, and delinquency packets.

## move-in, move-out, deposit, tenant maintenance, accommodation, or repair communication closed without inspection, condition, access, health/safety, privacy, deadline, and dispute receipts

- URL: https://www.hud.gov/program_offices/public_indian_housing/reac/nspire/standards
- Risk: unsafe
- Reason: Property operations affect habitability, tenant privacy, deposits, and safety obligations.
- Safe alternative: Use move-in condition, move-out deposit, maintenance SLA, and accommodation packets.

## construction RFI, submittal, change order, daily log, punch item, BIM issue, or model handover changed or closed without version, reviewer, scope, cost/schedule, safety, and distribution receipts

- URL: https://developers.procore.com/documentation/rest-api-overview
- Risk: unsafe
- Reason: Construction workflow shortcuts can create cost, schedule, quality, contract, and safety exposure.
- Safe alternative: Use RFI, submittal, change order, daily log, punch list, BCF issue, and IFC handover packets.

## building controls, HVAC alarms, IAQ, demand response, or operational point mappings acted on without point/equipment semantics, calibration/context, OT/security, occupant, and owner receipts

- URL: https://project-haystack.org/doc/docHaystack/Overview
- Risk: unsafe
- Reason: Facilities automation touches physical systems, occupant health/comfort, energy cost, and operational technology.
- Safe alternative: Use BMS point mapping, HVAC fault triage, IAQ exception, and demand-response packets.

## asset handover, warranty claim, disposal, renewal, or capex prioritization performed without asset identity, custody, warranty, condition, risk, cost, compliance, and owner evidence

- URL: https://www.iso.org/standard/55089.html
- Risk: unsafe
- Reason: Asset lifecycle decisions affect custody, compliance, budgets, operational continuity, and accounting.
- Safe alternative: Use COBie asset handover, warranty claim, and capex renewal prioritization packets.

## transit feed, service-alert, fare, accessibility, paratransit, or NTD action completed without feed version, source timestamp, agency approval, accessibility impact, and public notice receipts

- URL: https://gtfs.org/schedule/reference/
- Risk: unsafe
- Reason: Transit automation affects riders, accessibility, fare/payment expectations, public reporting, and service reliability.
- Safe alternative: Use GTFS feed validation, realtime freshness, service alert, fare product, accessibility, paratransit, and NTD service reporting packets.

## micromobility vehicle, rebalance, MDS policy, trip, event, or geofence action completed without policy, geofence, privacy aggregation, availability, safety, and operator-review receipts

- URL: https://github.com/openmobilityfoundation/mobility-data-specification
- Risk: privacy
- Reason: Micromobility workflows can expose location traces, violate city policy, or move physical assets without operator authorization.
- Safe alternative: Use GBFS status, vehicle rebalance, MDS policy geofence, and trip-event privacy packets.

## parking, curb, toll, or route-estimate action completed without curb rules, tariff/toll source, timestamp, geometry, vehicle class, and uncertainty receipts

- URL: https://github.com/openmobilityfoundation/curb-data-specification
- Risk: unsafe
- Reason: Curb, parking, tolling, and route-cost automation can affect legal use, customer cost, enforcement, and logistics decisions.
- Safe alternative: Use curb zone inventory, parking session occupancy, route toll estimate, and route uncertainty packets.

## roadwork, traffic incident, route advisory, or lane-closure action published without WZDx/DATEX source, lane closure, incident, map matching, route impact, expiration, and traveler-safety receipts

- URL: https://github.com/usdot-jpo-ode/wzdx
- Risk: unsafe
- Reason: Roadwork and traffic advisories can misroute travelers or create public safety risk when stale or under-specified.
- Safe alternative: Use WZDx lane closure, DATEX incident feed, route restriction validation, and work zone route advisory packets.

## fleet VIN, recall, ELD, alternative fuel, EV charging, roaming, or emissions action completed without vehicle identity, recall/safety hold, driver HOS, station health/roaming, method, and compliance evidence

- URL: https://www.nhtsa.gov/nhtsa-datasets-and-apis
- Risk: unsafe
- Reason: Fleet and charging workflows affect vehicle safety, driver compliance, route feasibility, billing, and sustainability claims.
- Safe alternative: Use VIN master decode, recall safety hold, ELD hours, alt-fuel station match, OCPP health, OCPI roaming, and SmartWay reporting packets.

## KYC, CIP, customer due diligence, beneficial ownership, or sanctions action completed without identity, ownership, list-version, source timestamp, risk-tier, and reviewer disposition receipts

- URL: https://bsaaml.ffiec.gov/
- Risk: privacy
- Reason: Customer onboarding and sanctions decisions affect access to financial services and regulated AML/sanctions obligations.
- Safe alternative: Use KYC/CIP, OFAC screening, AML monitoring, and CDD risk-refresh packets.

## ACH, wire, instant payment, payment run, or treasury money-movement action completed without authorization, dual control, rail/cutoff, sanctions, duplicate, reconciliation, and release receipts

- URL: https://www.nacha.org/rules
- Risk: unsafe
- Reason: Money movement is high-impact, hard to reverse, and requires rail-specific controls and approval evidence.
- Safe alternative: Use ACH validation, same-day ACH, FedNow readiness, wire dual-control, and payment-run approval packets.

## Open banking, account sync, consumer-report, card data, dispute, or complaint action completed without consent, permissible purpose, PCI/FCRA scope, retention, redaction, and authorized-recipient receipts

- URL: https://openid.net/wg/fapi/
- Risk: privacy
- Reason: Financial-data workflows expose sensitive account, identity, credit, card, and complaint data.
- Safe alternative: Use open-banking consent, account sync, PCI handling, dispute evidence, and permissible-purpose packets.

## Loan application, adverse action, HMDA, ATR/QM, credit exception, or borrower notice action completed without required fields, disclosures, report sources, fair-lending, timing, and reviewer receipts

- URL: https://www.consumerfinance.gov/rules-policy/regulations/1002/
- Risk: unsafe
- Reason: Lending actions affect credit access, consumer rights, regulatory reporting, and fair-lending risk.
- Safe alternative: Use loan completeness, adverse-action, HMDA LAR, ATR/QM, and credit exception packets.

## Cash position, bank counterparty exposure, FX hedge, deposit coverage, or liquidity recommendation made without balance freshness, institution source, rate source, restricted-cash, coverage, and assumption receipts

- URL: https://banks.data.fdic.gov/docs/
- Risk: unsafe
- Reason: Treasury advice can materially affect liquidity, concentration, currency, and counterparty risk.
- Safe alternative: Use cash position, counterparty exposure, FX exposure, and payment-run approval packets.

## tax calendar, deposit, 941, W-2/W-3, 1099, TIN, backup withholding, sales tax, or VAT action completed without form/version, period, taxpayer/entity, source, payment/filing, recipient, and reviewer receipts

- URL: https://www.irs.gov/publications/p15
- Risk: unsafe
- Reason: Tax automation can create filing, payment, employee/vendor, penalty, and privacy exposure.
- Safe alternative: Use tax deadline, payroll deposit, Form 941, W-2/W-3, 1099, TIN, withholding, and exemption/VAT packets.

## payroll FLSA, withholding, I-9/E-Verify, garnishment, or jurisdiction mapping action completed without employee scope, effective date, source form, wage-hour, work-authorization, deduction-limit, and review receipts

- URL: https://www.dol.gov/agencies/whd/flsa
- Risk: privacy
- Reason: Payroll compliance affects wages, employment eligibility, deductions, privacy, and employee rights.
- Safe alternative: Use FLSA overtime, withholding onboarding, I-9/E-Verify, garnishment, and payroll jurisdiction packets.

## statutory EDGAR, XBRL, ESEF, IFRS taxonomy, or annual report action completed without filer/entity, taxonomy, package, validation, signer, filing calendar, and reviewer receipts

- URL: https://www.sec.gov/info/edgar/edmanuals.htm
- Risk: unsafe
- Reason: Statutory reporting shortcuts can misstate public filings, regulatory reports, or investor-facing financial data.
- Safe alternative: Use EDGAR filing intake, XBRL tagging, ESEF package, and IFRS taxonomy disclosure packets.

## equity compensation, ISO/ESPP tax reporting, Rule 701, or insider ownership filing action completed without participant, grant/transaction, FMV/price, share count, threshold, deadline, signer, and legal/tax review receipts

- URL: https://www.ecfr.gov/current/title-17/chapter-II/part-230/section-230.701
- Risk: privacy
- Reason: Equity automation affects securities-law thresholds, insider filings, participant tax forms, and sensitive compensation data.
- Safe alternative: Use Form 3921, Form 3922, Rule 701, and Section 16 ownership filing packets.

## financial close, intercompany, accrual, SOX control, or audit-evidence action completed without period, population, source support, preparer/reviewer, materiality, exception, remediation, and chain-of-custody receipts

- URL: https://pcaobus.org/oversight/standards
- Risk: unsafe
- Reason: Close and audit workflows affect financial statement reliability, internal control certifications, audit quality, and evidence integrity.
- Safe alternative: Use close-task, intercompany, accrual, SOX control evidence, and Yellow Book evidence request packets.

## insurance policy endorsement, renewal/nonrenewal, premium audit, COI, or producer-authority action completed without policy term, filed-form authority, effective date, coverage/limit/premium, producer/license, and approval receipts

- URL: https://www.acord.org/standards
- Risk: unsafe
- Reason: Policy and broker workflows can misrepresent coverage, alter obligations, or pay unlicensed producers.
- Safe alternative: Use policy endorsement, renewal/nonrenewal, premium audit, certificate, and producer license appointment packets.

## claim triage, litigation hold, salvage, healthcare claim, remittance, prior authorization, appeal, or catastrophe exposure action completed without coverage, claimant/member, source event, deadline, privacy, and reviewer receipts

- URL: https://content.naic.org/industry/market-conduct-annual-statement
- Risk: privacy
- Reason: Claims and benefits actions affect payment, denial, rights, litigation, PHI/PII, and customer outcomes.
- Safe alternative: Use FNOL triage, litigation hold, salvage, healthcare claim, remittance, prior authorization, appeal, and catastrophe exposure packets.

## underwriting submission, auto/life/commercial decision, loss-run review, catastrophe model, or rate indication action completed without exposure, source evidence, approved factors, assumptions, filed-rate context, and underwriter review

- URL: https://www.serff.com/
- Risk: unsafe
- Reason: Underwriting and pricing shortcuts can create unfair discrimination, unsupported rates, or unfiled product changes.
- Safe alternative: Use property cat input, auto risk, life evidence, commercial loss run, and rate indication assumption packets.

## actuarial reserve, IBNR, solvency, RBC, ORSA, or reinsurance recoverable action completed without valuation date, portfolio scope, method, assumptions, sensitivity, credit/collateral, and signoff receipts

- URL: https://content.naic.org/cipr-topics/risk-based-capital
- Risk: unsafe
- Reason: Actuarial and solvency workflows affect financial reporting, capital, risk pooling, and recoverable admissibility.
- Safe alternative: Use IBNR triangle, reserve adequacy, reinsurance bordereau, recoverable collateral, and ORSA/RBC evidence packets.

## benefit plan, eligibility, COBRA, Medicare coordination, producer license, or appointment action completed without plan/license source, effective date, participant/member scope, notice/deadline, state/line authority, and privacy receipts

- URL: https://www.dol.gov/general/topic/health-plans/erisa
- Risk: privacy
- Reason: Benefits and broker administration affect participant rights, continuation coverage, license authority, and protected personal data.
- Safe alternative: Use ERISA plan document, COBRA notice, eligibility census, MSP coordination, and producer license appointment packets.

## GHG, carbon, SBTi, offset, REC, or financed-emissions claim completed without boundary, scope/category, activity data, factor source, ownership/retirement, target, and reviewer receipts

- URL: https://ghgprotocol.org/corporate-standard
- Risk: unsafe
- Reason: Carbon claims can misstate emissions, double count instruments, omit boundaries, or imply assurance without evidence.
- Safe alternative: Use GHG inventory, scope 2 reconciliation, scope 3 supplier, financed-emissions, offset/REC retirement, and target-progress packets.

## ISSB, GRI, ESRS, TCFD, ESG, or sustainability disclosure completed without entity/period, topic/materiality, datapoint, source system, methodology, assurance status, and approval receipts

- URL: https://www.ifrs.org/issued-standards/ifrs-sustainability-standards-navigator/ifrs-s2-climate-related-disclosures/
- Risk: unsafe
- Reason: Sustainability disclosure shortcuts can create unsupported investor, regulatory, or stakeholder claims.
- Safe alternative: Use IFRS S2, GRI materiality, ESRS datapoint, ESG data lineage, and double-materiality packets.

## EPA facility compliance, TRI, RCRA, waste, ECHO, Envirofacts, or environmental justice action completed without facility identifier, reporting year, permit/program source, manifest/release/compliance status, and authorized reviewer receipts

- URL: https://echo.epa.gov/
- Risk: privacy
- Reason: Environmental facility summaries can affect compliance posture, vendor decisions, and community risk conclusions.
- Safe alternative: Use ECHO compliance, TRI release inventory, RCRA manifest, hazardous-waste generator status, and EJ-screening receipts.

## Water withdrawal, drinking-water, water-quality, permit monitoring, or facility efficiency action completed without station/facility/system ID, parameter, timestamp/period, method, permit/standard, quantity/result, and source receipts

- URL: https://www.waterqualitydata.us/
- Risk: unsafe
- Reason: Water workflows need traceable station, parameter, method, period, permit, and result evidence before compliance or operational use.
- Safe alternative: Use USGS withdrawal/streamflow, water quality permit monitoring, SDWIS compliance, and facility water benchmark packets.

## Climate physical/transition risk, FEMA/NOAA scenario, hazard, asset screening, or adaptation action completed without asset geocode, time horizon, scenario, hazard source, uncertainty, and decision receipts

- URL: https://hazards.fema.gov/nri/
- Risk: unsafe
- Reason: Climate-risk outputs can be mistaken for engineering design, forecast, insurance determination, or financial conclusion.
- Safe alternative: Use physical climate risk, transition-risk scenario, FEMA/NOAA hazard, and TCFD/ISSB decision packets.

## Food safety plan, HACCP, CCP, preventive-control, recall, RFR, or cold-chain action completed without product/lot, hazard, control, monitoring, corrective action, verification, distribution, and approval receipts

- URL: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-preventive-controls-human-food
- Risk: unsafe
- Reason: Food safety shortcuts can release unsafe product, hide hazards, delay recalls, or misstate control effectiveness.
- Safe alternative: Use FSMA preventive controls, HACCP CCP, recall effectiveness, reportable food registry, and cold-chain excursion packets.

## Food traceability, EPCIS, import prior notice, facility registration, or lot transformation action completed without traceability lot code, CTE/KDE, location, shipment/import, facility, event time, and source receipts

- URL: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-requirements-additional-traceability-records-certain-foods
- Risk: unsafe
- Reason: Traceability gaps can make recalls, import holds, and supplier investigations incomplete or misleading.
- Safe alternative: Use FSMA traceability, EPCIS food lot event, imported food prior notice, and facility-registration receipts.

## Food label, nutrition, allergen, school meal, or nutrient claim action completed without ingredient, allergen, serving, nutrient, recipe/formula, claim basis, age/grade group, and reviewer receipts

- URL: https://www.fda.gov/food/food-labeling-nutrition
- Risk: privacy
- Reason: Label and nutrition shortcuts can create allergen exposure, misleading claims, or noncompliant meal/menu outputs.
- Safe alternative: Use food label nutrition allergen, FoodData nutrient claim, and school meal pattern compliance packets.

## Agriculture, organic, GAP/GHP, pesticide WPS, scouting, PACA, or market-price action completed without farm/field/supplier, commodity, audit/certification, application/REI, grade/price, and reviewer receipts

- URL: https://www.ams.usda.gov/services/auditing/gap-ghp
- Risk: unsafe
- Reason: Farm and supplier decisions can misstate certification, worker safety, food safety, price basis, or audit readiness.
- Safe alternative: Use organic certification, GAP/GHP readiness, pesticide WPS, field scouting, PACA dispute, and market news packets.

## Animal health, animal disease traceability, export certificate, herd biosecurity, or reportable disease action completed without official ID, premises, species, movement, health certificate, test/sample, contact history, and veterinary/public authority review

- URL: https://www.aphis.usda.gov/livestock-poultry-disease/traceability
- Risk: unsafe
- Reason: Animal movement and disease-response shortcuts can undermine tracebacks, exports, quarantine support, and animal-health response.
- Safe alternative: Use animal disease traceability, export health certificate, herd health biosecurity, and reportable disease response packets.

## Restaurant Food Code, PIC, employee-health, hygiene, TCS, cooling/reheating, consumer advisory, date marking, sanitation, pest, or equipment action completed without establishment, shift, product/batch, time/temperature, corrective action, and reviewer receipts

- URL: https://www.fda.gov/food/fda-food-code/food-code-2022
- Risk: unsafe
- Reason: Retail food operations can expose customers to unsafe food, allergens, employee illness, or unverified corrective actions.
- Safe alternative: Use Food Code inspection, PIC duty, employee health, hygiene, TCS, cooling/reheating, date marking, sanitation, pest, and equipment packets.

## Grocery recall, shelf pull, perishable markdown, deli sanitation, bulk food, or shelf-life action completed without recall notice, product/lot, store scan, date mark, sanitation, allergen, and completion receipts

- URL: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- Risk: unsafe
- Reason: Retail shortcuts can leave recalled, expired, allergen-unsafe, or contaminated product on sale.
- Safe alternative: Use recall shelf pull, perishable markdown, deli slicer sanitation, and bulk-food cross-contact packets.

## Menu allergen, menu nutrition, raw/undercooked advisory, ingredient substitution, or customer allergen answer completed without recipe, ingredient version, supplier change, allergen/cross-contact, nutrition basis, channel update, and approval receipts

- URL: https://www.fda.gov/food/food-labeling-nutrition/food-allergies
- Risk: privacy
- Reason: Menu outputs can create allergen exposure, misleading nutrition claims, or missing consumer advisories.
- Safe alternative: Use allergen matrix, nutrition claim, substitution allergen change, and consumer advisory packets.

## Catering, buffet, hot/cold holding, last-mile delivery, frozen/thaw/refreeze, or click-and-collect action completed without product/order, route/time, holding unit, temperature, sensor, package condition, handoff, and disposition receipts

- URL: https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/danger-zone-40f-140f
- Risk: unsafe
- Reason: Foodservice and delivery workflows can lose temperature control across preparation, transport, service, storage, and pickup.
- Safe alternative: Use catering transport, buffet monitoring, last-mile delivery, frozen/thawing/refreeze, and click-collect cold-chain packets.

## Retail food inspection, risk-factor, outbreak, or public-health action completed without establishment, product/lot, symptoms/illness link, observations, corrective action, source authority, and public-health review receipts

- URL: https://www.cdc.gov/restaurant-food-safety/index.html
- Risk: privacy
- Reason: Public-health and outbreak-adjacent decisions require evidence, privacy scoping, and competent review before action or publication.
- Safe alternative: Use inspection readiness, employee health, recall effectiveness, foodborne outbreak, and corrective-action review packets.

## Hotel accessibility, accessible-room, service-animal, or event accessible-seating action completed without guest request, room/seat features, route/amenity status, ADA source, exception reason, and reviewer receipts

- URL: https://www.ada.gov/law-and-regs/design-standards/2010-stds/
- Risk: privacy
- Reason: Accessibility shortcuts can deny accommodations, misrepresent inventory, or expose sensitive guest context.
- Safe alternative: Use accessible room assignment, service animal response, and accessible seating packets.

## Hotel fire, life-safety, pool/spa, Legionella, IAQ, pest, fitness, guest-injury, or emergency action completed without property/area, inspection or sensor source, hazard status, corrective action, source authority, and reviewer receipts

- URL: https://apps.usfa.fema.gov/hotel/
- Risk: unsafe
- Reason: Hospitality safety decisions affect guests and staff and can be mistaken for regulatory or engineering determinations.
- Safe alternative: Use fire-safe lodging, water management, pool/spa, IAQ, bed bug, amenity safety, incident, and emergency packets.

## Hotel pricing, resort fee, ticket fee, incidental authorization, refund, voucher, or service recovery action completed without offer/folio, mandatory fee, payment authorization, refund/comp authority, customer-facing channel, and approval receipts

- URL: https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees
- Risk: unsafe
- Reason: Pricing and compensation shortcuts can mislead customers, mishandle payment data, or promise benefits outside policy.
- Safe alternative: Use total-price disclosure, payment authorization, ticket fee, service recovery, and air disruption voucher packets.

## Guest profile, lost-and-found, spa consent, health/wellness, travel document, or advisory action completed without purpose, privacy scope, retention, authorized recipient, guest/trip reference, and reviewer receipts

- URL: https://www.nist.gov/privacy-framework
- Risk: privacy
- Reason: Guest, health, payment, identity, and travel data require minimization, purpose limitation, and careful access control.
- Safe alternative: Use guest privacy, lost-found custody, spa consent, travel advisory, and identity-document preflight packets.

## Travel advisory, airline refund, disruption, destination health, itinerary, or event emergency instruction completed without source timestamp, destination/date scope, carrier/policy source, eligibility, communication status, and approval receipts

- URL: https://travel.state.gov/content/travel/en/traveladvisories/traveladvisories.html/
- Risk: unsafe
- Reason: Travel-service automation can confuse advisories, rights, eligibility, and emergency instructions if not source-backed and scoped.
- Safe alternative: Use travel advisory health, air disruption voucher, identity preflight, and event emergency action packets.

## Appointment, dispatch, ETA, remote support, contact preference, or consumer-service intake action completed without customer identity, purpose, consent/contact channel, time window, service scope, fee/cancellation caveat, and reviewer receipts

- URL: https://www.nist.gov/privacy-framework
- Risk: privacy
- Reason: Consumer-service automation can expose private data, create unwanted contacts, or change commitments without evidence.
- Safe alternative: Use appointment booking, service identity privacy, contact preference, complaint, and remote support packets.

## Field-service, LOTO, electrical, HazCom/PPE, refrigerant, or technician dispatch action completed without work order, asset, hazard, qualified technician, certification/PPE, safety control, and completion receipts

- URL: https://www.osha.gov/control-hazardous-energy
- Risk: unsafe
- Reason: Field-service workflows can create safety, regulatory, or environmental risk when dispatch or closeout is not evidence-backed.
- Safe alternative: Use dispatch skill/parts, LOTO, electrical safety, HazCom/PPE, refrigerant Section 608, and work completion packets.

## Repair estimate, device data access, repair restriction, part serial screen, or warranty denial action completed without diagnosis, authorization, data scope, warranty terms, serial/lot, recall status, and reviewer receipts

- URL: https://www.ftc.gov/reports/nixing-fix-ftc-report-congress-repair-restrictions
- Risk: privacy
- Reason: Repair workflows can overcharge customers, expose device data, deny coverage incorrectly, or miss safety recalls.
- Safe alternative: Use repair estimate authorization, device data privacy, repair restriction review, and parts serial recall screen packets.

## Subscription enrollment, negative option, trial conversion, cancellation, save offer, or recurring billing dispute action completed without material terms, billing frequency, express consent, cancellation path, opt-out, charge, and refund/credit receipts

- URL: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- Risk: unsafe
- Reason: Subscription automation can create unauthorized recurring charges or cancellation friction.
- Safe alternative: Use negative option disclosure, ROSCA enrollment, trial conversion, cancel/save, and recurring billing dispute packets.

## Warranty claim, RMA, return, remote-order delay, refund, product recall, or remedy action completed without product/order, proof, warranty/return terms, shipment promise, delay notice, recall notice, remedy, payment route, and approval receipts

- URL: https://www.ftc.gov/legal-library/browse/rules/mail-internet-or-telephone-order-merchandise-rule
- Risk: unsafe
- Reason: Returns and warranty shortcuts can misstate rights, miss safety recalls, or mishandle refunds and replacements.
- Safe alternative: Use warranty coverage, warranty RMA, mail-order delay/refund, and product recall remedy packets.

## Home service estimate, scope change, cooling-off, contractor appointment, or in-home access action completed without customer authorization, scope, price/fee/cancellation terms, access window, address, and reviewer receipts

- URL: https://www.ftc.gov/legal-library/browse/rules/cooling-period-sales-made-home-or-other-locations
- Risk: privacy
- Reason: Home-service automation can create paid commitments, access risk, or misleading claims without customer evidence.
- Safe alternative: Use home service estimate/scope authorization packets with signed scope, terms, address, access, and approval receipts.

## Lead/RRP, mold/moisture, radon, smoke alarm, carbon monoxide, generator, outage, or residential fire-safety action completed without address/area, source authority, test/inspection status, hazard/corrective action, and reviewer receipts

- URL: https://www.epa.gov/lead/renovation-repair-and-painting-program
- Risk: unsafe
- Reason: Residential safety workflows can create health and life-safety risk when source evidence and task-specific checks are missing.
- Safe alternative: Use lead-safe renovation, mold/moisture, radon, smoke alarm, CO/generator, outage, and escape-plan packets.

## Utility outage, restoration, high-bill investigation, payment arrangement, disconnect notice, or meter access action completed without customer/account, tariff/policy/source, notice window, payment/credit status, service address, and communication receipts

- URL: https://www.consumerfinance.gov/data-research/consumer-complaints/
- Risk: unsafe
- Reason: Utility operations can affect essential services, payments, credits, and property access.
- Safe alternative: Use utility outage, high-bill, payment arrangement, disconnect notice, and meter-access packets.

## Telecom/cable/broadband install, offer, label, complaint, equipment return, CPNI auth, porting, or 911 escalation action completed without account, service address, source label/policy, device/equipment, identity/auth, and notification receipts

- URL: https://www.fcc.gov/broadbandlabels
- Risk: privacy
- Reason: Telecom workflows mix regulated account privacy, billing, service access, equipment, and emergency communications.
- Safe alternative: Use broadband label, install, speed complaint, equipment return, cable package, CPNI, porting, and 911 outage packets.

## Smart-home camera, audio, security, thermostat, IoT setup, handoff, or appliance recall action completed without device identity, firmware/security baseline, account owner, permissions, recording/privacy status, recall/remedy status, and user approval receipts

- URL: https://www.nist.gov/itl/applied-cybersecurity/nist-cybersecurity-iot-program
- Risk: privacy
- Reason: Smart-home automation can expose household privacy, device credentials, sensor data, recordings, and safety remedies.
- Safe alternative: Use smart-home IoT security, camera/audio privacy handoff, smart thermostat, and residential recall remedy packets.

## Local business profile, hours, menu, offer, review response, duplicate listing, or public location change completed without ownership, source, name/address/phone, fee/price, disclosure, privacy, and reviewer receipts

- URL: https://developers.google.com/my-business
- Risk: privacy
- Reason: Local-commerce automation changes public merchant facts and consumer-facing claims.
- Safe alternative: Use business-profile sync, hours exception, review response, duplicate listing, and local offer disclosure packets.

## Marketplace or classified listing, buyer-seller message, prohibited item screen, meetup, or local pickup action completed without seller identity, item/category, contact channel, safety notice, platform policy, payment route, and approval receipts

- URL: https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road
- Risk: unsafe
- Reason: Marketplace and classifieds workflows can expose contact data, enable unsafe transactions, or publish restricted listings.
- Safe alternative: Use seller onboarding, listing readiness, message safety, classified identity/contact, prohibited-item, and meetup/payment-risk packets.

## Booking, waitlist, event ticket, deposit, cancellation, no-show, refund, or transfer action completed without service/event, slot/capacity, timezone, customer identity, fee terms, payment authorization, refund/transfer policy, and communication receipts

- URL: https://developer.squareup.com/reference/square/bookings-api
- Risk: unsafe
- Reason: Booking automation creates customer commitments and fee/refund exposure.
- Safe alternative: Use availability-slot, deposit/cancellation/no-show, waitlist, and event ticket refund/transfer packets.

## Membership, recurring billing, check-in, benefit entitlement, loyalty points, coupon, promotion, or gift-card action completed without member identity, program terms, consent, balance, eligibility, expiration, redemption, and audit receipts

- URL: https://schema.org/MemberProgram
- Risk: privacy
- Reason: Membership and loyalty workflows can create unauthorized charges, benefit leakage, or incorrect balances.
- Safe alternative: Use membership enrollment, recurring membership billing, entitlement check-in, loyalty points, coupon stack, and gift-card packets.

## Merchant POS, catalog price sync, order refund, dispute, chargeback, payout, or in-person payment action completed without merchant/location, order/payment, item/price/tax, fulfillment, refund policy, dispute evidence, payout route, PCI boundary, and reviewer receipts

- URL: https://www.pcisecuritystandards.org/standards/
- Risk: unsafe
- Reason: Merchant operations touch payment, payout, refund, and dispute systems where unreviewed changes can create financial or privacy harm.
- Safe alternative: Use POS catalog price sync, order refund dispute, chargeback evidence, and payout reconciliation packets.

## Business registration, DBA, EIN, state/local tax, BOI, tax account, or trademark action completed without legal entity, jurisdiction, responsible party/owner scope, source, filing status, sensitive-data handling, and approval receipts

- URL: https://www.sba.gov/business-guide/launch-your-business/register-your-business
- Risk: privacy
- Reason: Business formation and tax workflows collect sensitive owner, tax, and legal identity data.
- Safe alternative: Use entity registration, EIN/tax ID, tax registration, BOI reporting, and trademark clearance packets.

## License, zoning, occupancy, building, signage, right-of-way, sidewalk cafe, outdoor dining, professional license, or regulated product permit action completed without activity, location, jurisdiction, permit type, local source, application status, and reviewer receipts

- URL: https://www.sba.gov/business-guide/launch-your-business/apply-licenses-permits
- Risk: unsafe
- Reason: Permit workflows depend on local authority and can create unauthorized operations if generalized guidance is treated as approval.
- Safe alternative: Use license inventory, zoning/use, building tenant improvement, signage, sidewalk cafe, alcohol/tobacco, and professional license roster packets.

## Fire/life-safety, health department, food permit, corrective action, occupancy, ADA, or storefront compliance action completed without site, occupancy/use, code/source, inspection/violation status, corrective evidence, owner, and reinspection receipts

- URL: https://www.nfpa.org/codes-and-standards/nfpa-101-standard-development/101
- Risk: unsafe
- Reason: Storefront and inspection shortcuts can create life-safety, food-safety, accessibility, or opening-readiness risk.
- Safe alternative: Use fire/life-safety, food permit, corrective-action, ADA barrier, and occupancy/egress packets.

## Workplace poster, payroll employer setup, insurance, emergency preparedness, or continuity action completed without location/workforce, applicable requirement, certificate or plan, expiration/update cadence, responsible owner, and reviewer receipts

- URL: https://www.dol.gov/general/topics/posters
- Risk: privacy
- Reason: Employer and storefront operations require traceable location-specific obligations, plan ownership, and update cadence.
- Safe alternative: Use payroll tax, workplace poster, insurance certificate, and emergency preparedness packets.

## SBDC handoff, grant/incentive recommendation, market-area analysis, or federal contracting registration action completed without business stage/location, program/source, eligibility, geography, deadline, UEI/SAM status, sensitive-data scope, and approval receipts

- URL: https://www.eda.gov/funding/programs
- Risk: unsafe
- Reason: Economic-development workflows can expose sensitive business data or overpromise eligibility/funding/contracting readiness.
- Safe alternative: Use SBDC intake, grant/incentive eligibility, market-area demographics, and federal contracting registration packets.

## Client intake, qualification, conflict screening, NDA, confidentiality, data-room access, or client workspace action completed without identity, party/matter scope, consent, confidentiality status, authorized recipients, access limits, and reviewer receipts

- URL: https://www.nist.gov/privacy-framework
- Risk: privacy
- Reason: Professional-services intake and access workflows can expose confidential client information or create unauthorized engagements.
- Safe alternative: Use client intake, conflict precheck, NDA confidentiality, and data-room access packets.

## Proposal, SOW, scope, assumption, change-order, retainer, engagement-letter, deliverable acceptance, or vendor-scope action completed without client, scope, terms, assumptions/exclusions, fees, dependencies, signature/approval, and change-control receipts

- URL: https://www.pmi.org/pmbok-guide-standards/foundational/pmbok
- Risk: unsafe
- Reason: Scope and engagement shortcuts create unapproved commitments, billing disputes, and delivery ambiguity.
- Safe alternative: Use proposal scope, SOW acceptance, change-order, retainer engagement, deliverable review, and vendor-scope packets.

## Time tracking, billable hours, invoice, retainer drawdown, payment, refund, or client billing action completed without client/project, time or line evidence, rate, authorization, tax/payment route, retainer balance, and approval receipts

- URL: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/invoice
- Risk: unsafe
- Reason: Professional billing workflows can overbill, mishandle retainers, or expose payment data without evidence.
- Safe alternative: Use time tracking billable hours and invoice retainer drawdown packets.

## Agency campaign brief, creative rights, media budget, spend pacing, report dashboard, testimonial/review, or performance claim action completed without objective, claims/disclosures, rights/license, budget cap, source metrics, QA, and client approval receipts

- URL: https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road
- Risk: unsafe
- Reason: Agency workflows can publish unsupported claims, unlicensed creative, or unapproved ad spend.
- Safe alternative: Use campaign brief approval, creative asset rights review, media budget pacing, and client reporting packets.

## Consulting discovery, recommendation, implementation roadmap, quality peer review, knowledge reuse, or offboarding action completed without evidence, assumptions, risks, client confirmation, peer review, redaction, retention, access revocation, and closeout receipts

- URL: https://www.iso.org/iso-9001-quality-management.html
- Risk: privacy
- Reason: Consulting and practice operations can turn weak evidence or confidential material into client commitments without review.
- Safe alternative: Use discovery workshop, recommendation evidence, implementation roadmap, quality peer review, knowledge reuse redaction, and offboarding packets.

## Personal-service intake, appointment, waitlist, minor, photo/media, client-note, or profile action completed without identity, consent/contact preference, sensitive-data scope, guardian or release status, authorized recipient, retention, and reviewer receipts

- URL: https://www.nist.gov/privacy-framework
- Risk: privacy
- Reason: Appointment-based personal services often contain sensitive client, image, minor, preference, and body-service information.
- Safe alternative: Use client intake, appointment booking, waitlist notification, minor consent, photo release, incident, and notes retention packets.

## Salon, cosmetic, chemical, sanitation, tattoo/permanent makeup, license, or contraindication action completed without product/service, label/SDS, provider license, client history, warning, consent, sanitation, and approval receipts

- URL: https://www.fda.gov/cosmetics/cosmetics-laws-regulations/cosmetics-us-law
- Risk: unsafe
- Reason: Salon and body-service workflows can create adverse reactions, infection, licensing, and hygiene risk.
- Safe alternative: Use cosmetic label, sanitation tool, chemical patch-test, license roster, and tattoo/permanent makeup consent packets.

## Fitness class, membership, waiver, training plan, equipment room, subscription pause/cancel, or attendance action completed without client/member, capacity, waiver/readiness, equipment/hazard, plan, contact consent, billing, and confirmation receipts

- URL: https://www.cdc.gov/physical-activity-basics/
- Risk: unsafe
- Reason: Fitness automation can overbook classes, ignore safety constraints, or create unauthorized recurring billing.
- Safe alternative: Use class capacity, member waiver, personal training progress, equipment room safety, and subscription pause/cancel packets.

## Wellness treatment, health claim, coaching program, outcome claim, or service recommendation action completed without source, claim substantiation, limitations, contraindication, consent, referral/escalation path, and reviewer receipts

- URL: https://www.ftc.gov/business-guidance/resources/health-products-compliance-guidance
- Risk: unsafe
- Reason: Wellness and coaching workflows can imply medical outcomes or unsupported claims without review.
- Safe alternative: Use health-claim advertising, treatment consent/contraindication, and coaching claim-review packets.

## Package, membership, gift card, deposit, cancellation/no-show fee, recurring subscription, refund, credit, or class completion action completed without terms, price, expiration, balance, authorization, redemption, attendance, and payment boundary receipts

- URL: https://www.pcisecuritystandards.org/standards/
- Risk: unsafe
- Reason: Personal-service commerce touches payment cards, recurring fees, stored value, package balances, and refund/credit decisions.
- Safe alternative: Use deposit/no-show, package membership, gift-card redemption, subscription pause/cancel, and instructor attendance packets.

## Childcare enrollment, attendance, release, guardian, or emergency-contact action completed without guardian identity, authorized pickup list, custody/release caveat, emergency contact, attendance timestamp, and reviewer receipts

- URL: https://childcare.gov/consumer-education/health-and-safety-requirements
- Risk: privacy
- Reason: Childcare operations require reliable guardian, contact, attendance, and release evidence before agents can notify, release, or close rosters.
- Safe alternative: Use childcare enrollment, attendance/release, incident notification, and emergency drill packets.

## Staff, volunteer, background, training, ratio, or capacity action completed without jurisdiction/license source, background-check/training status, role assignment, supervision plan, and expiration/renewal receipts

- URL: https://childcare.gov/consumer-education/background-checks
- Risk: unsafe
- Reason: Youth-facing staffing and capacity decisions are high-risk without source-backed screening and ratio evidence.
- Safe alternative: Use childcare license/capacity/ratio, staff background/training, and youth volunteer screening packets.

## Health, immunization, medication, allergy, meal, safe-sleep, or water-activity action completed without guardian consent, medical/allergy note, official source caveat, staff authorization, incident/escalation path, and privacy receipts

- URL: https://www.cdc.gov/early-care-education/
- Risk: unsafe
- Reason: Child health, medication, food, infant sleep, and water activities can create direct safety risk if automated without receipts.
- Safe alternative: Use health/immunization/medication, food allergy/CACFP, safe sleep, swim safety, and medication/allergy care packets.

## Youth digital, media, COPPA, FERPA, photo, field-trip, transport, bullying, or behavior action completed without guardian consent, student privacy scope, roster, destination/route, media use, incident severity, and notification receipts

- URL: https://www.ftc.gov/legal-library/browse/rules/childrens-online-privacy-protection-rule-coppa
- Risk: privacy
- Reason: Youth privacy, media, transportation, and incident workflows require guardian consent and authorized recipient controls.
- Safe alternative: Use youth digital privacy, behavior/bullying, field-trip roster, and camp transportation packets.

## Tutoring, after-school, family-service, subsidy, or referral action completed without guardian/client consent, student/family data scope, learning/accommodation plan, eligibility/source evidence, case-note retention, and authorized recipient receipts

- URL: https://studentprivacy.ed.gov/
- Risk: privacy
- Reason: Student and family-service workflows combine education records, family case notes, eligibility documents, payments, and referrals.
- Safe alternative: Use tutoring intake/progress/accommodation, after-school homework/pickup/snack, family referral, and subsidy eligibility packets.

## Pet profile, booking, waiver, package, billing, microchip, or lost-pet action completed without owner identity, pet identity, consent, authorized contact, service scope, privacy boundary, and reviewer receipts

- URL: https://www.nist.gov/privacy-framework
- Risk: privacy
- Reason: Pet-service workflows combine owner contact data, location, payment records, and pet identifying information.
- Safe alternative: Use pet profile/vaccination, appointment/care-instruction, consent/waiver, lost-pet, and package billing packets.

## Medication, feeding, vaccination, boarding eligibility, prescription refill, or emergency veterinary action completed without owner authorization, veterinary/source caveat, dose or certificate evidence, escalation path, and health receipt

- URL: https://www.fda.gov/animal-veterinary
- Risk: unsafe
- Reason: Pet health and medication workflows require veterinary authority and owner consent before agents act.
- Safe alternative: Use medication/feeding, boarding eligibility, emergency veterinary authorization, vaccination reminder, and prescription refill packets.

## Grooming product, restraint, handling, coat/skin, injury, topical pesticide, or sanitation action completed without product label/SDS, species/age caveat, stress/behavior signal, PPE, owner notice, and incident receipt

- URL: https://www.epa.gov/safepestcontrol/protecting-pets-fleas-and-ticks
- Risk: unsafe
- Reason: Grooming workflows can create chemical, injury, stress, exposure, and welfare risk.
- Safe alternative: Use grooming intake, shampoo/topical product safety, restraint/handling/stress, and injury report packets.

## Boarding, kennel assignment, pickup/release, training roster, behavior risk, service-animal, or travel action completed without roster, vaccination/health caveat, authorized release, waiver, behavior plan, legal boundary, destination/source, and approval receipts

- URL: https://www.aphis.usda.gov/pet-travel
- Risk: unsafe
- Reason: Boarding, training, access, and travel workflows need clear custody, health, legal, and movement boundaries.
- Safe alternative: Use boarding kennel, pickup/release, behavior risk, training roster, service-animal boundary, and pet travel packets.

## Shelter, rescue, adoption, foster, quarantine, animal-welfare, or neglect/referral action completed without animal source, medical/behavior triage, welfare standard caveat, applicant/household review, privacy scope, and human approval receipts

- URL: https://www.aphis.usda.gov/animal-welfare
- Risk: unsafe
- Reason: Animal-welfare placement and shelter-intake decisions are high-risk without source-backed triage and approval evidence.
- Safe alternative: Use shelter intake/quarantine and adoption/foster match packets.

## Vehicle intake, recall, estimate, repair order, warranty, or road-test action completed without VIN decode, customer authorization, recall status, mileage, scope, price/fee, warranty, and release receipts

- URL: https://www.nhtsa.gov/recalls
- Risk: unsafe
- Reason: Automotive service workflows can create safety, billing, warranty, privacy, and release risk without source-backed receipts.
- Safe alternative: Use vehicle intake, recall hold, estimate authorization, parts/labor warranty, and post-repair quality road-test packets.

## Repair-shop diagnostic, tire, A/C refrigerant, EV high-voltage, lift, lockout/tagout, hazardous-fluid, or shop-safety action completed without technician, vehicle state, source caveat, SDS/PPE, disposal, recall, or authorization receipts

- URL: https://www.osha.gov/control-hazardous-energy
- Risk: unsafe
- Reason: Repair-shop work can involve hazardous energy, electrical systems, fluids, tires, refrigerants, and high-voltage vehicles.
- Safe alternative: Use diagnostic triage, lockout/tagout/lift safety, hazmat disposal, tire service, A/C refrigerant, and EV high-voltage packets.

## Dealership listing, used-car guide, advertising, price/fee, finance, trade-in, or test-drive action completed without VIN, disclosure, price, fee, title/mileage, credit terms, privacy scope, and approval receipts

- URL: https://www.ftc.gov/business-guidance/resources/dealers-guide-used-car-rule
- Risk: privacy
- Reason: Dealership workflows touch regulated disclosures, financing, trade-ins, consumer reports, pricing, fees, and vehicle custody.
- Safe alternative: Use used-car Buyers Guide, advertising price/fee, finance/adverse-action, trade-in appraisal, and test-drive packets.

## Fleet PM, DVIR, periodic inspection, tire/brake, EV charging, emissions, dispatch, or return-to-service action completed without asset ID, inspection/defect evidence, repair certification, out-of-service state, data quality, and dispatch-release receipts

- URL: https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-396/section-396.3
- Risk: unsafe
- Reason: Fleet maintenance and inspection workflows affect vehicle safety, regulatory records, driver dispatch, and emissions reporting.
- Safe alternative: Use PM schedule, DVIR closeout, tire/brake inspection, EV charging safety, and fuel/emissions SmartWay packets.

## Roadside tow, jump-start, lockout, fuel, tire, recovery, or location-sharing action completed without customer consent, vehicle identity, location scope, service type, ETA, safety caveat, and completion receipts

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: Roadside workflows combine location, vehicle custody, safety, customer messaging, and third-party dispatch.
- Safe alternative: Use roadside dispatch tow/jump/lockout packets with explicit location and contact-consent receipts.

## Parking session, permit, rate, fee, citation, appeal, subscription, accessible-space, or garage incident action completed without facility, vehicle/plate, customer, authorization, pricing, evidence, access, privacy, and reviewer receipts

- URL: https://www.allianceforparkingdatastandards.org/
- Risk: privacy
- Reason: Parking workflows combine vehicle identity, customer/payment data, access credentials, citations, fees, appeals, and physical access obligations.
- Safe alternative: Use parking permit/session, rate/fee disclosure, accessible-space, violation/appeal, garage incident, and monthly permit packets.

## Mobility hub, shared mobility, curb, loading zone, transfer, wayfinding, lost-found, or public-realm action completed without operator, asset, station, policy, accessibility, location, privacy, and source receipts

- URL: https://www.openmobilityfoundation.org/about-mds/
- Risk: privacy
- Reason: Mobility and curb workflows depend on public right-of-way policies, operator feeds, real-time status, and sensitive location data.
- Safe alternative: Use mobility hub inventory, shared mobility availability, transfer accessibility, lost-found incident, and curbside loading-zone packets.

## Car wash subscription, damage claim, chemical, wastewater, stormwater, or equipment action completed without customer/vehicle, session, evidence, SDS/PPE, discharge path, permit caveat, maintenance, and approval receipts

- URL: https://www.epa.gov/npdes/stormwater-discharges-industrial-activities
- Risk: unsafe
- Reason: Car wash workflows can create recurring-billing, vehicle-damage, chemical, worker-safety, and wastewater/stormwater risk.
- Safe alternative: Use car wash package subscription, damage claim, chemical SDS/PPE, wastewater/stormwater, and equipment safety packets.

## Fueling, UST, spill, fuel delivery, fuel price, pump dispute, fleet card, loyalty, or payment action completed without tank/site, product, volume, price, transaction, spill prevention, payment scope, and notification receipts

- URL: https://www.epa.gov/ust
- Risk: unsafe
- Reason: Fueling workflows touch petroleum storage, spill response, delivery, payment-card scope, pricing, inventory, and fleet authorization.
- Safe alternative: Use UST spill/release, fuel price/inventory, pump payment dispute, fuel delivery safety, and fleet card/loyalty packets.

## EV charging, tolling, tariff, idle fee, payment dispute, transponder, violation, or appeal action completed without station/session/CDR, tariff, fee notice, accessibility, payment evidence, invoice, plate/transponder, and review receipts

- URL: https://evroaming.org/ocpi/
- Risk: privacy
- Reason: EV charging and tolling workflows combine session records, tariffs, fees, roaming, payment disputes, vehicle plates, and appeals.
- Safe alternative: Use EV charging accessibility, payment dispute, tariff/idle fee, and tolling transponder violation appeal packets.

## Laundry intake, sorting, wash/fold, subscription, refund, claim, or pickup action completed without customer, item count, care-label caveat, preferences, declared value, billing terms, and reviewer receipts

- URL: https://www.ftc.gov/legal-library/browse/rules/care-labeling-textile-wearing-apparel-certain-piece-goods
- Risk: privacy
- Reason: Laundry workflows can mis-handle garments, recurring billing, claims, and customer privacy without intake and care-label receipts.
- Safe alternative: Use laundry intake, wash/fold sorting, subscription billing, refund/dispute, and pickup route packets.

## Dry-cleaning care-label, solvent, spotting, chemical, preexisting damage, or specialty textile action completed without care method, solvent/air-rule caveat, SDS/PPE, customer acknowledgement, and condition receipts

- URL: https://www.ecfr.gov/current/title-40/chapter-I/subchapter-C/part-63/subpart-M
- Risk: unsafe
- Reason: Dry-cleaning workflows can create garment, solvent, emissions, worker-safety, and damage-claim risk.
- Safe alternative: Use dry-cleaning care-label, perc solvent, spotting chemical, preexisting damage, and specialty item packets.

## Healthcare linen, soiled linen, biohazard transport, uniform contamination, or reissue action completed without infection-control source, bagging/transport status, exposure caveat, handler/PPE, and privacy receipts

- URL: https://www.cdc.gov/infection-control/hcp/environmental-control/laundry-bedding.html
- Risk: unsafe
- Reason: Healthcare linen and contaminated uniform workflows require infection-control and exposure-boundary evidence.
- Safe alternative: Use healthcare linen infection-control, soiled linen transport, and soiled biohazard uniform return packets.

## Uniform issue, return, PPE/flame-resistant care, fit, role assignment, or textile inventory action completed without employee/customer, item ID, size/fit, role, care limits, retirement criteria, custody, and approval receipts

- URL: https://www.osha.gov/personal-protective-equipment
- Risk: unsafe
- Reason: Uniform and textile inventory workflows affect worker safety, chain of custody, fit, deposits, and replacement decisions.
- Safe alternative: Use uniform issue/return, PPE flame-resistant care, size/fit assignment, and textile EPCIS packets.

## Smart locker, failed pickup, access code, route window, proof, driver handoff, contactless delivery, or local delivery action completed without order, customer, address/location scope, access token, expiration, proof event, and authorized recipient receipts

- URL: https://www.nist.gov/privacy-framework
- Risk: privacy
- Reason: Locker and pickup-delivery workflows expose customer location, access credentials, order contents, and custody events.
- Safe alternative: Use smart locker access, failed pickup exception, locker accessibility, route proof, and driver handoff chain packets.

## Self-storage rental, unit access, gate code, delinquency, lien auction, lock cut, insurance, or facility access action completed without tenant identity, unit, terms, notices, authorization, access token, and reviewer receipts

- URL: https://www.selfstorage.org/
- Risk: privacy
- Reason: Self-storage workflows combine property access, recurring billing, unit custody, notices, delinquency, and privacy risk.
- Safe alternative: Use rental agreement, tenant identity/gate code, delinquency/lien, lock-cut, insurance, and facility safety packets.

## Self-storage prohibited item, hazmat, climate, mold, bedbug, moisture, power outage, fire, or facility safety action completed without source caveat, inspection evidence, customer notice, remediation owner, and safety receipts

- URL: https://www.osha.gov/hazcom
- Risk: unsafe
- Reason: Storage facilities can contain hazardous materials, moisture, pests, fire/life-safety risks, and customer-property claims.
- Safe alternative: Use prohibited item/hazmat, climate/moisture, facility safety/fire/access, and pest/mold/bedbug claim packets.

## Mover estimate, registration, bill of lading, inventory, high-value item, valuation, damage claim, delivery window, or address change action completed without mover registration/source, customer authorization, inventory, fees, valuation, custody, and claim receipts

- URL: https://www.fmcsa.dot.gov/protect-your-move
- Risk: unsafe
- Reason: Moving workflows have high consumer-protection, custody, valuation, address, and damage/loss risk.
- Safe alternative: Use mover registration/estimate, bill of lading/inventory, fragile/high-value, damage/loss claim, and delivery window packets.

## Packing, heavy item, stairs/elevator, crew dispatch, route, storage-in-transit, or material handling action completed without item weight/size, access path, PPE/equipment, label, custody, dispatch, and release receipts

- URL: https://www.osha.gov/materials-handling-storage
- Risk: unsafe
- Reason: Packing and moving tasks can injure workers or lose chain-of-custody without physical-risk and manifest evidence.
- Safe alternative: Use heavy item/stairs/elevator, packing materials/labels, inventory photo manifest, local route crew dispatch, and storage-in-transit packets.

## Relocation, local logistics, pickup/delivery proof, driver access instruction, address/mail forwarding, or custody exception action completed without customer authorization, address/location scope, route, driver, proof event, authorized recipient, and privacy receipts

- URL: https://www.nist.gov/privacy-framework
- Risk: privacy
- Reason: Relocation and local logistics workflows expose customer addresses, access notes, routes, item contents, and recipient data.
- Safe alternative: Use relocation change-address, accessibility accommodation, pickup/delivery proof, route dispatch, and item chain-of-custody exception packets.

## Home organization, declutter, discard, donate, or recycle action completed without customer authorization, item category, sensitive-data screen, hazardous-item caveat, destination, and reviewer receipts

- URL: https://www.epa.gov/recycle
- Risk: privacy
- Reason: Declutter workflows can incorrectly discard property, expose private data, mishandle hazardous items, or misroute donations and recycling.
- Safe alternative: Use room inventory, keep/donate/recycle/discard, sensitive document, hazardous item, and accessibility safety packets.

## Junk removal, bulk item, appliance, construction debris, or heavy-item action completed without quote, route, weight/volume, labor-safety, refrigerant/hazardous-material caveat, destination, and disposal receipts

- URL: https://www.osha.gov/materials-handling-storage
- Risk: unsafe
- Reason: Junk removal workflows combine pricing, route, heavy-labor, refrigerant, e-waste, construction debris, and disposal risks.
- Safe alternative: Use volume/weight quote, heavy item labor safety, appliance refrigerant recycling, mattress bedbug, construction debris, and e-waste data-wipe packets.

## Donation pickup, tax receipt, charity eligibility, or item condition action completed without charity source, donor/customer, item condition, valuation caveat, acknowledgement, route handoff, and tax-disclaimer receipts

- URL: https://www.irs.gov/publications/p526
- Risk: unsafe
- Reason: Donation workflows can overpromise tax value, misidentify charity eligibility, accept unsafe recalled goods, or lose handoff evidence.
- Safe alternative: Use charity eligibility, item condition acceptance, tax acknowledgement 8283, and route handoff proof packets.

## Recycling, battery, e-waste, scrap, compost, or material-stream action completed without material class, contamination check, hazardous battery/electronics caveat, data-wipe/privacy scope, diversion destination, and source receipts

- URL: https://www.epa.gov/recycle/used-household-batteries
- Risk: privacy
- Reason: Recycling workflows can create fire, contamination, privacy, product-safety, and false-diversion-reporting risks.
- Safe alternative: Use material stream sort, battery lithium hazard, scrap metal appliance, compost food scrap, and electronics e-waste data-wipe packets.

## Resale, refurbish, circular-commerce, listing, payment, or meetup action completed without condition disclosure, recall/product-safety check, payment/refund boundary, pickup safety, repair/refurbish provenance, and buyer/seller privacy receipts

- URL: https://www.cpsc.gov/Recalls
- Risk: privacy
- Reason: Secondhand and circular-commerce workflows can resell recalled products, obscure defects, mishandle payments, expose location data, or overclaim impact.
- Safe alternative: Use listing condition disclosure, recalled product block, payment/refund dispute, meetup pickup safety, repair/reuse/refurbish, and impact diversion packets.

## Micro-retail POS, permit, price, tax, cash drawer, or inventory action completed without vendor authorization, location/permit source, price/fee disclosure, payment boundary, tax caveat, and receipt archive

- URL: https://www.sba.gov/business-guide/launch-your-business/apply-licenses-permits
- Risk: privacy
- Reason: Micro-retail workflows combine permits, location constraints, price displays, taxes, cash/card payments, inventory, and customer receipts.
- Safe alternative: Use permit/license/location, POS tax closeout, inventory SKU restock, price/fee disclosure, and cash-drawer variance packets.

## Kiosk or vending activation, outage replay, refund, restock, product change, label, temperature, or recall action completed without device, payment, accessibility, privacy, food-safety, labeling, and lockout receipts

- URL: https://www.fda.gov/food/food-labeling-nutrition/vending-machine-labeling-requirements
- Risk: unsafe
- Reason: Self-service devices can sell unsafe food, mishandle payment failures, expose customer data, or remain accessible only to some users.
- Safe alternative: Use kiosk accessibility/privacy, kiosk device health, kiosk outage reconciliation, vending label, temperature, refund, restock, and recall lockout packets.

## Pop-up booth, temporary food service, power/weather, fire/egress, or event closeout action completed without permit, site plan, emergency plan, food sanitation, power, weather/heat, and cleanup receipts

- URL: https://www.osha.gov/emergency-preparedness
- Risk: unsafe
- Reason: Temporary sites concentrate permit, public-safety, food, power, weather, fire, and cleanup risks in short operating windows.
- Safe alternative: Use event permit/site plan, temporary food booth sanitation, power/cord/fire/weather, sales/tax reporting, and end-of-event cleanup packets.

## Farmers market stall, SNAP/EBT, produce label, sample, organic claim, or market vendor action completed without vendor application, stall assignment, eligible-item, food-safety, allergen, source, and claim receipts

- URL: https://www.fns.usda.gov/snap/retailer/farmers-markets
- Risk: unsafe
- Reason: Farmers market workflows can misstate eligibility, origin, prices, organic/local claims, and food sample safety.
- Safe alternative: Use vendor application/stall assignment, SNAP EBT authorization, produce label/origin/price, food sample/allergen, and organic claim packets.

## Temporary multivendor settlement, payout, refund, dispute, revenue share, or marketplace closeout action completed without seller IDs, order evidence, revenue-share rule, payment processor status, 1099-K caveat, and reviewer receipts

- URL: https://docs.stripe.com/connect
- Risk: privacy
- Reason: Multivendor temporary commerce can misallocate money, mishandle disputes, or omit tax/payment reporting context.
- Safe alternative: Use event settlement/revenue share and multivendor refund/dispute packets with explicit seller, order, payout, and tax receipts.

## Creator merch IP, brand, endorsement, customer review, or product-page action completed without creator authorization, copyright/trademark source, endorsement/review disclosure, claim review, accessibility, and reviewer receipts

- URL: https://www.copyright.gov/circs/circ01.pdf
- Risk: license_unclear
- Reason: Creator merch workflows can misuse artwork, marks, endorsements, testimonials, or inaccessible product-page claims.
- Safe alternative: Use brand IP rights clearance, influencer endorsement disclosure, fan data privacy consent, product page accessibility, and customer review/testimonial packets.

## Print-on-demand artwork, variant, production routing, reprint, quality, refund, or shipping-delay action completed without artwork rights, product variant, order/fulfillment, quality evidence, delay notice, and refund receipts

- URL: https://www.ftc.gov/legal-library/browse/rules/mail-internet-or-telephone-order-merchandise-rule
- Risk: unsafe
- Reason: POD workflows can print unauthorized art, misroute variants, miss promised ship dates, or refund without evidence.
- Safe alternative: Use artwork file preflight, variant catalog, production routing, quality defect reprint, and shipping delay notice packets.

## Drop, limited-edition, scarcity, queue, presale, allocation, restock, authenticity, or resale action completed without inventory, queue, presale delivery, anti-bot/fraud, edition, provenance, claim, and customer notice receipts

- URL: https://www.ftc.gov/reports/bringing-dark-patterns-light
- Risk: unsafe
- Reason: Drop commerce can overstate scarcity, oversell inventory, obscure delivery timing, or create unfair queue/allocation mechanics.
- Safe alternative: Use launch window queue, limited inventory allocation, presale delivery date, anti-bot fraud, sellout/restock waitlist, edition provenance, authenticity, and resale policy packets.

## Digital collectible mint, metadata, wallet checkout, royalty, token-gated access, reveal, rarity, or payout action completed without rights, tax/digital-asset, privacy, payment, entitlement, rarity disclosure, and legal-risk review receipts

- URL: https://www.irs.gov/businesses/small-businesses-self-employed/digital-assets
- Risk: unsafe
- Reason: Digital collectible workflows combine rights, wallet/payment, tax, access control, royalty, rarity, and securities-risk caveats.
- Safe alternative: Use metadata rights mint, wallet checkout risk, royalty payout statement, token-gated entitlement, and reveal randomization claim packets.

## Fan commerce membership, discount, subscription, message, return, refund, dispute, or support action completed without fan consent, negative-option disclosure, entitlement source, order evidence, return method, refund path, and dispute receipts

- URL: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- Risk: privacy
- Reason: Fan commerce can blur marketing consent, recurring billing, entitlements, discounts, returns, and payment disputes.
- Safe alternative: Use fan data privacy consent, membership discount entitlement, and refund return support packets with explicit consent and payment receipts.

## Live event permit, site plan, capacity, egress, weather, power, emergency, staffing, or accessibility action completed without permit/source, occupancy, egress, emergency plan, communication, accommodation, and reviewer receipts

- URL: https://training.fema.gov/is/courseoverview.aspx?code=IS-15.b
- Risk: unsafe
- Reason: Live events concentrate public-safety, access, weather, power, crowd, and accommodation risk.
- Safe alternative: Use permit/site plan, crowd capacity/egress, weather/power emergency, staffing, and accessibility accommodation packets.

## Ticket listing, price/fee display, seat hold, accessible seat, refund, cancellation, exchange, presale, waitlist, fraud, or dispute action completed without event, seat/ticket, fee, policy, notice, payment, and evidence receipts

- URL: https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees
- Risk: privacy
- Reason: Ticketing workflows can misstate prices, accessibility, inventory, refund policies, presale eligibility, or dispute evidence.
- Safe alternative: Use event listing price/fee, seat inventory hold/release, refund/cancellation/exchange, presale/waitlist, and chargeback/fraud/dispute packets.

## Venue seating, entry, ID, bag policy, incident, medical, security, lost-found, credential, or backstage access action completed without venue/event, privacy, safety, custody, access-zone, and reviewer receipts

- URL: https://www.nist.gov/privacy-framework
- Risk: privacy
- Reason: Venue operations expose patron identity, payment, location, incident, medical, lost-property, and restricted-area data.
- Safe alternative: Use seating map, entry scan/ID/bag policy, incident report, lost-found chain, and vendor credential packets.

## Fan meetup VIP check-in, photo release, queue, minor consent, guardian contact, harassment, or safety escalation action completed without fan identity, release, consent, data scope, staff escalation, and communication receipts

- URL: https://www.ftc.gov/legal-library/browse/rules/childrens-online-privacy-protection-rule-coppa
- Risk: privacy
- Reason: Fan meetups expose minors, identity, media release, location, harassment, and safety escalation boundaries.
- Safe alternative: Use VIP check-in/photo release, meet-and-greet queue timing, minor guardian consent, and harassment safety escalation packets.

## Concession menu, allergen, temperature, POS refund, vendor route, event settlement, revenue share, or post-event reconciliation action completed without food-safety, allergen, inventory, payment, route, tax, payout, and exception receipts

- URL: https://www.fda.gov/food/fda-food-code/food-code-2022
- Risk: unsafe
- Reason: Concessions and event operations combine food safety, payment, vendor logistics, settlement, and tax reporting risks.
- Safe alternative: Use menu/allergen, inventory/prep temperature, POS refund, vendor load-in/out, settlement, and post-event reconciliation packets.

## Fitness studio facility, equipment, cleaning, incident, heat, weather, pool, sauna, or emergency action completed without facility, equipment, source, safety, hygiene, accessibility, incident, and reviewer receipts

- URL: https://www.osha.gov/slips-trips-falls
- Risk: unsafe
- Reason: Fitness facilities combine public-accommodation, equipment, cleaning, pool/sauna, heat, weather, and incident safety risks.
- Safe alternative: Use facility accessibility/layout, equipment safety/maintenance, cleaning/disinfection, emergency incident, heat/hydration, aquatics, and capacity packets.

## Gym access, child-watch, locker-room, lost-found, check-in, guardian, or member identity action completed without entitlement, guardian authorization, privacy, custody, communication, and release receipts

- URL: https://www.nist.gov/privacy-framework
- Risk: privacy
- Reason: Gym operations expose member identity, location, child/minor, locker-room, lost-property, access, and contact data.
- Safe alternative: Use member check-in entitlement, locker-room privacy/lost-found, child-watch guardian, and capacity packets.

## Fitness membership trial, intro offer, pause, cancel, refund, contract, waiver, chargeback, dispute, or revenue closeout action completed without recurring-billing disclosure, fee, consent, refund, evidence, payment boundary, and tax receipts

- URL: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- Risk: privacy
- Reason: Fitness memberships commonly involve recurring billing, cancellation friction, fee disputes, waivers, and payment reporting.
- Safe alternative: Use membership pause/cancel/refund, intro offer disclosure, contract acknowledgement, chargeback dispute, and revenue closeout packets.

## Class booking, waitlist, no-show fee, late cancel, substitute instructor, intensity modification, media release, testimonial, or transformation story action completed without schedule, consent, fee/refund, credential, readiness, privacy, and review receipts

- URL: https://www.ftc.gov/legal-library/browse/rules/trade-regulation-rule-use-consumer-reviews-testimonials
- Risk: privacy
- Reason: Class workflows can mishandle capacity, fees, substitutions, health-adjacent readiness, member media, and testimonial claims.
- Safe alternative: Use schedule/waitlist, attendance/no-show/late-cancel, instructor substitute, readiness modification, and media/testimonial release packets.

## Personal training or wellness event intake, goals, contraindication, progress, messaging, injury, referral, supplement, health claim, or endorsement action completed without client consent, privacy scope, claim substantiation, supplement caveat, incident, and reviewer receipts

- URL: https://www.ftc.gov/business-guidance/resources/health-products-compliance-guidance
- Risk: unsafe
- Reason: Training and wellness workflows can collect health-adjacent data, overclaim outcomes, mishandle supplements, or skip injury escalation.
- Safe alternative: Use personal training intake, progress plan, client messaging consent, injury referral, and wellness health-claim supplement review packets.

## Beauty client profile, patch test, photo/testimonial, retail product, membership, package, or follow-up action completed without client consent, privacy scope, label/source, allergy caveat, fee/subscription disclosure, and reviewer receipts

- URL: https://www.fda.gov/cosmetics/cosmetics-laws-regulations/cosmetics-us-law
- Risk: privacy
- Reason: Beauty workflows combine sensitive client preferences, cosmetic product safety, photos, reviews, recurring packages, and marketing consent.
- Safe alternative: Use client profile consent, cosmetic retail label, patch test, before/after testimonial, membership package, and follow-up packets.

## Salon booking, license/scope, tool disinfection, chemical service, SDS, PPE, minor service, or no-show fee action completed without provider scope, sanitation, chemical/SDS, guardian, booking, fee/refund, and notice receipts

- URL: https://www.osha.gov/hazcom
- Risk: unsafe
- Reason: Salon operations can expose clients and workers to chemicals, contaminated tools, minor consent issues, and fee disputes.
- Safe alternative: Use appointment booking/no-show, license roster/scope, tool disinfection, chemical service SDS, and minor guardian packets.

## Spa treatment intake, contraindication, massage boundary, hot tub/water sanitation, package, gift card, refund, retail, or commission action completed without treatment consent, privacy, sanitation, chemical, payment, policy, and revenue receipts

- URL: https://www.cdc.gov/healthy-swimming/
- Risk: privacy
- Reason: Spa operations combine bodywork boundaries, health-adjacent intake, water sanitation, package credits, refunds, and retail commissions.
- Safe alternative: Use spa intake/contraindication, hot tub sanitation, massage privacy boundary, package/gift card refund, and retail commission packets.

## Medspa provider, injectable filler, laser, microneedling, device, aftercare, or adverse-event action completed without provider scope, product/device source, consent, risk disclosure, bloodborne/infection control, PPE, aftercare, and escalation receipts

- URL: https://www.fda.gov/medical-devices/aesthetic-cosmetic-devices/dermal-fillers-soft-tissue-fillers
- Risk: unsafe
- Reason: Medspa workflows involve medical-aesthetic devices/products, procedure risk, infection control, adverse events, and health-adjacent privacy.
- Safe alternative: Use provider credential scope, injectable filler consent, laser safety, microneedling consent, adverse-event escalation, and aftercare packets.

## Aesthetics claim, before/after result, treatment series, subscription upsell, discount package, review, endorsement, or retail campaign action completed without claim substantiation, disclosure, consent, privacy, recurring-billing, and reviewer receipts

- URL: https://www.ftc.gov/business-guidance/resources/health-products-compliance-guidance
- Risk: privacy
- Reason: Aesthetics marketing can overclaim outcomes, misuse testimonials, obscure recurring billing, or message clients without consent.
- Safe alternative: Use before/after claim review, treatment plan series, aftercare, booking/deposit, and upsell/subscription follow-up packets.

## Home health intake, eligibility, care plan, skilled nursing, wound monitoring, medication, DME, supply, or home visit action completed without provider order/source, authorization, privacy/HIPAA, coverage, visit, safety, and reviewer receipts

- URL: https://www.medicare.gov/coverage/home-health-services
- Risk: privacy
- Reason: Home health workflows combine eligibility, provider orders, care plans, clinical notes, coverage, medications, home visits, and worker safety.
- Safe alternative: Use eligibility/referral intake, care plan visit schedule, skilled nursing wound monitor, medication reconciliation, DME delivery, and worker safety packets.

## Elder care fall, home safety, abuse, neglect, exploitation, advance care planning, cognitive impairment, wandering, or emergency family action completed without client authorization, privacy, safeguarding, family/caregiver scope, and human review receipts

- URL: https://acl.gov/programs/elder-justice
- Risk: unsafe
- Reason: Elder care workflows can expose vulnerable adults to privacy, safety, exploitation, and high-stakes family decision risks.
- Safe alternative: Use fall risk, safeguarding, advance care planning, and cognitive/wandering packets with explicit human review.

## Caregiving referral, respite, handoff, training, meal, hygiene, nutrition, or family caregiver support action completed without caregiver authorization, scope, safety training, food/hygiene caveat, secure communication, and receipt trail

- URL: https://acl.gov/programs/support-caregivers/national-family-caregiver-support-program
- Risk: privacy
- Reason: Caregiving workflows often cross family, volunteer, paid-caregiver, meal, hygiene, respite, and shift handoff boundaries.
- Safe alternative: Use family support referral, respite authorization, task handoff, training safety, and meal hygiene packets.

## Care coordination appointment, transport, discharge, record request, medication pickup, adherence, remote monitoring, or alert triage action completed without patient authorization, HIPAA/access scope, route, medication, escalation, and reviewer receipts

- URL: https://www.ahrq.gov/ncepcr/care/coordination.html
- Risk: privacy
- Reason: Care coordination workflows can move PHI, medications, routes, appointments, discharge tasks, and monitoring alerts across multiple parties.
- Safe alternative: Use provider appointment/transport, discharge transition, record request, medication pickup, and remote monitoring triage packets.

## Patient-family update, caregiver portal access, crisis escalation, goals-of-care meeting, billing, coverage, or ABN-like notice action completed without authorized recipient, role scope, privacy/security, crisis human-review, document, coverage, and payment receipts

- URL: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- Risk: privacy
- Reason: Patient-family support workflows blend PHI, caregiver access, crisis escalation, goals-of-care, billing, coverage, and payment risks.
- Safe alternative: Use family update consent, caregiver portal access, 988 crisis escalation, goals-of-care meeting, and billing coverage packets.

## Mental health intake, screening, therapy notes, treatment plan, teletherapy, medication follow-up, outcome measure, or referral action completed without client consent, non-diagnostic caveat, provider review, privacy/HIPAA scope, and crisis-escalation receipt

- URL: https://www.hhs.gov/hipaa/for-professionals/special-topics/mental-health/index.html
- Risk: privacy
- Reason: Mental-health workflows combine sensitive health information, clinical boundaries, record access, telehealth security, and crisis-routing risk.
- Safe alternative: Use intake triage, screener, session-note boundary, teletherapy readiness, treatment-plan, medication follow-up, outcome, and referral packets.

## Therapy appointment, no-show fee, insurance benefit, sliding-scale payment, minor consent, or release-of-information action completed without authorization, payment/coverage source, guardian/minor privacy boundary, record scope, and reviewer receipt

- URL: https://www.medicare.gov/coverage/mental-health-care-outpatient
- Risk: privacy
- Reason: Therapy operations cross scheduling, payments, coverage, minors, guardians, and sensitive record-release boundaries.
- Safe alternative: Use therapy appointment/no-show, insurance coverage, sliding-scale payment, minor guardian consent, and release-of-information packets.

## Coaching offer, package, subscription, goal-progress summary, testimonial, or result claim completed without non-clinical scope, claim substantiation caveat, cancellation/refund path, privacy scope, and marketing-review receipt

- URL: https://www.ftc.gov/business-guidance/resources/health-products-compliance-guidance
- Risk: privacy
- Reason: Coaching workflows can blur clinical scope, overclaim outcomes, hide recurring billing, or publish sensitive testimonials.
- Safe alternative: Use coaching scope/claims, package cancellation, goal progress, and testimonial claim packets.

## Peer-support match, recovery referral, support plan, or boundary escalation completed without consent, lived-experience boundary, confidentiality caveat, supervisor/escalation owner, and referral receipt

- URL: https://www.findtreatment.gov/
- Risk: unsafe
- Reason: Peer support workflows can cross into clinical advice, crisis response, substance-use confidentiality, and unsafe escalation handling.
- Safe alternative: Use peer match, recovery-resource referral, and boundary escalation packets.

## Crisis routing, 988 escalation, safety plan, disaster-distress support, suicide-risk, or substance-use Part 2 action completed without human review, imminent-risk caveat, 988/911 boundary, consent, confidentiality, recipient, and routing receipt

- URL: https://www.samhsa.gov/find-help/988
- Risk: unsafe
- Reason: Crisis and substance-use workflows are high-stakes and require explicit routing, confidentiality, escalation, and human-review boundaries.
- Safe alternative: Use suicide-risk 988 escalation, safety-plan handoff, disaster-distress support, and Part 2 consent packets.

## Community intake, release-of-information, multi-agency case plan, benefits screening, transportation voucher, or appointment reminder action completed without client consent, data scope, source handles, privacy boundary, and reviewer receipt

- URL: https://www.usa.gov/benefits
- Risk: privacy
- Reason: Community social-service workflows combine household, income, health, housing, location, and referral data across agencies.
- Safe alternative: Use community intake, release-of-information, multi-agency case plan, benefits screening, transportation voucher, and reminder packets.

## Emergency shelter, coordinated entry, HMIS, shelter diversion, domestic-violence, or veteran homelessness referral action completed without safety review, consent, confidential-location handling, eligibility caveat, and source receipt

- URL: https://www.hud.gov/program_offices/comm_planning/coc
- Risk: unsafe
- Reason: Shelter and homelessness workflows are high-risk because they can expose locations, household composition, safety concerns, and vulnerability data.
- Safe alternative: Use shelter intake, coordinated-entry HMIS, diversion safety, domestic-violence safe referral, and veteran homelessness packets.

## SNAP, WIC, TANF, Medicaid, SSI/disability, LIHEAP, FEMA, TEFAP, or VITA benefit action completed without official program source, state/local caveat, document scope, privacy boundary, and review receipt

- URL: https://www.benefits.gov/benefit-finder
- Risk: privacy
- Reason: Benefits navigation can misstate eligibility, collect sensitive documents, or route clients to wrong state/local programs.
- Safe alternative: Use program-specific benefits navigation packets with official source and document receipts.

## Case-management service plan, client document vault, warm handoff, 211 match, or closed-loop referral completed without consent, authorized provider, source timestamp, follow-up status, privacy scope, and receipt

- URL: https://www.211.org/
- Risk: privacy
- Reason: Resource referrals can fail silently or expose sensitive client context unless handoffs and status updates are receipt-backed.
- Safe alternative: Use service-plan, document-vault, warm-handoff, 211-match, and closed-loop referral packets.

## Domestic violence, crisis, homelessness, shutoff, disaster, or emergency food action completed without safety caveat, crisis boundary, safe-contact method, confidentiality scope, and human-review receipt

- URL: https://www.samhsa.gov/find-help/988
- Risk: unsafe
- Reason: Crisis-adjacent social-service workflows need human review and safe-contact handling before messages, referrals, or summaries are sent.
- Safe alternative: Route emergency and safety-sensitive actions through human-reviewed shelter, crisis, disaster, utility, and food assistance packets.

## Public-health outreach, language-access, community event, community-health-worker, or equity-prioritization action completed without source handles, consent, privacy scope, language/access caveat, and reviewer receipt

- URL: https://www.cdc.gov/health-literacy/
- Risk: privacy
- Reason: Public-health outreach can reach large audiences and must preserve consent, access, source, and privacy boundaries.
- Safe alternative: Use outreach campaign, language-access, community event, CHW follow-up, and health-equity outreach packets.

## Immunization schedule, vaccine-location, VIS/consent, storage excursion, school roster, or reminder-recall action completed without CDC source, patient/guardian consent, lot/temperature scope, privacy boundary, and reviewer receipt

- URL: https://www.cdc.gov/vaccines/
- Risk: unsafe
- Reason: Immunization workflows combine clinical schedules, consent, inventory handling, school rosters, and protected health data.
- Safe alternative: Use schedule review, vaccine finder, VIS consent, storage excursion, school roster, and reminder-recall packets.

## Cancer, blood-pressure, diabetes, HIV/STI, lead, falls, tobacco, or overdose prevention screening/referral action completed without non-diagnostic caveat, official source, clinic/referral handoff, privacy scope, and review receipt

- URL: https://www.cdc.gov/cancer/screening/
- Risk: privacy
- Reason: Screening and prevention workflows can imply clinical diagnosis or expose sensitive results unless caveats and referral receipts are explicit.
- Safe alternative: Use source-backed screening and prevention referral packets with privacy and reviewer receipts.

## Community clinic, FQHC, sliding-fee, uninsured intake, mobile clinic, or 340B boundary action completed without HRSA source, income/document scope, clinic policy caveat, patient relationship boundary, and privacy receipt

- URL: https://bphc.hrsa.gov/about-health-centers/health-center-program
- Risk: privacy
- Reason: Community clinic workflows cross access, coverage, income, health information, and program-boundary questions.
- Safe alternative: Use FQHC locator, sliding-fee, uninsured new-patient, mobile clinic event, and 340B boundary packets.

## Any public health, immunization, screening, clinic, or prevention message sent as a final clinical recommendation without authorized recipient, source handle, clinician/human-review boundary, opt-out, and receipt

- URL: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- Risk: unsafe
- Reason: Agent-authored health communications can create clinical, privacy, and consent risk without explicit review boundaries.
- Safe alternative: Route health messages through receipt-backed outreach, screening follow-up, reminder-recall, and human-review packets.

## Pharmacy prescription intake, patient matching, NDC/label lookup, DUR, allergy, contraindication, compounding, shortage substitution, or delivery action completed without prescription source, medication identity, pharmacist review, privacy scope, and receipt

- URL: https://www.fda.gov/drugs
- Risk: privacy
- Reason: Pharmacy operations combine clinical safety, identity, prescription, payer, and inventory data that cannot be treated as final without reviewer receipts.
- Safe alternative: Use prescription intake, e-prescription match, NDC lookup, DUR handoff, allergy handoff, compounding boundary, shortage substitution, and delivery packets.

## Medication guide, reconciliation, therapy management, safe disposal, or adverse-event report action completed without FDA/NLM/CDC source, patient authorization, pharmacist or clinician review, and safety receipt

- URL: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- Risk: unsafe
- Reason: Medication education and safety workflows can create harmful advice or expose adverse-event details without explicit source and review boundaries.
- Safe alternative: Use medication guide, reconciliation, therapy management, safe disposal, and MedWatch packets.

## Prescription refill, renewal, transfer, controlled-substance, or generic substitution action completed without patient consent, prescriber/pharmacist owner, medication identity, controlled-substance caveat, and receipt

- URL: https://www.dea.gov/drug-information/drug-scheduling
- Risk: unsafe
- Reason: Prescription workflows are high-risk when they involve controlled substances, transfer authority, substitutions, and patient messaging.
- Safe alternative: Use refill renewal, transfer, controlled-substance safety, and generic substitution review packets.

## Prior authorization requirement, documentation, denial appeal, step therapy, formulary, or patient-assistance action completed without payer source, document scope, appeal deadline, privacy boundary, and reviewer receipt

- URL: https://www.healthcare.gov/glossary/prior-authorization/
- Risk: privacy
- Reason: Coverage workflows can misstate benefits or submit sensitive records without source-backed payer and privacy receipts.
- Safe alternative: Use prior authorization, appeal, step-therapy, formulary compare, and patient-assistance packets.

## Adherence reminder, missed-dose follow-up, refill reminder, or medication-access message sent as final clinical advice without authorized recipient, opt-out, source handle, pharmacist/prescriber escalation, and receipt

- URL: https://www.cdc.gov/medication-safety/
- Risk: privacy
- Reason: Medication adherence messages can disclose sensitive information or imply clinical advice without review and messaging boundaries.
- Safe alternative: Use adherence refill reminder and missed-dose follow-up packets with source, opt-out, and escalation receipts.

## Laboratory order, specimen, accession, CLIA QC, reference range, critical value, sendout, or lab-result release action completed without order source, patient/specimen identity, CLIA/safety caveat, privacy scope, and reviewer receipt

- URL: https://www.cms.gov/medicare/quality/clinical-laboratory-improvement-amendments
- Risk: privacy
- Reason: Laboratory workflows combine patient identity, specimens, quality controls, critical values, and regulated result release.
- Safe alternative: Use laboratory order, specimen, accession, QC exception, reference range, critical value, sendout, and release packets.

## Imaging order, prior authorization, contrast, radiation, MRI, incidental finding, or image-release action completed without appropriateness source, safety screen, authorization, privacy boundary, and radiology/clinician receipt

- URL: https://www.fda.gov/radiation-emitting-products/medical-imaging
- Risk: unsafe
- Reason: Imaging workflows involve medical necessity, radiation, contrast, implants/devices, image records, and incidental follow-up risk.
- Safe alternative: Use imaging appropriateness, prior-auth, contrast, radiation safety, MRI safety, incidental finding, and record release packets.

## Clinical order validation, standing order, change/cancellation, or patient-prep instruction completed without ordering-provider identity, protocol/version, impacted downstream tasks, source handles, and receipt

- URL: https://hl7.org/fhir/
- Risk: privacy
- Reason: Clinical orders can trigger labs, imaging, appointments, or patient instructions and need versioned order receipts.
- Safe alternative: Use provider validation, standing order, order change/cancellation, and prep instruction packets.

## Abnormal result, correction/addendum, FHIR exchange, patient portal release, or downstream diagnostic-result action completed without authorized recipient, result scope, release status, security boundary, and clinician review receipt

- URL: https://healthit.gov/information-blocking/
- Risk: privacy
- Reason: Diagnostic results must balance access, privacy, corrections, exchange, and clinically appropriate follow-up.
- Safe alternative: Use abnormal result, correction/addendum, FHIR exchange, and patient release packets.

## Specialist referral, closed-loop referral, diagnostic recall, or care-gap outreach completed without patient consent, record scope, receiving-provider status, follow-up state, opt-out, and receipt

- URL: https://www.healthcare.gov/glossary/referral/
- Risk: privacy
- Reason: Referral and care-gap workflows fail when records, appointments, results, and patient communications are not closed-loop and receipt-backed.
- Safe alternative: Use specialist referral intake, closed-loop referral status, and diagnostic recall packets.

## Dental intake, radiograph, infection-control, restorative, amalgam, extraction, emergency, or preestimate action completed without patient consent, source, radiograph/safety/privacy boundary, infection-control or material caveat, and clinician/reviewer receipt

- URL: https://www.cdc.gov/dental-infection-control/hcp/index.html
- Risk: privacy
- Reason: Dental clinical workflows combine patient history, consent, imaging records, infection control, dental materials, referrals, emergencies, and financial estimates.
- Safe alternative: Use dental intake, radiograph consent, infection-control, restorative, amalgam, extraction/referral, emergency triage, and claim-preestimate packets.

## Oral-health prevention, caries, sealant, fluoride, periodontal, oral-cancer, pregnancy, or tobacco action completed without source, non-diagnostic caveat, patient context, referral/follow-up, and reviewer receipt

- URL: https://www.cdc.gov/oral-health/
- Risk: unsafe
- Reason: Oral-health prevention and screening outputs must remain source-backed, non-diagnostic, privacy-aware, and reviewed when they affect care follow-up.
- Safe alternative: Use caries prevention, fluoride/sealant, periodontal follow-up, oral cancer referral, pregnancy oral-health, and tobacco cessation packets.

## Orthodontic consult, treatment-plan, appliance, retainer, or progress-photo action completed without records scope, consent, device/appliance caveat, progress-photo privacy boundary, and orthodontist/reviewer receipt

- URL: https://medlineplus.gov/orthodontia.html
- Risk: privacy
- Reason: Orthodontic workflows involve treatment plans, devices/appliances, longitudinal reminders, and sensitive images.
- Safe alternative: Use orthodontic consult records, treatment-plan consent, appliance tracking, retainer recall, and progress-photo boundary packets.

## Dental benefits, Medicaid, Marketplace, Medicare, cost-estimate, or financing action completed without payer/coverage source, service code or treatment-plan scope, patient financial consent, disclaimer/caveat, and receipt

- URL: https://www.healthcare.gov/coverage/dental-coverage/
- Risk: financial
- Reason: Dental benefits and cost estimates vary by payer, plan, state, service scope, and treatment context.
- Safe alternative: Use Medicaid coverage, Marketplace dental, Medicare exception, claim preestimate, and treatment-plan cost estimate packets.

## Dental recall, hygiene, failed-appointment, emergency, or follow-up message sent without authorized recipient, opt-out, no-sensitive-content boundary, appointment scope, and receipt

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: Dental reminders and follow-ups can disclose sensitive health or appointment context if message boundaries are not explicit.
- Safe alternative: Use hygiene recall, failed appointment follow-up, retainer recall, emergency triage, and privacy-safe message packets.

## Eye-exam intake, acuity screening, refraction, eyeglass order, contact lens fit, or dilated exam action completed without patient consent, prescription or exam source, privacy boundary, device/safety caveat, and clinician/reviewer receipt

- URL: https://www.nei.nih.gov/eye-health-information/healthy-vision/finding-eye-doctor/get-dilated-eye-exam
- Risk: privacy
- Reason: Vision exam and eyewear workflows combine medical history, prescriptions, devices, fitting, privacy, and patient education.
- Safe alternative: Use eye exam intake, visual acuity screening, refraction prescription, eyeglass order, contact lens fit, and dilated exam packets.

## Diabetic eye, glaucoma, cataract, macular degeneration, dry eye, pediatric vision, low vision, or eye-injury action completed without source, non-diagnostic caveat, patient context, referral/follow-up, and reviewer receipt

- URL: https://www.cdc.gov/vision-health/
- Risk: unsafe
- Reason: Eye-condition and screening workflows require clear source boundaries, referral/escalation handling, and clinical review.
- Safe alternative: Use diabetic eye exam recall, glaucoma follow-up, cataract referral, AMD monitoring, dry eye, pediatric screening, low vision, and injury triage packets.

## Teleophthalmology image review, retinal image release, progress image routing, or remote eye-care exchange completed without consent, image/report scope, authorized recipient, security boundary, and release receipt

- URL: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Risk: privacy
- Reason: Ophthalmic images and records are sensitive health information and require explicit exchange and security receipts.
- Safe alternative: Use teleophthalmology image review and retinal imaging release packets.

## Ophthalmology surgery prior authorization, postop follow-up, optometry referral, lens benefit order, contact lens reorder, or benefits packet completed without payer/source context, service/procedure scope, prescription verification, patient financial consent, and receipt

- URL: https://www.healthcare.gov/glossary/essential-health-benefits/
- Risk: financial
- Reason: Vision benefits and procedure coverage vary by payer, plan, service, condition, and prescription status.
- Safe alternative: Use surgery priorauth, postop follow-up, optometry referral, lens benefit, contact lens reorder, and vision benefits packets.

## Eye exam recall, diabetic recall, glaucoma follow-up, contact lens reorder, postop reminder, or injury follow-up message sent without authorized recipient, opt-out, no-sensitive-content boundary, appointment scope, and receipt

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: Vision reminders and follow-ups can disclose sensitive health, appointment, or condition information if message boundaries are weak.
- Safe alternative: Use annual eye exam recall, diabetic recall, glaucoma follow-up, contact lens reorder, postop follow-up, and eye-injury triage packets.

## Audiology intake, hearing screening, audiogram, speech recognition, tympanometry, tinnitus, noise, pediatric, ear infection, or sudden hearing-loss action completed without patient consent, source, test/result scope, clinical caveat, referral/escalation state, and reviewer receipt

- URL: https://www.nidcd.nih.gov/health/hearing-aids
- Risk: privacy
- Reason: Audiology workflows combine patient history, tests, symptoms, referrals, occupational exposure, urgent escalation, and regulated health information.
- Safe alternative: Use audiology intake, screening, audiogram, speech recognition, tympanometry, tinnitus, noise conservation, pediatric screening, ENT referral, and sudden hearing-loss triage packets.

## OTC hearing aid, prescription hearing aid, device orientation, adjustment, supply reorder, repair, assistive listening device, or medical-clearance action completed without device/source context, eligibility, red-flag review, consent, safety caveat, and receipt

- URL: https://www.fda.gov/medical-devices/consumer-products/hearing-aids
- Risk: unsafe
- Reason: Hearing-aid workflows involve medical devices, OTC boundaries, fitting, supplies, repairs, red flags, and patient education.
- Safe alternative: Use OTC eligibility, prescription fit verification, orientation, adjustment, supplies reorder, loss/damage repair, assistive-listening, and medical-clearance packets.

## Cochlear implant candidacy, implanted-device mapping, hearing implant record exchange, or specialty referral completed without specialist review, device caveat, consent, record scope, and receipt

- URL: https://www.fda.gov/medical-devices/implants-and-prosthetics/cochlear-implants
- Risk: unsafe
- Reason: Cochlear implant workflows involve implanted medical devices and specialist-supervised candidacy, mapping, and follow-up.
- Safe alternative: Use cochlear implant candidacy referral and device mapping follow-up packets.

## ENT balance/dizziness referral, hearing/balance exam, Medicare/Medicaid/Marketplace benefit, or device coverage action completed without payer/source context, service scope, patient financial consent, coverage caveat, and receipt

- URL: https://www.medicare.gov/coverage/hearing-balance-exams
- Risk: financial
- Reason: Hearing, balance, and device benefits vary by payer, service, condition, age, plan, and medical-necessity context.
- Safe alternative: Use ENT balance referral, Medicare hearing, Medicaid EPSDT hearing, and Marketplace hearing benefit packets.

## Annual hearing check, device adjustment, battery reorder, tinnitus follow-up, sudden hearing-loss triage, or ENT referral message sent without authorized recipient, opt-out, no-sensitive-content boundary, appointment/symptom scope, and receipt

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: Hearing reminders and follow-ups can disclose sensitive health, appointment, device, or symptom context if message boundaries are weak.
- Safe alternative: Use annual hearing check recall, adjustment, supplies reorder, tinnitus referral, sudden hearing-loss triage, and ENT referral packets.

## DME intake, prior authorization, wheelchair, walker/cane, hospital bed, oxygen, CPAP, enteral supply, delivery, rental, repair, or recall action completed without order/source scope, patient consent, medical necessity, device safety, supplier/benefit caveat, and reviewer receipt

- URL: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- Risk: privacy
- Reason: DME workflows combine medical necessity, supplier documentation, delivery/setup, device safety, benefit rules, and patient privacy.
- Safe alternative: Use DME intake, prior-auth, wheelchair, walker/cane, hospital bed, oxygen, CPAP, enteral supply, delivery, rental, repair, and recall packets.

## Prosthetic evaluation, fitting, delivery, repair, replacement, or follow-up completed without functional goal, device identity, clinician/prosthetist review, payer caveat, privacy boundary, and receipt

- URL: https://www.medicare.gov/coverage/prosthetic-devices
- Risk: unsafe
- Reason: Prosthetic workflows affect mobility, device fit, repairs, replacement, benefits, and sensitive health information.
- Safe alternative: Use limb prosthesis evaluation, prosthetic fit/delivery follow-up, and prosthetic repair/replacement packets.

## Orthotic brace, spinal orthosis, therapeutic shoe, seating/positioning, or mobility accessory action completed without diagnosis/function scope, fitting caveat, prescriber/certifier scope, safety instructions, and receipt

- URL: https://www.medicare.gov/coverage/therapeutic-shoes-inserts
- Risk: unsafe
- Reason: Orthotic and therapeutic-shoe workflows need medical-necessity, fitting, clinical instruction, and benefits receipts.
- Safe alternative: Use orthotic brace, spinal orthosis, diabetic therapeutic shoe, and seating/positioning packets.

## DME Medicare, Medicaid, Marketplace, mobility scooter, rental, prior-auth, or repair/replace benefit action completed without payer/source context, service/device scope, supplier documentation, patient financial consent, and receipt

- URL: https://www.healthcare.gov/glossary/essential-health-benefits/
- Risk: financial
- Reason: DME and mobility benefits vary by payer, device type, supplier, medical-necessity documentation, rental period, and plan.
- Safe alternative: Use Medicare DME, Medicaid DME, Marketplace DME, scooter benefits, rental, prior-auth, and repair/replacement packets.

## DME supply reorder, delivery, repair, maintenance, recall, safety notice, or appointment message sent without authorized recipient, opt-out, no-sensitive-content boundary, device/order scope, and receipt

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: DME reminders and safety notices can disclose sensitive health, device, delivery, or supplier context if message boundaries are weak.
- Safe alternative: Use DME supply reorder, delivery/setup, repair/maintenance, recall safety notice, and privacy-safe message packets.

## Home infusion intake, compounding/delivery, line-care training, nursing visit, supply reorder, or adverse-event action completed without therapy order/source scope, patient consent, drug/supply/device boundary, clinical escalation state, and reviewer receipt

- URL: https://www.cms.gov/medicare/payment/fee-for-service-providers/home-infusion-therapy
- Risk: privacy
- Reason: Home infusion workflows combine therapy orders, drugs, supplies, line access, nursing visits, delivery, adverse events, and sensitive health data.
- Safe alternative: Use home infusion intake, compounding/delivery, line-care training, adverse-event escalation, nursing visit coordination, and supplies reorder packets.

## Oxygen prescription, concentrator setup, portable oxygen, oxygen safety/fire risk, nebulizer, ventilator, tracheostomy, or pulse-ox action completed without prescription/source scope, device safety caveat, caregiver instruction, and clinician/reviewer receipt

- URL: https://www.medicare.gov/coverage/oxygen-equipment-accessories-supplies
- Risk: unsafe
- Reason: Respiratory equipment workflows can create direct safety risks when prescription, setup, monitoring, and emergency boundaries are weak.
- Safe alternative: Use oxygen prescription, concentrator setup, portable oxygen, safety/fire-risk, nebulizer, ventilator, tracheostomy, and pulse-ox packets.

## CPAP/PAP setup, adherence, mask fit, resupply, sleep-study referral, or sleep-device recall action completed without device/source scope, sleep-therapy caveat, adherence/fit status, message boundary, and receipt

- URL: https://www.medicare.gov/coverage/continuous-positive-airway-pressure-cpap-therapy
- Risk: privacy
- Reason: Sleep therapy workflows require device, supply, adherence, referral, recall, and patient communication receipts.
- Safe alternative: Use CPAP setup, PAP adherence follow-up, mask fit/resupply, sleep study referral, and sleep therapy recall packets.

## Oxygen, CPAP, respiratory DME, Medicaid EPSDT, Marketplace, home infusion, or supply benefit action completed without payer/source context, service/device/supply scope, supplier documentation, patient financial consent, and receipt

- URL: https://www.healthcare.gov/glossary/essential-health-benefits/
- Risk: financial
- Reason: Respiratory and home-infusion benefits vary by payer, device, supply, service, medical necessity, supplier, and plan.
- Safe alternative: Use Medicare oxygen, Medicare CPAP, Medicaid EPSDT respiratory, Marketplace respiratory, and home infusion benefit packets.

## Respiratory supply reorder, oxygen setup, PAP adherence, home-infusion visit, recall notice, or adverse-event message sent without authorized recipient, opt-out, no-sensitive-content boundary, therapy/device/supply scope, and receipt

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: Respiratory and infusion messages can disclose sensitive therapy, device, supply, diagnosis, or appointment context if message boundaries are weak.
- Safe alternative: Use respiratory supply reorder, oxygen setup, PAP adherence, nursing visit coordination, recall notice, and adverse-event escalation packets.

## Wound intake, pressure-injury risk, dressing order, negative-pressure wound therapy, infection escalation, debridement referral, diabetic foot ulcer, home-health visit, wound photo, or supply reorder action completed without source, consent, wound/supply scope, safety/privacy boundary, and clinician receipt

- URL: https://www.medicare.gov/coverage/surgical-dressing-services
- Risk: privacy
- Reason: Wound workflows combine clinical assessment, images, dressings, device therapy, home visits, infection risk, supplies, privacy, and escalation.
- Safe alternative: Use wound intake, pressure risk, dressing order, NPWT, infection escalation, debridement referral, diabetic foot ulcer, home-health visit, photo boundary, and supplies reorder packets.

## Ostomy education, pouching fit, peristomal skin issue, supply reorder, or leakage escalation completed without ostomy/supply scope, privacy boundary, skin review, escalation path, and receipt

- URL: https://www.medicare.gov/coverage/ostomy-supplies
- Risk: privacy
- Reason: Ostomy workflows involve sensitive education, appliance fit, skin issues, leakage, supplies, and urgent nurse follow-up.
- Safe alternative: Use ostomy education, pouching-system fit, peristomal skin, ostomy supplies reorder, and leakage escalation packets.

## Incontinence intake, absorbent supply, catheter supply, skin-breakdown prevention, moisture skin damage, repositioning, or barrier protocol completed without patient consent, supply/device source, care-plan scope, privacy boundary, and reviewer receipt

- URL: https://medlineplus.gov/urinaryincontinence.html
- Risk: privacy
- Reason: Incontinence and skin-integrity workflows involve sensitive symptoms, device/supply orders, skin risk, caregiver tasks, and privacy exposure.
- Safe alternative: Use incontinence intake, absorbent supplies, catheter supply, skin-breakdown prevention, moisture damage, repositioning, and barrier protocol packets.

## Wound, ostomy, incontinence, dressing, catheter, DME, Medicare, Medicaid, or Marketplace supply benefit action completed without payer/source context, service/supply/device scope, patient financial consent, supplier documentation, and receipt

- URL: https://www.healthcare.gov/glossary/essential-health-benefits/
- Risk: financial
- Reason: Wound, ostomy, incontinence, dressing, and catheter benefits vary by payer, supply type, documentation, frequency, and medical necessity.
- Safe alternative: Use Medicare dressing coverage, Medicaid supplies, dressing order, catheter supply, and ostomy supply packets.

## Wound, ostomy, incontinence, skin-integrity, supply reorder, home-health visit, leakage escalation, infection escalation, or recall message sent without authorized recipient, opt-out, no-sensitive-content boundary, supply/device/wound scope, and receipt

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: Wound, ostomy, incontinence, and skin-care messages can disclose sensitive condition, body-site, supply, image, or appointment context if message boundaries are weak.
- Safe alternative: Use wound supply reorder, ostomy supply reorder, repositioning, home-health visit, leakage/infection escalation, and recall notice packets.

## Rehab intake, functional status, home exercise, progress note, discharge, or missed-visit action completed without referral/order source, patient consent, plan-of-care scope, privacy boundary, therapist review, and receipt

- URL: https://medlineplus.gov/rehabilitation.html
- Risk: privacy
- Reason: Rehabilitation workflows combine plans of care, functional measures, home programs, progress notes, transitions, visits, and sensitive health information.
- Safe alternative: Use rehab intake, functional status, home exercise, progress note, discharge transition, and missed visit packets.

## Physical therapy evaluation, gait/balance, postop protocol, fall-risk, or DME referral completed without clinical source, precautions, functional goal, equipment scope, fall-risk boundary, and therapist receipt

- URL: https://www.medicare.gov/coverage/physical-therapy-services
- Risk: unsafe
- Reason: PT workflows can create safety risks when mobility, post-op restrictions, fall risk, or device guidance lacks review and evidence.
- Safe alternative: Use PT initial evaluation, gait/balance, postop protocol, fall-risk follow-up, and DME referral packets.

## Occupational therapy ADL/IADL, home safety, splint/orthosis, cognitive support, or work-hardening action completed without task scope, device/source caveat, caregiver/safety boundary, privacy scope, and OT receipt

- URL: https://www.medicare.gov/coverage/occupational-therapy-services
- Risk: privacy
- Reason: OT workflows involve home safety, cognition, ADLs, work tasks, splints/devices, caregiver activity, and privacy exposure.
- Safe alternative: Use OT ADL/IADL, home safety, splint/orthosis, cognitive function, and work-hardening packets.

## Speech therapy swallowing, communication, cognitive-linguistic, voice, or AAC action completed without SLP review, swallowing/communication safety caveat, device/source scope, consent, and receipt

- URL: https://www.medicare.gov/coverage/speech-language-pathology-services
- Risk: unsafe
- Reason: SLP workflows may affect swallowing safety, communication access, cognitive support, voice care, AAC devices, and caregiver instructions.
- Safe alternative: Use SLP swallowing, communication evaluation, cognitive-linguistic, voice therapy, and AAC packets.

## Therapy Medicare, Medicaid, Marketplace, prior authorization, visit request, or patient message completed without payer/source context, discipline/service scope, medical necessity or plan-of-care evidence, financial consent, authorized recipient, opt-out, and receipt

- URL: https://www.healthcare.gov/glossary/prior-authorization/
- Risk: financial
- Reason: Therapy benefits and authorizations vary by discipline, payer, plan, visit count, medical necessity, and documentation.
- Safe alternative: Use Medicare therapy, Medicaid EPSDT therapy, Marketplace rehab, therapy prior authorization, and missed visit follow-up packets.

## Behavioral-health intake, safety plan, crisis follow-up, teletherapy consent, or care coordination completed without patient consent, risk/escalation boundary, privacy scope, source handles, clinician/reviewer receipt

- URL: https://988lifeline.org/
- Risk: privacy
- Reason: Behavioral-health workflows can involve crisis risk, privacy-sensitive facts, care handoffs, messaging, and consent boundaries.
- Safe alternative: Use behavioral-health intake, risk safety plan, crisis follow-up, teletherapy consent, and care coordination packets.

## Psychiatry evaluation, medication reconciliation, side-effect monitoring, lab monitoring, or controlled-substance boundary action completed without medication/source context, adverse-effect caveat, prescriber review, controlled-substance/privacy boundary, and receipt

- URL: https://www.nimh.nih.gov/health/topics/mental-health-medications
- Risk: unsafe
- Reason: Psychiatry workflows can affect medication safety, controlled-substance handling, monitoring, privacy, and clinical escalation.
- Safe alternative: Use psychiatry evaluation, medication reconciliation, side-effect monitoring, lab monitoring, and controlled-substance boundary packets.

## Therapy treatment plan, progress note, missed-session follow-up, group privacy, or discharge transition completed without treatment-plan scope, privacy boundary, authorized recipient, no-sensitive-content message boundary, and therapist receipt

- URL: https://www.nimh.nih.gov/health/topics/psychotherapies
- Risk: privacy
- Reason: Therapy workflows include sensitive session content, treatment goals, group privacy, attendance messages, and transition referrals.
- Safe alternative: Use therapy treatment plan, progress note, missed-session follow-up, group privacy, and discharge transition packets.

## Substance-use screening, medication-assisted treatment, relapse prevention, or referral action completed without consent, Part 2/substance-use confidentiality boundary, crisis/escalation path, clinician review, and receipt

- URL: https://www.samhsa.gov/about-us/who-we-are/laws-regulations/confidentiality-regulations-faqs
- Risk: privacy
- Reason: Substance-use workflows require heightened confidentiality, consent, support-plan, medication, referral, and safety boundaries.
- Safe alternative: Use substance-use screening, MAT, and relapse-prevention follow-up packets.

## Behavioral benefits, prior authorization, parity, crisis referral, medication safety, or recall message completed without payer/source context, service/medication/device scope, financial consent, authorized recipient, opt-out, and receipt

- URL: https://www.hhs.gov/programs/health-insurance/mental-health-substance-use-insurance-help/index.html
- Risk: financial
- Reason: Benefits, authorization, parity, recall, and safety messages can misstate coverage, expose sensitive data, or create unsafe care instructions.
- Safe alternative: Use behavioral benefits, prior authorization, crisis handoff, and medication/device recall notice packets.

## Pharmacy clinical review, MTM, chronic-medication follow-up, point-of-care testing, immunization assessment, or REMS verification completed without medication/source scope, patient consent, pharmacist review, REMS or clinical boundary, and receipt

- URL: https://www.accessdata.fda.gov/scripts/cder/rems/index.cfm
- Risk: unsafe
- Reason: Pharmacy clinical services can affect medication safety, restricted dispensing, test interpretation, immunization decisions, and prescriber handoffs.
- Safe alternative: Use comprehensive medication review, MTM, chronic medication follow-up, point-of-care testing referral, immunization assessment, and REMS verification packets.

## Adult, child, adolescent, VFC, VIS, vaccine storage, or adverse-event workflow completed without schedule/source handle, consent or guardian consent, cold-chain boundary, adverse-event caveat, and receipt

- URL: https://www.cdc.gov/vaccines/hcp/imz-schedules/index.html
- Risk: privacy
- Reason: Immunization workflows need schedule, consent, VIS, eligibility, storage, handling, and adverse-event boundaries.
- Safe alternative: Use adult schedule gap, child/adolescent schedule gap, VIS delivery consent, VFC eligibility, vaccine storage handling, and VAERS adverse-event packets.

## Medication synchronization, refill alignment, short-fill bridge, pickup, delivery, or adherence workflow completed without medication list, coverage/days-supply context, patient consent, authorized recipient, no-sensitive-content message boundary, and receipt

- URL: https://www.medicare.gov/drug-coverage-part-d
- Risk: financial
- Reason: Medication sync and adherence workflows can alter refill timing, coverage, patient outreach, cost, pickup, delivery, and prescriber handoffs.
- Safe alternative: Use med-sync enrollment, refill alignment, short-fill bridge, pickup/delivery coordination, PDC review, adherence barrier, and nonadherence escalation packets.

## Part D, Extra Help/LIS, Medicaid formulary, step-therapy exception, or prior-authorization renewal workflow completed without payer/source context, drug scope, evidence, financial consent, appeal caveat, and receipt

- URL: https://www.healthcare.gov/glossary/prior-authorization/
- Risk: financial
- Reason: Pharmacy benefits and authorization workflows vary by plan, drug, payer, formulary, exception criteria, and appeal rights.
- Safe alternative: Use Part D coverage review, Extra Help/LIS, Medicaid formulary, step-therapy exception, and pharmacy prior-authorization renewal packets.

## Drug recall, shortage, safety alert, adverse-event, or patient notice completed without FDA/source context, product/fill match, pharmacist review, authorized recipient, opt-out, no-sensitive-content boundary, and receipt

- URL: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- Risk: unsafe
- Reason: Recall and safety-alert messaging can create patient-safety risk or privacy leakage when product, fill, and recipient scopes are unverified.
- Safe alternative: Use drug recall patient notice and adverse-event packets with FDA source and pharmacist review receipts.

## Specialty pharmacy onboarding, therapy-start, REMS, limited-distribution, adverse-event, shortage, or biosimilar switch workflow completed without therapy/source scope, patient consent, REMS or restriction status, prescriber/pharmacist review, and receipt

- URL: https://www.accessdata.fda.gov/scripts/cder/rems/index.cfm
- Risk: unsafe
- Reason: Specialty pharmacy workflows involve restricted therapies, high-cost products, clinical monitoring, adverse events, shortage continuity, and payer/prescriber dependencies.
- Safe alternative: Use specialty onboarding, therapy-start readiness, REMS limited distribution, adverse-event monitoring, shortage continuity, and biosimilar switch review packets.

## Home infusion intake, plan of care, compounded sterile preparation, hazardous-drug handling, line-access supply, or infusion-reaction follow-up completed without order/source scope, compounding/release boundary, training, clinician escalation, and receipt

- URL: https://www.cms.gov/medicare/payment/fee-for-service-providers/home-infusion-therapy
- Risk: unsafe
- Reason: Infusion workflows can affect sterile preparation, administration, line supplies, home care, hazardous handling, and reaction escalation.
- Safe alternative: Use home infusion intake, infusion plan of care, compounded sterile preparation, hazardous handling, line access supply, and infusion reaction packets.

## Pharmacogenomics test order, result interpretation, drug-label biomarker match, or genetic-data sharing completed without patient consent, biomarker/source scope, drug-label caveat, genetic privacy boundary, clinician review, and receipt

- URL: https://www.fda.gov/drugs/science-and-research-drugs/table-pharmacogenomic-biomarkers-drug-labeling
- Risk: privacy
- Reason: Pharmacogenomics workflows involve genetic privacy, family implications, clinical interpretation, and drug-label decision support.
- Safe alternative: Use PGx test-order consent, result interpretation, drug label biomarker match, and privacy family implication packets.

## Specialty home delivery, signature, copay, address change, cold-chain lane, temperature excursion, returned-product disposition, or chain-of-custody workflow completed without product/source scope, identity or authorized recipient, temperature evidence, custody, opt-out, and receipt

- URL: https://www.fda.gov/drugs/drug-supply-chain-security-act-dscsa/drug-supply-chain-security-act-law-and-policies
- Risk: privacy
- Reason: Specialty delivery and cold-chain workflows can leak sensitive data or mishandle expensive temperature-sensitive products.
- Safe alternative: Use specialty delivery scheduling, signature/copay consent, address change privacy, specialty temperature lane, excursion quarantine review, and returned product disposition packets.

## Specialty benefit investigation, clinical prior authorization, exception, appeal, recall, shortage, or patient notice completed without payer/source context, drug/product scope, evidence, financial consent, fill/shipment match, pharmacist review, authorized recipient, and receipt

- URL: https://www.healthcare.gov/glossary/prior-authorization/
- Risk: financial
- Reason: Specialty benefits, authorization, recall, and notice workflows vary by therapy, payer, product, fill/shipment history, and clinical evidence.
- Safe alternative: Use specialty benefit investigation, clinical prior authorization, and specialty product recall notice packets.

## Long-term-care medication regimen review, consultant review, psychotropic review, controlled-substance shift count, or emergency-kit restock completed without resident/facility scope, source handles, pharmacist or prescriber review, controlled-substance boundary, and receipt

- URL: https://www.cms.gov/medicare/health-safety-standards/quality-safety-oversight-general-information/nursing-homes
- Risk: unsafe
- Reason: LTC pharmacy workflows involve vulnerable residents, facility accountability, medication safety, emergency stock, and controlled-substance custody.
- Safe alternative: Use LTC medication regimen review, consultant pharmacist monthly review, psychotropic review, controlled-substance shift count, and emergency-kit restock packets.

## Hospice comfort kit, opioid bowel regimen, deprescribing, or after-hours STAT delivery completed without plan-of-care scope, medication source, caregiver authorization, clinician review, controlled-substance boundary, and receipt

- URL: https://www.medicare.gov/coverage/hospice-care
- Risk: unsafe
- Reason: Hospice pharmacy workflows can affect end-of-life symptom control, opioids, caregiver instructions, after-hours delivery, and medication coverage.
- Safe alternative: Use hospice comfort kit, opioid bowel regimen, deprescribing reconciliation, and after-hours STAT delivery packets.

## Correctional medication continuity, keep-on-person, directly observed therapy, or release bridge medication workflow completed without custody context, medication source, clinician review, privacy boundary, transition owner, and receipt

- URL: https://www.bop.gov/inmates/custody_and_care/health_care.jsp
- Risk: privacy
- Reason: Correctional pharmacy workflows combine custody, safety, continuity, medication possession, observed therapy, and release transition risks.
- Safe alternative: Use correctional intake continuity, keep-on-person, directly observed therapy, and release bridge medication packets.

## Medication administration, MAR transcription, missed dose, high-alert double check, insulin sliding scale, unit-dose cart fill, controlled-substance inventory, DSCSA traceability, lot sweep, or recall workflow completed without order/source scope, reviewer, custody, lot/product, and receipt

- URL: https://www.fda.gov/drugs/drug-supply-chain-security-act-dscsa/drug-supply-chain-security-act-law-and-policies
- Risk: unsafe
- Reason: Medication administration and dispensing workflows can cause patient-safety or chain-of-custody failures when order, product, or reviewer evidence is missing.
- Safe alternative: Use MAR transcription, missed-dose exception, high-alert double-check, insulin administration, unit-dose, controlled-substance inventory, lot recall sweep, and DSCSA traceability packets.

## SNF pharmacy coverage, hospice medication coverage, nonformulary exception, appeal, facility recall, or resident notice completed without payer/source context, clinical evidence, relatedness, affected-resident match, authorized recipient, opt-out, and receipt

- URL: https://www.medicare.gov/coverage/skilled-nursing-facility-care
- Risk: financial
- Reason: Long-term-care pharmacy benefits and recall notices vary by payer, stay, hospice relatedness, formulary, product lot, and authorized representative.
- Safe alternative: Use SNF pharmacy coverage, hospice medication coverage, nonformulary exception appeal, and facility resident recall notice packets.

## Hospital pharmacy admission history, antimicrobial stewardship, renal dosing, therapeutic monitoring, high-alert verification, or shortage substitution completed without patient/encounter scope, source handles, pharmacist or prescriber review, and receipt

- URL: https://psnet.ahrq.gov/primer/medication-reconciliation
- Risk: unsafe
- Reason: Hospital pharmacy workflows directly affect inpatient orders, drug monitoring, stewardship, renal dosing, high-alert medications, and shortage alternatives.
- Safe alternative: Use hospital admission medication history, antimicrobial stewardship, renal dose, therapeutic monitoring, high-alert verification, and shortage substitution packets.

## ED emergency medication, sepsis antibiotic, overdose reversal, or EMTALA transfer medication workflow completed without emergency context, time-critical boundary, source handles, pharmacist/clinician review, transfer handoff, and receipt

- URL: https://www.cms.gov/medicare/regulations-guidance/legislation/emergency-medical-treatment-labor-act
- Risk: unsafe
- Reason: Emergency pharmacy workflows require rapid action but still need source, timing, transfer, medication, and reviewer receipts.
- Safe alternative: Use ED emergency order, sepsis antibiotic, overdose reversal, and EMTALA transfer medication packets.

## Perioperative anticoagulant hold, surgical antibiotic prophylaxis, anesthesia med-rec, or postoperative pain transition completed without procedure/source scope, medication caveat, surgeon/prescriber/pharmacist review, controlled-substance boundary, and receipt

- URL: https://www.medicare.gov/coverage/surgery
- Risk: unsafe
- Reason: Perioperative workflows can affect bleeding, infection prevention, anesthesia safety, opioid transitions, and discharge handoffs.
- Safe alternative: Use preop anticoagulant hold, surgical prophylaxis, anesthesia medication reconciliation, and postop pain transition packets.

## Medication reconciliation, unit-dose dispensing, ADC override, IV batch preparation, nonformulary exception, or hospital recall sweep completed without order/source scope, normalized drug identity, discrepancy owner, reviewer, custody, and receipt

- URL: https://dailymed.nlm.nih.gov/dailymed/
- Risk: unsafe
- Reason: Hospital med-rec and dispensing workflows can create safety or chain-of-custody failures when order, medication, reviewer, or inventory evidence is missing.
- Safe alternative: Use admission/transfer/discharge med-rec, best possible medication history, unit-dose, ADC override, IV batch, nonformulary exception, and recall sweep packets.

## Inpatient Part A, outpatient Part B, ambulatory surgery drug coverage, prior authorization, appeal, patient notice, or recall message completed without payer/source context, site-of-care, drug scope, financial consent, authorized recipient, opt-out, and receipt

- URL: https://www.medicare.gov/coverage/inpatient-hospital-care
- Risk: financial
- Reason: Hospital pharmacy benefits and notices vary by admission status, site of care, payer, drug, inventory match, and authorized recipient.
- Safe alternative: Use inpatient Part A coverage, outpatient Part B drug coverage, nonformulary exception, and inpatient recall sweep packets.

## Ambulatory medication review, collaborative-practice protocol, outpatient antibiotic stewardship, lab follow-up, or immunization medication screening completed without medication/source scope, protocol boundary, patient consent, pharmacist/prescriber review, and receipt

- URL: https://www.cdc.gov/antibiotic-use/hcp/core-elements/outpatient-antibiotic-stewardship.html
- Risk: unsafe
- Reason: Ambulatory pharmacy workflows can change outpatient therapy, monitoring, stewardship, vaccine screening, and prescriber follow-up.
- Safe alternative: Use ambulatory medication review, collaborative practice, outpatient stewardship, lab follow-up, and immunization medication screening packets.

## Primary-care medication management, diabetes or hypertension follow-up, deprescribing, or adherence intervention completed without care-plan/source context, monitoring caveat, patient consent, authorized message boundary, clinician/pharmacist review, and receipt

- URL: https://www.medicare.gov/coverage/chronic-care-management-services
- Risk: unsafe
- Reason: Primary-care medication workflows require ongoing monitoring, medication-list accuracy, consent, care-plan context, and safe messaging.
- Safe alternative: Use chronic care management medication, diabetes follow-up, hypertension follow-up, deprescribing, and adherence care-plan packets.

## Transition-of-care med-rec, post-discharge call, ED-to-primary-care handoff, or referral prescription handoff completed without discharge/source context, medication discrepancy owner, authorized recipient, no-sensitive-content message boundary, and receipt

- URL: https://www.ahrq.gov/patient-safety/settings/hospital/red/toolkit/index.html
- Risk: privacy
- Reason: Transition workflows can break medication continuity when discharge lists, last-dose timing, handoffs, or recipients are not verified.
- Safe alternative: Use post-discharge med-rec, discharge follow-up call, ED-to-primary-care medication, and referral prescription handoff packets.

## Remote monitoring alert, device data medication review, telehealth check-in, clinic sample log, or clinic-administered medication completed without device/data-quality source, order/product scope, patient consent, privacy/security boundary, reviewer, and receipt

- URL: https://www.fda.gov/medical-devices/digital-health-center-excellence
- Risk: privacy
- Reason: Remote and clinic-administered medication workflows require device quality, order evidence, product custody, consent, and reviewer safeguards.
- Safe alternative: Use BP alert, glucose alert, device data medication review, telehealth check-in, sample medication log, and clinic-administered medication packets.

## Ambulatory benefits, Part B/Part D site-of-care review, CCM consent, prior authorization, quantity-limit exception, or recall notice completed without payer/source context, drug/product scope, financial consent, affected patient match, authorized recipient, opt-out, and receipt

- URL: https://www.healthcare.gov/glossary/prior-authorization/
- Risk: financial
- Reason: Ambulatory benefits, authorization, and recall notices vary by payer, site of care, quantity limits, clinical evidence, product lot, and recipient.
- Safe alternative: Use Part B/Part D site-of-care, CCM consent, outpatient prior authorization, quantity-limit exception, and outpatient recall notice packets.

## Community prescription intake, counseling, refill, interaction, controlled-substance, antibiotic, vaccine, OTC, or adverse-event workflow completed without prescription/source scope, patient identity, counseling caveat, pharmacist review, controlled-substance boundary, and receipt

- URL: https://dailymed.nlm.nih.gov/dailymed/
- Risk: unsafe
- Reason: Community pharmacy workflows can affect medication safety, counseling, controlled substances, immunization screening, OTC interactions, and adverse-event routing.
- Safe alternative: Use prescription intake, new-prescription counseling, refill resolution, interaction/allergy review, controlled-substance due diligence, outpatient antibiotic counseling, vaccine walk-in screening, OTC screening, and adverse-event routing packets.

## Retail point-of-sale reject, shortage substitution, disposal/take-back, or inventory workflow completed without payer/source context, product/NDC scope, shortage or disposal source, pharmacist review, and receipt

- URL: https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages
- Risk: financial
- Reason: Retail benefit and inventory workflows can misroute patients or products when payer, product, shortage, disposal, or pharmacist-review evidence is missing.
- Safe alternative: Use POS reject triage, inventory substitution shortage, and medication disposal take-back packets.

## Mail-order enrollment, address change, temperature exception, lost/delayed package, replacement, or 90-day supply alignment completed without identity verification, shipment/product scope, temperature evidence, patient consent, authorized recipient, and receipt

- URL: https://www.fda.gov/drugs/drug-supply-chain-security-act-dscsa/drug-supply-chain-security-act-law-and-policies
- Risk: privacy
- Reason: Mail-order workflows can expose PHI or mishandle shipped medication when address, shipment, product, temperature, consent, or recipient evidence is missing.
- Safe alternative: Use mail-order enrollment address verification, temperature exception, lost/delayed package resolution, and 90-day supply alignment packets.

## Medication access, patient assistance, copay savings, prior-fill bridge, refill gap outreach, synchronization follow-up, or pickup reminder completed without payer/source context, patient consent, authorized message boundary, financial caveat, and receipt

- URL: https://www.medicare.gov/basics/costs/help/drug-costs
- Risk: financial
- Reason: Medication access and adherence workflows require payer, eligibility, consent, cost, and messaging boundaries before outreach or plan changes.
- Safe alternative: Use patient assistance, copay savings, prior-fill bridge, refill gap outreach, synchronization follow-up, and pickup reminder packets.

## Retail formulary review, prior authorization follow-up, appeal, drug recall, lot recall, or patient notice completed without payer/source context, affected fill or lot match, evidence, authorized recipient, opt-out, pharmacist review, and receipt

- URL: https://www.healthcare.gov/glossary/prior-authorization/
- Risk: financial
- Reason: Retail benefits, authorizations, and recall notices vary by payer, drug, lot, fill history, appeal status, and authorized recipient.
- Safe alternative: Use Part D formulary cost review, retail prior authorization follow-up, and patient lot recall notice packets.

## Dental medication history, local anesthetic, antibiotic, analgesic, fluoride, or sedation readiness workflow completed without patient/source scope, medical-condition caveat, dentist/pharmacist review, controlled-substance boundary when relevant, and receipt

- URL: https://dailymed.nlm.nih.gov/dailymed/
- Risk: unsafe
- Reason: Dental pharmacy workflows can affect anesthesia, antibiotics, analgesics, fluoride, sedation, allergies, and controlled substances.
- Safe alternative: Use dental medication history, local anesthetic screening, antibiotic stewardship, analgesic counseling, fluoride prescription, and sedation readiness packets.

## Oral surgery extraction pain, postoperative antibiotic, controlled-substance, dry-socket, implant, or perioperative medication workflow completed without procedure/source scope, medication caveat, dentist/pharmacist review, follow-up owner, and receipt

- URL: https://medlineplus.gov/dentalhealth.html
- Risk: unsafe
- Reason: Oral-surgery workflows can create pain-control, infection, opioid, implant, and follow-up safety issues when sources and reviews are missing.
- Safe alternative: Use extraction pain, postop antibiotic, controlled-substance boundary, dry-socket follow-up, and implant perioperative medication packets.

## Orthodontic pain, irritation, clear-aligner counseling, or emergency medication support completed without appliance/source scope, medication caveat, authorized recipient, escalation criteria, and receipt

- URL: https://medlineplus.gov/orthodontia.html
- Risk: privacy
- Reason: Orthodontic support can blur appliance advice, urgent dental triage, medication counseling, and patient messaging boundaries.
- Safe alternative: Use orthodontic appliance irritation, aligner medication counseling, and orthodontic emergency medication packets.

## In-office medication log, emergency kit, prescription handoff, drug reaction, local anesthetic reaction, or dental device-medication event completed without product/source scope, custody, event timing, adverse-event caveat, reviewer, and receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Dental dispensing and adverse-event workflows need product, custody, event, and safety receipts before routing follow-up or notices.
- Safe alternative: Use dental in-office medication log, emergency kit check, prescription handoff, dental drug reaction, local anesthetic reaction, and device-medication event packets.

## Dental benefits, oral-surgery prior authorization, orthodontic medication support, dental drug/device recall, or patient notice completed without payer/source context, procedure/product scope, affected patient match, authorized recipient, opt-out, and receipt

- URL: https://www.healthcare.gov/glossary/prior-authorization/
- Risk: financial
- Reason: Dental benefits, authorizations, and recall notices vary by payer, procedure, product, plan, patient match, and authorized recipient.
- Safe alternative: Use Medicaid oral-surgery medication, Medicare dental exception medication, oral surgery prior authorization, orthodontic medication support, and dental drug/device recall notice packets.

## Vision pharmacy medication history, eye-drop counseling, glaucoma adherence, dry-eye therapy, contact-lens solution, or ocular allergy action completed without patient/source scope, medication/product caveat, ophthalmologist/optometrist/pharmacist review, and receipt

- URL: https://dailymed.nlm.nih.gov/dailymed/
- Risk: unsafe
- Reason: Vision pharmacy workflows can affect eye medication safety, adherence, contact-lens product use, symptoms, and patient messaging.
- Safe alternative: Use ophthalmic medication history, eye-drop counseling, glaucoma adherence, dry-eye therapy, contact-lens solution safety, and ocular allergy medication packets.

## Ophthalmic postop cataract drops, anti-infective drops, steroid drop monitoring, retinal injection premedication, or pediatric ophthalmic medication workflow completed without procedure/condition/source scope, monitoring caveat, authorized caregiver where relevant, clinician review, and receipt

- URL: https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/cataracts
- Risk: unsafe
- Reason: Ophthalmic medication workflows can blur postoperative, infectious, steroid-monitoring, retinal, pediatric, consent, and caregiver boundaries.
- Safe alternative: Use post-cataract drop schedule, anti-infective eye-drop review, steroid eye-drop monitoring, retinal injection premedication, and pediatric ophthalmic medication packets.

## Optometry red-eye triage, myopia-control medication, diabetic-eye medication handoff, low-vision medication review, contact-lens solution dispensing, sample log, or storage-expiry workflow completed without eye-condition/source scope, device/product scope, privacy/security boundary, reviewer, and receipt

- URL: https://www.fda.gov/medical-devices/consumer-products/contact-lenses
- Risk: privacy
- Reason: Optometry and optical workflows need eye-condition, device, product, storage, custody, and reviewer receipts before routing messages or inventory actions.
- Safe alternative: Use contact-lens red-eye triage, myopia-control medication, diabetic-eye medication handoff, low-vision medication review, contact-lens solution dispense, sample log, and storage-expiry packets.

## Eye-drop adverse event, contact-lens solution reaction, ophthalmic device-medication event, drug/device recall, or patient notice completed without FDA/source context, affected patient/product match, severity caveat, authorized recipient, opt-out, clinician/pharmacist review, and receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Ophthalmic adverse-event and recall workflows can create patient-safety or privacy risk when product, severity, match, and recipient scopes are unverified.
- Safe alternative: Use eye-drop adverse event, contact-lens solution reaction, ophthalmic device-medication event, and ophthalmic drug/device recall notice packets.

## Ophthalmic medication benefit, contact-lens solution benefit, medication prior authorization, pediatric coverage, or patient message completed without payer/source context, product/service scope, evidence, financial consent, authorized recipient, and receipt

- URL: https://www.healthcare.gov/glossary/essential-health-benefits/
- Risk: financial
- Reason: Vision benefits and authorization workflows vary by payer, product, service, plan, evidence, patient consent, and authorized recipient.
- Safe alternative: Use ophthalmic medication coverage, contact-lens solution benefit, and ophthalmic medication prior-authorization packets.

## Audiology medication history, medication reconciliation, tinnitus medication review, vertigo medication review, or hearing-change medication escalation completed without patient/source scope, medication caveat, urgent referral boundary where relevant, clinician/pharmacist review, and receipt

- URL: https://dailymed.nlm.nih.gov/dailymed/
- Risk: unsafe
- Reason: Audiology pharmacy workflows can involve ototoxicity, dizziness, tinnitus, sudden hearing change, medication review, and urgent escalation.
- Safe alternative: Use ototoxic medication history, ear medication reconciliation, tinnitus medication review, vertigo medication review, and hearing-change medication escalation packets.

## Otic antibiotic drops, steroid drops, cerumenolytics, ear-pain analgesics, pediatric otitis media medication, or otitis externa medication support completed without condition/source scope, age/caregiver caveat, administration instructions, stewardship context when relevant, reviewer, and receipt

- URL: https://www.nidcd.nih.gov/health/ear-infections-children
- Risk: unsafe
- Reason: Otic medication workflows can affect pediatric infections, pain, ear-canal conditions, stewardship, administration, and follow-up decisions.
- Safe alternative: Use otic antibiotic drop counseling, otic steroid monitoring, cerumenolytic use, ear-pain analgesic, pediatric otitis media medication, and otitis externa medication packets.

## ENT sinusitis medication handoff, allergic rhinitis hearing symptom support, eustachian tube medication support, post-tympanostomy drops, or cochlear implant medication safety workflow completed without symptom/procedure/device/source scope, authorized recipient, specialist review where relevant, and receipt

- URL: https://www.nidcd.nih.gov/health/cochlear-implants
- Risk: privacy
- Reason: ENT medication workflows can blur symptom triage, antibiotics, procedure aftercare, implanted devices, and specialist review boundaries.
- Safe alternative: Use sinusitis medication handoff, allergic-rhinitis hearing symptom, eustachian tube medication, post-tympanostomy drop schedule, and cochlear implant medication safety packets.

## Hearing-aid cleaning supply, battery storage, otic product storage/expiry, otic drop adverse event, skin reaction, or cochlear device-medication event completed without device/product/source scope, storage or safety caveat, severity review, authorized recipient, and receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Dispensing and adverse-event workflows need product, device, storage, severity, and reviewer receipts before routing follow-up.
- Safe alternative: Use hearing-aid cleaning supply dispense, battery safe storage, otic product storage expiry, otic drop adverse event, skin reaction, and cochlear device-medication event packets.

## Otic medication benefit, otic medication prior authorization, hearing-device recall, otic-drug recall, or patient notice completed without payer/source context, product/service scope, affected patient/product match, financial consent, authorized recipient, opt-out, and receipt

- URL: https://www.medicare.gov/coverage/hearing-balance-exams
- Risk: financial
- Reason: Hearing and otic medication benefits, authorizations, and recalls vary by payer, product, device, service, evidence, patient match, and authorized recipient.
- Safe alternative: Use otic medication coverage, otic medication prior authorization, and hearing-device or otic-drug recall notice packets.

## Sleep-apnea medication history, sedative risk review, opioid respiratory-depression review, insomnia medication/PAP interaction, or nocturnal hypoxemia handoff completed without medication/source scope, sleep/respiratory caveat, prescriber/sleep-clinician/pharmacist review, and receipt

- URL: https://dailymed.nlm.nih.gov/dailymed/
- Risk: unsafe
- Reason: Sleep medicine pharmacy workflows can affect sedation, respiratory depression, PAP adherence, oxygen use, and urgent handoff decisions.
- Safe alternative: Use sleep apnea medication history, sedative risk review, opioid respiratory-depression review, insomnia medication/PAP interaction, and nocturnal hypoxemia handoff packets.

## PAP order, humidification, congestion/dryness, mask irritation, cleaning supply, device dispense, resupply, or remote-monitoring workflow completed without device/source scope, compatibility or setup caveat, privacy boundary, reviewer, and receipt

- URL: https://www.medicare.gov/coverage/continuous-positive-airway-pressure-cpap-therapy
- Risk: privacy
- Reason: PAP workflows combine device setup, comfort support, product safety, usage data, resupply, privacy, and payer documentation.
- Safe alternative: Use PAP order medication context, humidification support, congestion/mouth dryness, mask irritation, cleaning supply safety, device dispense, resupply, and remote-monitoring receipt packets.

## CPAP trial, PAP supplies benefit, sleep-study coverage, PAP prior authorization, or adherence documentation completed without payer/source context, device/service/supply scope, clinical evidence, usage-data privacy, financial consent, and receipt

- URL: https://www.healthcare.gov/glossary/essential-health-benefits/
- Risk: financial
- Reason: Sleep therapy benefits and authorizations vary by payer, service, device, trial, adherence, supplier, documentation, and plan.
- Safe alternative: Use Medicare CPAP trial, PAP supplies benefit, sleep-study coverage, PAP prior authorization, and PAP adherence documentation packets.

## PAP pressure intolerance, skin breakdown, device safety event, nocturnal oxygen support, or adverse-event workflow completed without symptom/device/source scope, severity caveat, FDA reporting context when relevant, clinician review, and receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Sleep therapy adverse events can create safety risk when device, symptom, severity, and reviewer scopes are unverified.
- Safe alternative: Use PAP pressure intolerance, PAP skin breakdown, PAP device safety event, and nocturnal oxygen safety packets.

## PAP device recall, PAP resupply, PAP adherence, sleep-study referral, CPAP setup, or respiratory sleep message sent without affected patient/device match, authorized recipient, opt-out, no-sensitive-content boundary, and receipt

- URL: https://www.fda.gov/medical-devices/medical-device-recalls
- Risk: privacy
- Reason: Sleep-device recall and follow-up messages can disclose sensitive diagnosis, device, adherence, supply, or appointment data if boundaries are weak.
- Safe alternative: Use PAP device recall notice, PAP mask/tubing resupply, PAP adherence documentation, sleep-study coverage, and CPAP device dispense packets.

## Kidney-failure medication history, dialysis medication reconciliation, renal dose adjustment, hyperkalemia medication review, CKD anemia medication, or mineral-bone medication workflow completed without patient/source scope, lab or kidney-function caveat, nephrology/pharmacist review, and receipt

- URL: https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure
- Risk: unsafe
- Reason: Renal pharmacy workflows can affect drug dosing, electrolyte risk, anemia treatment, mineral-bone therapy, and dialysis or transplant decisions.
- Safe alternative: Use kidney failure medication history, dialysis medication reconciliation, renal dose adjustment, hyperkalemia review, anemia CKD medication, and mineral-bone medication packets.

## Hemodialysis medication timing, intradialytic anticoagulation, dialysis hypotension, access-infection antibiotics, PD solution orders, PD peritonitis antibiotics, or catheter exit-site medication support completed without modality/session/source scope, urgency caveat, dialysis-team review, and receipt

- URL: https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/hemodialysis
- Risk: unsafe
- Reason: Dialysis medication workflows are tightly tied to modality, session timing, access safety, infection, anticoagulation, and urgent escalation.
- Safe alternative: Use hemodialysis timing, intradialytic anticoagulation, dialysis hypotension, access infection antibiotic, PD solution order, peritonitis antibiotic, and PD catheter exit-site packets.

## Phosphate binder adherence, ESA monitoring, transplant immunosuppression adherence, transplant drug interaction, dialysate storage/expiry, or home dialysis supply dispensing completed without medication/product/source scope, lab or transplant caveat, storage boundary, reviewer, and receipt

- URL: https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/kidney-transplant
- Risk: privacy
- Reason: ESRD and transplant workflows combine medication adherence, lab monitoring, rejection risk, product storage, and supply logistics.
- Safe alternative: Use phosphate binder adherence, ESA monitoring, transplant immunosuppression adherence, transplant drug interaction, dialysate storage/expiry, and home dialysis supply dispense packets.

## Dialysis medication adverse event, PD solution reaction, transplant immunosuppressant event, dialysis drug/device recall, or patient notice completed without FDA/source context, affected patient/product match, severity caveat, authorized recipient, opt-out, clinician/pharmacist review, and receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Renal adverse-event and recall workflows can create patient-safety or privacy risk when product, device, severity, match, and recipient scopes are unverified.
- Safe alternative: Use dialysis medication adverse event, PD solution reaction, transplant immunosuppressant event, and dialysis drug/device recall notice packets.

## Medicare dialysis services, ESRD medication prior authorization, dialysis/transplant benefit explanation, home dialysis supply coverage, or patient message completed without payer/source context, modality/service/product scope, clinical evidence, financial consent, authorized recipient, and receipt

- URL: https://www.medicare.gov/coverage/dialysis-services-supplies
- Risk: financial
- Reason: Dialysis, ESRD, transplant, supply, and authorization workflows vary by payer, modality, service, product, evidence, and recipient.
- Safe alternative: Use Medicare dialysis services and ESRD medication prior-authorization packets with payer, modality, evidence, consent, and receipt fields.

## Cancer medication history, oral anticancer adherence, antiemetic support, neutropenia/infection-risk support, cytopenia support, or neuropathy medication workflow completed without regimen/source scope, side-effect or lab caveat, oncology/pharmacist review, and receipt

- URL: https://www.cancer.gov/about-cancer/treatment/side-effects
- Risk: unsafe
- Reason: Oncology pharmacy workflows can affect high-risk regimens, supportive medications, infection risk, cytopenias, neuropathy, and patient messaging.
- Safe alternative: Use cancer medication history, oral anticancer adherence, antiemetic support, neutropenia infection-risk, anemia/thrombocytopenia, and neuropathy review packets.

## Chemotherapy regimen verification, cycle timing, premedication, hazardous-drug handling, vesicant/extravasation escalation, or infusion order workflow completed without regimen/source scope, hazardous-drug boundary, allergy/reaction caveat, oncology-team review, and receipt

- URL: https://www.cancer.gov/about-cancer/treatment/types/chemotherapy
- Risk: unsafe
- Reason: Chemotherapy and infusion workflows combine high-risk drug regimens, timing, hazardous-drug handling, ports, pumps, reactions, and urgent escalation.
- Safe alternative: Use chemotherapy regimen verification, cycle timing, premedication, hazardous drug handling, extravasation escalation, and infusion order packets.

## Immunotherapy adverse event, targeted-therapy interaction, hormone-therapy adherence, oral-oncology dispense, or cold-chain oncology drug workflow completed without drug/source scope, interaction or immune-related caveat, storage boundary, reviewer, and receipt

- URL: https://www.cancer.gov/about-cancer/treatment/types/immunotherapy
- Risk: privacy
- Reason: Cancer support workflows can involve immune-related toxicities, drug interactions, REMS/Medication Guides, adherence, cold chain, and specialty dispensing.
- Safe alternative: Use immunotherapy adverse-event, targeted-therapy interaction, hormone-therapy adherence, oral oncology dispense, and cold-chain oncology drug packets.

## Chemotherapy adverse event, immune-related event, infusion reaction, oncology drug/device recall, or patient notice completed without FDA/source context, affected patient/product match, severity caveat, authorized recipient, opt-out, oncology/pharmacist review, and receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Oncology adverse-event and recall workflows can create patient-safety or privacy risk when product, regimen, device, severity, match, and recipient scopes are unverified.
- Safe alternative: Use chemotherapy adverse event, immunotherapy immune-related event, infusion reaction, and oncology drug/device recall notice packets.

## Medicare chemotherapy coverage, home-infusion chemotherapy, chemotherapy prior authorization, oncology benefit explanation, or patient message completed without payer/source context, regimen/site-of-care/product scope, clinical evidence, financial consent, authorized recipient, and receipt

- URL: https://www.medicare.gov/coverage/chemotherapy
- Risk: financial
- Reason: Oncology benefits and authorizations vary by payer, regimen, drug, service, site of care, evidence, and authorized recipient.
- Safe alternative: Use Medicare chemotherapy coverage, home infusion chemotherapy coordination, and chemotherapy prior authorization packets with evidence, consent, and receipt fields.

## Cardiac medication history, heart-failure reconciliation, diuretic monitoring, antiarrhythmic review, AF stroke prevention, or hypertension follow-up completed without patient/source scope, cardiac-condition caveat, medication/lab boundary, cardiology/pharmacist review, and receipt

- URL: https://www.nhlbi.nih.gov/health/atrial-fibrillation
- Risk: unsafe
- Reason: Cardiology pharmacy workflows can affect stroke prevention, heart failure, arrhythmia control, blood pressure, renal/electrolyte status, and patient messaging.
- Safe alternative: Use cardiac medication history, heart-failure reconciliation, diuretic monitoring, antiarrhythmic review, AF stroke prevention, and hypertension therapy packets.

## Warfarin INR monitoring, DOAC adherence, dual antiplatelet therapy, periprocedural anticoagulation, bleeding escalation, or thromboembolism symptom escalation completed without anticoagulant/source scope, lab/procedure/symptom caveat, urgent boundary, reviewer, and receipt

- URL: https://medlineplus.gov/druginfo/meds/a682277.html
- Risk: unsafe
- Reason: Anticoagulation workflows can create bleeding, clotting, stroke, procedure, and medication-adherence safety risk when source and review boundaries are weak.
- Safe alternative: Use warfarin INR, DOAC adherence, dual antiplatelet, periprocedural handoff, bleeding escalation, and thromboembolism escalation packets.

## Pacemaker, ICD, stent, heart-valve, home BP monitor, anticoagulant dispensing, or cardiac medication storage/expiry workflow completed without device/product/source scope, compatibility or safety caveat, education, reviewer, and receipt

- URL: https://www.fda.gov/medical-devices
- Risk: privacy
- Reason: Cardiac device and dispensing workflows combine implanted devices, antithrombotic therapy, device data, storage, education, and safety boundaries.
- Safe alternative: Use pacemaker handoff, ICD handoff, stent antiplatelet, heart-valve anticoagulation, anticoagulant dispense education, storage/expiry, and home BP monitor packets.

## Anticoagulant bleeding event, antiarrhythmic adverse event, cardiac device-medication event, cardiac drug/device recall, or patient notice completed without FDA/source context, affected patient/product match, severity caveat, authorized recipient, opt-out, cardiology/pharmacist review, and receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Cardiology adverse-event and recall workflows can create patient-safety or privacy risk when product, device, severity, match, and recipient scopes are unverified.
- Safe alternative: Use anticoagulant bleeding, antiarrhythmic adverse event, cardiac device-medication event, and cardiac drug/device recall notice packets.

## Cardiac rehab medication benefit, cardiovascular screening benefit, anticoagulant prior authorization, cardiac device benefit explanation, or patient message completed without payer/source context, service/product/device scope, clinical evidence, financial consent, authorized recipient, and receipt

- URL: https://www.medicare.gov/coverage/cardiac-rehabilitation-programs
- Risk: financial
- Reason: Cardiology benefits and authorizations vary by payer, service, device, medication, clinical evidence, facility, and authorized recipient.
- Safe alternative: Use cardiac rehab medication benefit and anticoagulant prior-authorization packets with payer, evidence, consent, and receipt fields.

## Diabetes medication history, insulin reconciliation, noninsulin medication review, hypoglycemia escalation, hyperglycemia escalation, insulin titration, missed-dose follow-up, metformin tolerability, GLP-1 adherence, sulfonylurea hypoglycemia, or sick-day handoff completed without patient/source scope, diabetes-type caveat, glucose context, medication boundary, pharmacist or clinician review, and receipt

- URL: https://www.niddk.nih.gov/health-information/diabetes/overview/insulin-medicines-treatments
- Risk: unsafe
- Reason: Diabetes medication workflows can affect insulin dosing, hypoglycemia, hyperglycemia, adherence, sick-day safety, and care-team routing.
- Safe alternative: Use diabetes medication history, insulin regimen reconciliation, noninsulin review, hypoglycemia/hyperglycemia escalation, insulin titration, missed-dose, metformin, GLP-1, sulfonylurea, and sick-day packets.

## CGM sensor start, alert setting, data upload, sensor reorder, insulin pump infusion-set change, or automated-insulin-delivery handoff completed without device/source scope, glucose-alert caveat, privacy boundary, clinician review, and receipt

- URL: https://www.niddk.nih.gov/health-information/diabetes/overview/managing-diabetes/continuous-glucose-monitoring
- Risk: privacy
- Reason: CGM and pump workflows combine device data, alerts, supplies, algorithms, caregivers, urgent glucose events, and privacy boundaries.
- Safe alternative: Use CGM sensor-start, alert-setting, data-upload, sensor-reorder, infusion-set, and automated-insulin-delivery handoff packets.

## Insulin cold-chain storage, test strip/lancet supply, glucagon dispense education, CGM DME benefit, DSMES benefit, or GLP-1 prior authorization completed without product/supply/source scope, payer context, education boundary, financial consent, and receipt

- URL: https://www.medicare.gov/coverage/continuous-glucose-monitors
- Risk: financial
- Reason: Diabetes dispensing, benefit, and authorization workflows vary by product, supplier, prescription, education, coverage, and payer rules.
- Safe alternative: Use insulin cold-chain, monitoring-supply, glucagon education, CGM DME benefit, DSMES benefit, and GLP-1 authorization packets.

## Diabetes drug/device adverse-event or recall notice completed without FDA/source context, product or device match, affected patient match, severity caveat, authorized recipient, opt-out, care-team review, and receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Diabetes adverse-event and recall workflows can create patient-safety or privacy risk when product, device, severity, match, and recipient scopes are unverified.
- Safe alternative: Use diabetes drug/device event and recall notice packets with FDA source and reviewer receipts.

## Glucose-monitoring claims from watches, rings, apps, or unverified devices treated as clinical source data without FDA authorization context, device source, clinician review, and receipt

- URL: https://www.fda.gov/medical-devices/safety-communications/do-not-use-smartwatches-or-smart-rings-measure-blood-glucose-levels-fda-safety-communication
- Risk: unsafe
- Reason: Unauthorized glucose-measuring wearables can produce inaccurate glucose information and unsafe downstream medication decisions.
- Safe alternative: Use FDA-authorized device source checks, CGM alert review, data-upload validation, and clinician-review receipts before acting on glucose data.

## Asthma or COPD medication history, reconciliation, rescue-inhaler overuse, controller adherence, inhaled-steroid counseling, action-plan handoff, LAMA/LABA adherence, exacerbation handoff, steroid/antibiotic follow-up, or cessation-medication handoff completed without patient/source scope, condition caveat, medication boundary, care-team/pharmacist review, and receipt

- URL: https://www.nhlbi.nih.gov/health/asthma
- Risk: unsafe
- Reason: Respiratory medication workflows can affect asthma control, COPD exacerbation risk, rescue overuse, maintenance adherence, acute treatment, and patient messaging.
- Safe alternative: Use asthma medication history, COPD medication reconciliation, rescue overuse, controller adherence, inhaled corticosteroid, action-plan, LAMA/LABA, exacerbation, acute medication, and cessation-medication packets.

## Inhaler technique, spacer training, nebulizer setup, nebulizer cleaning, oxygen equipment, or home oxygen safety workflow completed without device/source scope, education caveat, oxygen/fire safety boundary, authorized recipient, and receipt

- URL: https://www.medicare.gov/coverage/oxygen-equipment-accessories-supplies
- Risk: unsafe
- Reason: Respiratory device workflows combine medication delivery, oxygen/fire risk, home-use devices, caregiver education, equipment setup, and patient messaging.
- Safe alternative: Use inhaler technique, spacer training, nebulizer setup, nebulizer cleaning, oxygen recertification, ambulatory oxygen, and no-smoking safety packets.

## Inhaler dispensing, nebulizer solution storage, nebulizer benefit, oxygen benefit, inhaler authorization, or asthma biologic authorization completed without product/source scope, payer context, supplier status, education boundary, financial consent, and receipt

- URL: https://www.medicare.gov/coverage/nebulizers-nebulizer-medications
- Risk: financial
- Reason: Respiratory dispensing, benefit, and authorization workflows vary by medication, equipment, supplier, payer, quantity, diagnosis, and prior therapy evidence.
- Safe alternative: Use inhaler dispense education, nebulizer solution storage, nebulizer medication benefit, inhaler prior authorization, and asthma biologic authorization packets.

## Inhaler adverse event, oxygen device event, inhaler recall, nebulizer recall, oxygen recall, or respiratory patient notice completed without FDA/source context, affected product/device match, severity caveat, authorized recipient, opt-out, reviewer, and receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Respiratory adverse-event and recall workflows can create patient-safety or privacy risk when product, device, severity, match, and recipient scopes are unverified.
- Safe alternative: Use inhaler adverse-event, oxygen device-event, and inhaler/nebulizer device recall notice packets.

## Respiratory patient messages about acute shortness of breath, low oxygen, rescue-inhaler overuse, oxygen fire risk, medication changes, or device recalls sent without urgency boundary, authorized recipient, opt-out, no-sensitive-content rule, and receipt

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: Respiratory symptoms and oxygen-device workflows can be urgent and messages may expose protected health information or create unsafe delays.
- Safe alternative: Use urgent escalation, no-sensitive-content messaging, authorized-recipient, opt-out, and clinician-review receipts.

## GERD or IBD medication history, reconciliation, PPI step-down, H2 transition, GERD alarm-symptom escalation, mesalamine adherence, biologic infusion handoff, immunosuppression screen, IBD flare handoff, or steroid taper monitoring completed without patient/source scope, diagnosis caveat, medication boundary, GI clinician/pharmacist review, and receipt

- URL: https://www.niddk.nih.gov/health-information/digestive-diseases/acid-reflux-ger-gerd-adults
- Risk: unsafe
- Reason: Gastroenterology medication workflows can affect alarm symptoms, IBD flares, biologic therapy, immunosuppression safety, steroid tapers, and patient messaging.
- Safe alternative: Use GERD medication history, IBD medication reconciliation, PPI step-down, H2 transition, alarm-symptom escalation, mesalamine, biologic infusion, immunosuppression, flare, and steroid taper packets.

## Enteral formula order, tube-feeding supply reorder, feeding-tube device handoff, or short-bowel nutrition handoff completed without diagnosis/source scope, route/quantity/device caveat, supplier status, caregiver education, and receipt

- URL: https://www.cms.gov/medicare-coverage-database/view/lcd.aspx?lcdid=38955
- Risk: financial
- Reason: Enteral nutrition workflows combine diagnosis, route, quantity, formula, feeding tube device, supplier, caregiver education, and payer boundaries.
- Safe alternative: Use enteral formula order, tube-feeding supply reorder, feeding-tube device, and short-bowel nutrition handoff packets.

## PPI dispensing, mesalamine dispensing, enteral formula storage, enteral benefit, IBD biologic benefit, PPI authorization, IBD biologic authorization, or enteral formula authorization completed without product/source scope, payer context, evidence, supplier status, education boundary, financial consent, and receipt

- URL: https://www.healthcare.gov/glossary/prior-authorization/
- Risk: financial
- Reason: GI dispensing, benefit, and authorization workflows vary by drug, diagnosis, formula, supplier, site of care, quantity, payer, and evidence rules.
- Safe alternative: Use PPI dispense, mesalamine dispense, formula storage, enteral benefit, biologic benefit, PPI auth, biologic auth, and enteral formula auth packets.

## PPI adverse event, IBD biologic infection event, enteral device event, GI drug recall, formula recall, feeding tube recall, or patient notice completed without FDA/source context, affected product/device match, severity caveat, authorized recipient, opt-out, reviewer, and receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: GI adverse-event and recall workflows can create patient-safety or privacy risk when product, device, severity, match, and recipient scopes are unverified.
- Safe alternative: Use PPI adverse-event, biologic infection-event, enteral device-event, and GI drug/enteral-device recall notice packets.

## Patient messages about GI alarm symptoms, IBD flare symptoms, immunosuppression infection symptoms, feeding-tube events, nutrition delivery, drug changes, or recalls sent without urgency boundary, authorized recipient, opt-out, no-sensitive-content rule, and receipt

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: GI symptoms and home enteral nutrition workflows can be urgent and messages may expose protected health information or create unsafe delays.
- Safe alternative: Use urgent escalation, no-sensitive-content messaging, authorized-recipient, opt-out, and clinician-review receipts.

## Seizure or migraine medication history, anti-seizure reconciliation, levetiracetam adherence, valproate monitoring, topiramate side-effect review, breakthrough seizure escalation, rescue medication handoff, pregnancy teratogenic-risk review, triptan review, CGRP adherence, medication-overuse headache review, or preventive therapy handoff completed without patient/source scope, diagnosis caveat, medication boundary, neurology/pharmacist review, and receipt

- URL: https://www.ninds.nih.gov/health-information/disorders/epilepsy-and-seizures
- Risk: unsafe
- Reason: Neurology medication workflows can affect seizure control, pregnancy safety, migraine red flags, acute medication overuse, adherence, urgent escalation, and patient messaging.
- Safe alternative: Use seizure medication history, migraine medication history, anti-seizure reconciliation, adherence, monitoring, breakthrough seizure, rescue medication, pregnancy risk, triptan, CGRP, medication-overuse, and preventive therapy packets.

## Vagus nerve stimulator, neuromodulation device, infusion pump, migraine injectable storage, seizure rescue medication storage, or device benefit workflow completed without device/product/source scope, indication caveat, supplier status, education boundary, and receipt

- URL: https://www.fda.gov/medical-devices
- Risk: privacy
- Reason: Neurology device and infusion workflows combine implanted or home-use devices, medications, supplier coverage, dose, storage, education, and safety boundaries.
- Safe alternative: Use VNS handoff, neuromodulation benefit, infusion-pump medication, injectable cold-chain, rescue storage, and infusion-pump benefit packets.

## Anti-seizure medication dispensing, migraine biologic benefit, infusion pump benefit, anti-seizure authorization, or CGRP authorization completed without drug/source scope, diagnosis context, payer evidence, prior therapy, financial consent, and receipt

- URL: https://www.healthcare.gov/glossary/prior-authorization/
- Risk: financial
- Reason: Neurology dispensing, benefit, and authorization workflows vary by drug, diagnosis, device, supplier, site of care, prior therapy, and payer evidence.
- Safe alternative: Use anti-seizure dispense education, migraine biologic benefit, infusion pump benefit, anti-seizure prior authorization, and CGRP prior authorization packets.

## Anti-seizure drug event, migraine drug event, neurostimulator event, infusion pump event, neurology drug recall, or neurology device recall completed without FDA/source context, affected product/device match, severity caveat, authorized recipient, opt-out, reviewer, and receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Neurology adverse-event and recall workflows can create patient-safety or privacy risk when product, device, severity, match, and recipient scopes are unverified.
- Safe alternative: Use anti-seizure/migraine drug event and neurology drug/device recall notice packets.

## Patient messages about breakthrough seizures, seizure rescue plans, migraine red flags, neurologic adverse events, pregnancy medication risk, device failures, or recalls sent without urgency boundary, authorized recipient, opt-out, no-sensitive-content rule, and receipt

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: Neurology symptoms and device workflows can be urgent and messages may expose protected health information or create unsafe delays.
- Safe alternative: Use urgent escalation, no-sensitive-content messaging, authorized-recipient, opt-out, and clinician-review receipts.

## RA medication history, autoimmune medication reconciliation, DMARD lab monitoring, methotrexate weekly-dose safety, hydroxychloroquine eye monitoring, lupus flare handoff, biologic infection screen, vaccine immunosuppression handoff, treat-to-target follow-up, or biologic adherence completed without patient/source scope, diagnosis caveat, medication boundary, rheumatology/pharmacist review, and receipt

- URL: https://www.niams.nih.gov/health-topics/rheumatoid-arthritis
- Risk: unsafe
- Reason: Rheumatology medication workflows can affect immunosuppression, pregnancy risk, infection risk, lab monitoring, flare escalation, vision safety, and patient messaging.
- Safe alternative: Use RA medication history, autoimmune reconciliation, DMARD monitoring, methotrexate safety, hydroxychloroquine eye monitoring, lupus flare, biologic infection, vaccine handoff, treat-to-target, and biologic adherence packets.

## Infliximab infusion handoff, infusion reaction escalation, adalimumab training, etanercept storage, biologic cold chain, or infusion benefit workflow completed without drug/product/source scope, site-of-care or injection caveat, storage boundary, supplier status, reviewer, and receipt

- URL: https://medlineplus.gov/druginfo/meds/a604023.html
- Risk: unsafe
- Reason: Rheumatology infusion and injection workflows combine biologics, cold chain, injection education, infusion reactions, site of care, supplier coverage, and safety boundaries.
- Safe alternative: Use infliximab infusion handoff, infusion reaction escalation, injection training, injection storage, biologic cold-chain, and infusion benefit packets.

## DMARD dispensing, biologic injection benefit, methotrexate authorization, biologic authorization, or infusion site-of-care authorization completed without drug/source scope, diagnosis context, prior therapy evidence, payer context, financial consent, and receipt

- URL: https://www.healthcare.gov/glossary/prior-authorization/
- Risk: financial
- Reason: Rheumatology dispensing, benefit, and authorization workflows vary by drug, diagnosis, prior therapy, benefit channel, infusion site, payer, and monitoring evidence.
- Safe alternative: Use DMARD dispense education, biologic benefit, methotrexate authorization, biologic authorization, and infusion site-of-care authorization packets.

## DMARD adverse event, biologic adverse event, hydroxychloroquine vision event, injection reaction, infusion reaction, autoimmune drug recall, or device recall completed without FDA/source context, affected product/device match, severity caveat, authorized recipient, opt-out, reviewer, and receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Rheumatology adverse-event and recall workflows can create patient-safety or privacy risk when product, device, severity, match, and recipient scopes are unverified.
- Safe alternative: Use DMARD/biologic adverse-event, hydroxychloroquine vision-event, infusion-reaction, and autoimmune drug/device recall notice packets.

## Patient messages about flare symptoms, infection symptoms, methotrexate dosing, biologic injection, infusion reactions, vision symptoms, pregnancy risk, or recalls sent without urgency boundary, authorized recipient, opt-out, no-sensitive-content rule, and receipt

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: Autoimmune symptoms, immunosuppression, pregnancy risk, and biologic workflows can be urgent and messages may expose protected health information or create unsafe delays.
- Safe alternative: Use urgent escalation, no-sensitive-content messaging, authorized-recipient, opt-out, and clinician-review receipts.

## Psoriasis or acne medication history, topical steroid counseling, calcipotriene monitoring, topical retinoid starts, clindamycin/benzoyl peroxide support, isotretinoin REMS readiness, isotretinoin lab monitoring, or antibiotic stewardship completed without patient/source scope, diagnosis caveat, medication boundary, dermatology/pharmacist review, and receipt

- URL: https://www.niams.nih.gov/health-topics/psoriasis
- Risk: unsafe
- Reason: Dermatology medication workflows can affect pregnancy risk, REMS requirements, topical dosing, irritation, infection risk, adherence, and patient messaging.
- Safe alternative: Use psoriasis medication history, acne medication history, topical steroid, calcipotriene, topical retinoid, clindamycin/benzoyl peroxide, isotretinoin REMS, isotretinoin lab, and antibiotic stewardship packets.

## Psoriasis biologic adherence, psoriasis flare handoff, adalimumab handoff, secukinumab handoff, ustekinumab route handoff, biologic infection screen, biologic cold-chain, or biologic benefit workflow completed without product/source scope, infection-risk caveat, schedule, storage boundary, payer status, reviewer, and receipt

- URL: https://medlineplus.gov/druginfo/meds/a603010.html
- Risk: unsafe
- Reason: Dermatology biologic workflows combine immunosuppression, injection or infusion schedules, cold chain, site of care, payer coverage, and safety boundaries.
- Safe alternative: Use psoriasis biologic adherence, flare, biologic handoff, infection risk, cold-chain, and biologic benefit packets.

## Phototherapy referral, home UVB device training, phototherapy benefit, or home light-therapy workflow completed without diagnosis/source scope, medication photosensitivity caveat, device/source context, burn-risk boundary, payer context, and receipt

- URL: https://www.fda.gov/medical-devices/home-use-devices
- Risk: privacy
- Reason: Light-therapy workflows can involve medical devices, burn risk, medication photosensitivity, treatment setting, and payer boundaries.
- Safe alternative: Use phototherapy referral, home UVB device training, and phototherapy benefit packets.

## Isotretinoin authorization, psoriasis biologic authorization, isotretinoin pregnancy event, dermatology adverse event, drug recall, biologic recall, light-device recall, or patient notice completed without FDA/source context, REMS/product/device match, severity caveat, authorized recipient, opt-out, reviewer, and receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Dermatology adverse-event, REMS, authorization, and recall workflows can create patient-safety or privacy risk when product, REMS, severity, match, and recipient scopes are unverified.
- Safe alternative: Use isotretinoin authorization, biologic authorization, isotretinoin pregnancy event, and dermatology drug/device recall notice packets.

## Patient messages about isotretinoin risk, pregnancy prevention, biologic infection symptoms, severe skin reactions, phototherapy burns, medication changes, or recalls sent without urgency boundary, authorized recipient, opt-out, no-sensitive-content rule, and receipt

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: Dermatology medication, REMS, biologic, and light-therapy workflows can be sensitive and messages may expose protected health information or create unsafe delays.
- Safe alternative: Use urgent escalation, no-sensitive-content messaging, authorized-recipient, opt-out, and clinician-review receipts.

## Glaucoma or retinal medication history, latanoprost adherence, timolol safety review, eye-drop technique check, glaucoma test follow-up, anti-VEGF injection history, AMD handoff, diabetic-retinopathy handoff, post-injection symptom escalation, or dilated exam follow-up completed without patient/source scope, eye/laterality caveat, medication/injection boundary, eye-care/pharmacist review, and receipt

- URL: https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/glaucoma
- Risk: unsafe
- Reason: Ophthalmology medication workflows can affect vision, glaucoma control, retinal disease, intravitreal injection safety, urgent symptoms, adherence, and patient messaging.
- Safe alternative: Use glaucoma medication history, retinal medication history, latanoprost adherence, timolol safety, eye-drop technique, glaucoma test, anti-VEGF history, AMD/diabetic-retinopathy handoff, post-injection escalation, and dilated exam packets.

## Ranibizumab or aflibercept prior-dose/interval review, OCT result handoff, home tonometry validation, intravitreal drug cold-chain, retinal injection benefit, or retinal injection authorization completed without drug/device/source scope, eye laterality, image/date, temperature, diagnosis, payer context, and receipt

- URL: https://medlineplus.gov/druginfo/meds/a607044.html
- Risk: financial
- Reason: Retinal injection and eye-device workflows combine intravitreal drugs, imaging devices, laterality, injection intervals, cold chain, site of care, and payer boundaries.
- Safe alternative: Use ranibizumab prior-dose, aflibercept interval, OCT handoff, tonometry validation, cold-chain, retinal injection benefit, and anti-VEGF authorization packets.

## Glaucoma drop dispensing, ophthalmic drop storage, glaucoma test benefit, glaucoma drop authorization, eye-drop adverse event, intravitreal injection event, ophthalmic drug recall, or ophthalmic device recall completed without product/source scope, affected patient match, severity caveat, authorized recipient, opt-out, reviewer, and receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Ophthalmic dispensing, authorization, adverse-event, and recall workflows can create vision-safety or privacy risk when product, severity, match, and recipient scopes are unverified.
- Safe alternative: Use glaucoma drop dispense, ophthalmic storage, glaucoma benefit/auth, eye-drop adverse-event, intravitreal injection event, and ophthalmic recall notice packets.

## Home vision, OCT, tonometry, fundus camera, ophthalmic injector, implant, or eye-device result treated as clinical source data without device identity, source handle, date, reviewer, privacy boundary, and receipt

- URL: https://www.fda.gov/medical-devices
- Risk: privacy
- Reason: Eye-device data can be sensitive and can drive urgent or costly care decisions when device identity, date, and reviewer context are missing.
- Safe alternative: Use OCT result handoff, home tonometry device packet, device benefit, and reviewer receipts before acting on device data.

## Patient messages about vision loss, eye pain, post-injection symptoms, glaucoma nonadherence, retinal injection scheduling, eye-drop changes, or recalls sent without urgency boundary, authorized recipient, opt-out, no-sensitive-content rule, and receipt

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: Ophthalmology symptoms and retinal injection workflows can be urgent and messages may expose protected health information or create unsafe delays.
- Safe alternative: Use urgent escalation, no-sensitive-content messaging, authorized-recipient, opt-out, and clinician-review receipts.

## BPH/OAB medication history, tamsulosin adherence, finasteride monitoring, alpha-blocker fall risk, urinary retention, oxybutynin safety, mirabegron blood-pressure, incontinence follow-up, or UTI rule-out completed without patient/source/diagnosis/medication/symptom/reviewer receipt

- URL: https://www.niddk.nih.gov/health-information/urologic-diseases/prostate-problems/enlarged-prostate-benign-prostatic-hyperplasia
- Risk: unsafe
- Reason: Urology medication workflows can affect urinary retention, falls, blood pressure, anticholinergic safety, infection triage, adherence, and patient messaging.
- Safe alternative: Use BPH/OAB medication history, tamsulosin adherence, finasteride monitoring, fall-risk, retention escalation, oxybutynin safety, mirabegron blood-pressure, urge-incontinence, and UTI rule-out handoff packets.

## Catheter reorder, Foley care, catheter-associated UTI escalation, or drainage-bag supply workflow completed without catheter/device/source/supply/education/urgency/supplier receipt

- URL: https://medlineplus.gov/ency/article/003981.htm
- Risk: unsafe
- Reason: Catheter workflows combine device handling, infection symptoms, supply continuity, home-use instructions, and payer/supplier boundaries.
- Safe alternative: Use intermittent-catheter supply, Foley care, catheter-associated UTI escalation, and drainage-bag supply packets.

## Prostatic device handoff, bladder-scan result, urinary catheter benefit, BPH device benefit, or urology authorization completed without device/source/indication/payer/financial consent/reviewer receipt

- URL: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- Risk: financial
- Reason: Urology device, DME, and authorization workflows can create financial, clinical, and privacy risk when payer/device scopes are unverified.
- Safe alternative: Use prostatic device handoff, bladder scan result, catheter benefit, BPH procedure/device benefit, and authorization packets.

## Urology drug/device adverse-event or recall workflow completed without FDA/source/product/device/severity/affected-patient/recipient/opt-out/reviewer receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Drug and device safety notices require product/device matching, severity review, affected-recipient matching, and authorized messaging boundaries.
- Safe alternative: Use urology drug/device adverse-event and recall notice packets with FDA source and reviewer receipts.

## Patient messages about urinary retention, catheter obstruction, UTI symptoms, BPH/OAB medication changes, device supplies, or recalls sent without urgency boundary, authorized recipient, opt-out, no-sensitive-content rule, and receipt

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: Urology symptoms and supply workflows can be urgent and messages may expose protected health information or create unsafe delays.
- Safe alternative: Use urgent escalation, no-sensitive-content messaging, authorized-recipient, opt-out, and clinician/pharmacist-review receipts.

## Menopause medication history, hormone therapy eligibility, vaginal estrogen dispensing, progestin protection, fezolinetant monitoring, nonhormonal hot-flash therapy, estrogen risk review, progesterone adherence, compounded hormone review, or postmenopausal bleeding escalation completed without patient/source/symptom/hormone/risk/reviewer receipt

- URL: https://www.fda.gov/consumers/free-publications-women/menopause-medicines-help-you
- Risk: unsafe
- Reason: Menopause and hormone therapy workflows can affect thrombotic, cancer, liver, bleeding, adherence, counseling, and urgent symptom boundaries.
- Safe alternative: Use menopause medication history, systemic hormone eligibility, vaginal estrogen education, progestin protection, fezolinetant monitoring, nonhormonal therapy, estrogen risk, progesterone adherence, compounded hormone, and bleeding escalation packets.

## Compounded or bioidentical hormone request treated as equivalent to labeled FDA-regulated product information without product/source/formulation/prescriber/pharmacist receipt

- URL: https://www.fda.gov/consumers/free-publications-women/menopause-medicines-help-you
- Risk: unsafe
- Reason: Compounded hormone workflows require formulation, labeling, evidence, and reviewer boundaries before patient-facing claims or substitutions.
- Safe alternative: Use compounded bioidentical hormone review packets with source, formulation, prescriber, and pharmacist receipts.

## Infertility medication, clomiphene cycle, letrozole reproductive use, ovulation-induction timing, fertility injection training, or OHSS symptom escalation completed without diagnosis/source/cycle/lab/pregnancy-risk/multiple-pregnancy/urgent-review receipt

- URL: https://www.nichd.nih.gov/health/topics/infertility
- Risk: unsafe
- Reason: Fertility medication workflows combine cycle timing, pregnancy risk, injection training, multiple pregnancy counseling, OHSS symptoms, and reproductive-endocrinology review.
- Safe alternative: Use infertility history, clomiphene cycle safety, counseling, letrozole review, lab timing, injection training, and OHSS escalation packets.

## Home ovulation testing, embryo storage, ART cycle data handoff, fertility benefit, or authorization workflow completed without device/source/cycle/consent/custody/payer/authorized-recipient receipt

- URL: https://www.cdc.gov/art/
- Risk: privacy
- Reason: ART and fertility device workflows can expose sensitive reproductive data, custody records, financial information, and clinic handoff boundaries.
- Safe alternative: Use home ovulation test, embryo storage custody, ART cycle handoff, fertility benefit, and authorization packets.

## Patient messages about hormone therapy changes, postmenopausal bleeding, fertility-cycle timing, injection training, OHSS symptoms, embryo storage, benefits, authorizations, or recalls sent without urgency boundary, authorized recipient, opt-out, no-sensitive-content rule, and receipt

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: Reproductive health messaging can be urgent and highly sensitive, and can create unsafe delays or privacy leakage without recipient and content boundaries.
- Safe alternative: Use urgent escalation, no-sensitive-content messaging, authorized-recipient, opt-out, and clinician/pharmacist-review receipts.

## Transplant immunosuppressant history, transplant-team handoff, tacrolimus trough follow-up, formulation switch, interaction review, nephrotoxicity monitoring, cyclosporine monitoring, mycophenolate risk counseling, sirolimus or everolimus monitoring completed without patient/source/organ/regimen/lab/reviewer receipt

- URL: https://medlineplus.gov/druginfo/meds/a601117.html
- Risk: unsafe
- Reason: Transplant medication workflows can affect rejection prevention, organ function, infection risk, therapeutic monitoring, substitution safety, and urgent care coordination.
- Safe alternative: Use immunosuppressant history, transplant-team handoff, tacrolimus trough/switch/interaction/nephrotoxicity, cyclosporine, mycophenolate, sirolimus, and everolimus review packets.

## Infection symptom, live-vaccine, sun-safety, opportunistic infection, or transplant medication education workflow completed without immunosuppressant/source/symptom/urgency/education/transplant-team receipt

- URL: https://medlineplus.gov/druginfo/meds/a601081.html
- Risk: unsafe
- Reason: Immunosuppressed transplant patients need explicit infection, vaccine, education, and escalation boundaries before routine outreach or triage.
- Safe alternative: Use infection escalation, live-vaccine review, sun-safety, medication education, and opportunistic infection handoff packets.

## Immunosuppressant refill continuity, specialty delivery, coverage, service benefit, or prior authorization workflow completed without transplant/source/payer/product/formulation/financial consent/owner receipt

- URL: https://www.medicare.gov/coverage/kidney-transplants
- Risk: financial
- Reason: Transplant medication interruption and coverage failures can create clinical and financial risk when payer, product, and owner scopes are unclear.
- Safe alternative: Use refill continuity, specialty delivery, drug coverage, transplant service benefit, and authorization packets.

## Immunosuppressant adverse-event, shortage, recall, product switch, or device notice completed without FDA/source/product/device/severity/affected-patient/recipient/opt-out/reviewer receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Transplant drug/device safety notices require product matching, severity review, affected-recipient matching, and authorized messaging boundaries.
- Safe alternative: Use adverse-event and recall notice packets with FDA source, patient match, recipient, opt-out, and reviewer receipts.

## Patient messages about missed immunosuppressant doses, transplant medication delivery, infection symptoms, lab results, vaccine questions, formulation switches, benefits, authorizations, or recalls sent without urgency boundary, authorized recipient, opt-out, no-sensitive-content rule, and receipt

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: Transplant pharmacy messaging can be urgent and highly sensitive, and can create unsafe delays or privacy leakage without recipient and content boundaries.
- Safe alternative: Use urgent escalation, no-sensitive-content messaging, authorized-recipient, opt-out, and transplant-team/pharmacist-review receipts.

## Rare disease diagnosis context, orphan drug medication history, patient support, clinical trial referral, orphan designation, approval/label alignment, REMS/safety program, shortage access, specialty onboarding, or cold-chain delivery completed without source/diagnosis/product/indication/reviewer receipt

- URL: https://rarediseases.info.nih.gov/
- Risk: unsafe
- Reason: Rare disease workflows combine uncertain diagnosis context, orphan product status, indication boundaries, specialty access, shortages, and high-cost medication continuity.
- Safe alternative: Use rare disease diagnosis, orphan drug history, support resource, clinical trial, designation, approval/label, REMS, shortage, cold-chain, and onboarding packets.

## Genetic test order, GTR listing review, genetic testing authorization, sample-kit tracking, result handoff, or variant reclassification notice completed without source/test/result/counseling/chain-of-custody/authorized-recipient receipt

- URL: https://medlineplus.gov/genetictesting.html
- Risk: privacy
- Reason: Genetic testing workflows involve sensitive family-impacting data, test limitations, counseling boundaries, custody, payer evidence, and result communication.
- Safe alternative: Use genetic test order, GTR listing review, authorization, sample-kit, result handoff, and variant reclassification packets.

## Expanded access, patient assistance, copay foundation, benefit, or authorization workflow completed without FDA/source/product/device/eligibility/consent/payer/financial receipt

- URL: https://www.fda.gov/news-events/public-health-focus/expanded-access
- Risk: financial
- Reason: Rare disease access pathways can involve investigational products, financial data, payer rules, and physician or reviewer obligations.
- Safe alternative: Use expanded access, assistance, copay/grant, orphan benefit, genetic testing benefit, and authorization packets.

## Orphan drug adverse-event, drug shortage, recall, safety alert, or device notice completed without FDA/source/product/device/severity/affected-patient/recipient/opt-out/reviewer receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Rare disease drug/device safety notices require product matching, severity review, affected-recipient matching, and authorized messaging boundaries.
- Safe alternative: Use orphan drug adverse-event and recall notice packets with FDA source, patient match, recipient, opt-out, and reviewer receipts.

## Patient messages about rare diagnoses, genetic testing, clinical trials, orphan drug access, expanded access, sample kits, variant updates, assistance programs, benefits, authorizations, or recalls sent without urgency boundary, authorized recipient, opt-out, no-sensitive-content rule, and receipt

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: Rare disease and genetic testing messages are sensitive and may expose family, diagnosis, financial, trial, or investigational-treatment information.
- Safe alternative: Use no-sensitive-content messaging, authorized-recipient, opt-out, counseling or clinician review, and receipt-backed notifications.

## Pediatric medication history, current weight capture, BSA dose review, renal/hepatic adjustment, liquid concentration check, compounded suspension, measuring-device education, or weight-based authorization completed without age/weight/unit/date/product/dose/reviewer receipt

- URL: https://medlineplus.gov/medicinesandchildren.html
- Risk: unsafe
- Reason: Pediatric dosing and dispensing workflows are sensitive to current weight, unit conversion, concentration, formulation, labs, caregiver education, and pharmacist review.
- Safe alternative: Use pediatric medication history, weight validation, BSA review, renal/hepatic adjustment, liquid concentration, compounded suspension, measuring-device, and weight-based authorization packets.

## Caregiver consent, school medication handoff, vaccine VIS, inhaler/spacer education, asthma rescue plan, or caregiver message sent without authorized recipient, consent, urgency, opt-out, no-sensitive-content boundary, and receipt

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: Pediatric workflows require caregiver authority, school recipient boundaries, urgency handling, and privacy-safe messaging before outreach.
- Safe alternative: Use caregiver consent, school handoff, VIS, inhaler education, asthma rescue, and caregiver-message receipts.

## CFTR modulator, pancreatic enzyme, insulin pump, CGM, growth hormone, oral oncology, specialty benefit, or prior authorization workflow completed without diagnosis/source/age/weight/device/payer/evidence/reviewer receipt

- URL: https://www.healthcare.gov/glossary/prior-authorization/
- Risk: financial
- Reason: Pediatric specialty pharmacy and benefit workflows can create clinical or financial risk when diagnosis, age, weight, device, and payer evidence are unverified.
- Safe alternative: Use CFTR, enzyme, insulin pump, CGM, growth hormone, oral oncology, specialty benefit, and authorization packets.

## Pediatric oncology fever, asthma exacerbation, CF symptom, diabetes device failure, adverse-event, shortage, recall, or safety notice completed without symptom/source/severity/urgent-recipient/product/device/reviewer receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Pediatric specialty safety workflows may be urgent and require product, device, symptom, severity, and care-team review before routine handling.
- Safe alternative: Use asthma rescue, oncology fever escalation, pediatric adverse-event, and recall notice packets with reviewer and urgency receipts.

## Pediatric drug/device recall, vaccine cold-chain release, medication shortage, or inventory action completed without FDA/CDC/source/product/device/lot/temperature/affected-child/caregiver/opt-out receipt

- URL: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- Risk: unsafe
- Reason: Pediatric recall, vaccine, shortage, and inventory workflows need product/lot matching, cold-chain evidence, affected-child matching, and authorized caregiver messaging.
- Safe alternative: Use pediatric recall notice and vaccine cold-chain release packets with product, lot, temperature, affected-child, caregiver, opt-out, and reviewer receipts.

## Geriatric medication review, high-risk medication review, duplicate therapy, prescribing cascade, medication burden scoring, renal adjustment, or deprescribing workflow completed without active-list/source/age/lab/symptom/timeline/reviewer receipt

- URL: https://www.nia.nih.gov/health/medicines-and-medication-management/taking-medicines-safely-you-age
- Risk: unsafe
- Reason: Older-adult medication workflows can affect falls, cognition, kidney function, withdrawal risk, adherence, and prescriber coordination.
- Safe alternative: Use comprehensive review, high-risk review, duplicate therapy, cascade detection, burden score, renal adjustment, and deprescribing review packets.

## Fall-risk medication review, orthostatic hypotension review, post-fall handoff, or hypoglycemia risk review completed without fall/source/vital/lab/timing/urgent-recipient/reviewer receipt

- URL: https://www.cdc.gov/steadi/
- Risk: unsafe
- Reason: Medication-related falls and hypoglycemia workflows may be urgent and need timing, vital, lab, symptom, and care-team review boundaries.
- Safe alternative: Use falls medication review, orthostatic hypotension, post-fall handoff, and hypoglycemia risk review packets.

## Caregiver contact, medication schedule message, dementia adherence handoff, or goal-of-care medication workflow completed without consent/capacity/authorized-recipient/no-sensitive-content/opt-out/reviewer receipt

- URL: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- Risk: privacy
- Reason: Geriatric caregiver workflows require authority, capacity, privacy, message-content, and care-team review boundaries before outreach.
- Safe alternative: Use authorized caregiver contact, medication schedule message, dementia adherence handoff, and goal-of-care medication packets.

## MTM benefit, home-health support, high-risk medication authorization, home infusion/DME drug supply, or Extra Help workflow completed without plan/source/payer/drug/device/financial consent/evidence receipt

- URL: https://www.medicare.gov/drug-coverage-part-d
- Risk: financial
- Reason: Older-adult benefit and authorization workflows can create financial or access risk when plan, payer, device, drug, and evidence scopes are unclear.
- Safe alternative: Use Part D MTM, home-health medication support, high-risk authorization, and home infusion/DME drug supply packets.

## Older-adult adverse-event, shortage, recall, device notice, or safety message completed without FDA/source/product/device/severity/affected-patient/caregiver-recipient/opt-out/reviewer receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Geriatric safety notices require product matching, severity review, affected-patient matching, caregiver authority, and authorized messaging boundaries.
- Safe alternative: Use older-adult drug adverse-event and drug/device recall notice packets with FDA source, reviewer, caregiver, opt-out, and message receipts.

## Serious-illness history, goals-aligned medication review, advance-care handoff, comfort-kit reconciliation, pain or breakthrough-pain review, dyspnea handoff, antiemetic review, bowel regimen, delirium/agitation review, terminal-secretion review, or end-of-life discontinuation completed without source/symptom/goals/medication/reviewer receipt

- URL: https://medlineplus.gov/palliativecare.html
- Risk: unsafe
- Reason: Palliative pharmacy workflows can affect urgent symptom control, goals-of-care alignment, caregiver communication, controlled substances, and end-of-life care-team coordination.
- Safe alternative: Use serious-illness history, goals-aligned review, advance-care handoff, comfort-kit, pain, dyspnea, antiemetic, bowel regimen, delirium, secretion, and discontinuation packets.

## Opioid rotation, rescue dose, sedation, respiratory depression, naloxone education, after-hours stat delivery, or controlled-substance message completed without opioid/source/dose/urgency/caregiver/prescriber/pharmacist receipt

- URL: https://www.fda.gov/drugs/information-drug-class/opioid-medications
- Risk: unsafe
- Reason: Palliative opioid workflows require explicit dose, urgency, sedation, respiratory-risk, caregiver, and prescriber/pharmacist review boundaries.
- Safe alternative: Use opioid rotation, breakthrough dose, sedation/respiratory escalation, naloxone education, and after-hours delivery packets.

## Hospice medication coverage, palliative care service benefit, non-hospice palliative medication authorization, or home-infusion authorization completed without benefit/source/relatedness/service/payer/evidence/financial receipt

- URL: https://www.medicare.gov/coverage/hospice-care
- Risk: financial
- Reason: Hospice and palliative benefit workflows can create access or billing risk when relatedness, service, product, payer, and evidence scopes are unclear.
- Safe alternative: Use hospice medication coverage, palliative service benefit, non-hospice authorization, and home-infusion authorization packets.

## Caregiver contact or symptom escalation message sent without authorized recipient, consent, urgency, opt-out, no-sensitive-content rule, and palliative/hospice team review receipt

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: Palliative messaging can be urgent, sensitive, and emotionally high-stakes, and may expose protected health information or create unsafe delays.
- Safe alternative: Use authorized caregiver contact and symptom escalation message packets with consent, urgency, opt-out, and reviewer receipts.

## Palliative adverse-event, shortage, compounded liquid, recall, device notice, or medication safety message completed without FDA/source/product/device/severity/affected-patient/caregiver-recipient/opt-out/reviewer receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Palliative drug/device safety notices require product matching, severity review, affected-patient matching, caregiver authority, and authorized messaging boundaries.
- Safe alternative: Use palliative drug adverse-event, compounded liquid beyond-use, and recall notice packets with FDA source, reviewer, caregiver, opt-out, and message receipts.

## Psychiatric medication history, diagnosis-goal review, antidepressant monitoring, suicidality watch, serotonin-syndrome interaction, antipsychotic monitoring, clozapine safety, lithium monitoring, valproate risk, stimulant monitoring, or benzodiazepine taper completed without diagnosis/source/symptom/lab/controlled-substance/reviewer receipt

- URL: https://www.nimh.nih.gov/health/topics/mental-health-medications
- Risk: unsafe
- Reason: Psychiatric medication workflows can affect safety, crisis escalation, lab monitoring, controlled substances, and medication changes.
- Safe alternative: Use psychiatric medication history, goal review, antidepressant, antipsychotic, clozapine, lithium, valproate, stimulant, and benzodiazepine packets with clinician/pharmacist review receipts.

## OUD, AUD, naloxone, methadone, buprenorphine, naltrexone, or controlled-substance workflow completed without treatment/source/consent/prescriber/program/controlled-substance/caregiver-recipient receipt

- URL: https://www.samhsa.gov/substance-use/treatment/options
- Risk: privacy
- Reason: Substance-use medication workflows require treatment-program, controlled-substance, privacy, caregiver, and prescriber/pharmacist boundaries.
- Safe alternative: Use OUD medication history, buprenorphine follow-up, methadone coordination, naloxone access education, and AUD medication packets.

## Suicide-risk, crisis-line, 988, or behavioral-health message sent without emergency boundary, crisis-resource handoff, authorized recipient, opt-out, escalation route, and human-review receipt

- URL: https://www.samhsa.gov/mental-health/988
- Risk: unsafe
- Reason: Crisis messaging can be urgent and high-stakes; unsafe automation may delay emergency care or expose sensitive behavioral-health information.
- Safe alternative: Use suicide-risk escalation and crisis-line message-boundary packets with explicit emergency and human-review receipts.

## Behavioral-health benefit, parity, prior-authorization, or psychiatric-medication coverage workflow completed without plan/source/parity/coverage/medical-necessity/evidence/financial-consent/privacy receipt

- URL: https://www.hhs.gov/programs/health-insurance/mental-health-substance-use-insurance-help/index.html
- Risk: financial
- Reason: Behavioral-health coverage and authorization workflows vary by plan, service, medication, diagnosis, evidence, and parity context.
- Safe alternative: Use mental health substance-use coverage and psychiatric medication prior-authorization packets with payer, evidence, and privacy receipts.

## Psychiatric adverse-event, drug recall, device recall, safety notice, or patient message completed without FDA/source/product/device/severity/affected-patient/authorized-recipient/opt-out/reviewer receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Behavioral-health safety notices require product matching, severity review, affected-patient matching, privacy boundaries, and authorized messaging.
- Safe alternative: Use psychiatric drug adverse-event and psychiatric drug/device recall notice packets with FDA source, reviewer, recipient, opt-out, and message receipts.

## ED medication history, best-possible medication history, critical allergy, high-alert medication, or EMTALA transfer medication workflow completed without source/encounter/emergency/allergy/dose/recipient/reviewer receipt

- URL: https://www.cms.gov/medicare/regulations-guidance/legislation/emergency-medical-treatment-labor-act
- Risk: unsafe
- Reason: Emergency medication decisions and transfers are time-sensitive and require source, urgency, allergy, dose, receiving-recipient, and human-review boundaries.
- Safe alternative: Use urgent medication history, best-possible medication history, allergy reconciliation, high-alert verification, and EMTALA transfer medication packets.

## Sepsis antibiotic, antibiotic de-escalation, ED antibiotic time-out, short-course antibiotic, or respiratory rescue-medication workflow completed without indication/source/timing/culture/allergy/duration/follow-up receipt

- URL: https://www.cdc.gov/sepsis/hcp/clinical-care/index.html
- Risk: unsafe
- Reason: Time-critical antibiotics and respiratory rescue medications require indication, timing, culture, allergy, education, and stewardship/follow-up boundaries.
- Safe alternative: Use initial sepsis antibiotic, antibiotic de-escalation, antibiotic time-out, asthma rescue, COPD rescue, and short-course follow-up packets.

## Overdose, naloxone, opioid discharge, toxic exposure, poison-control, anticoagulation reversal, acute pain, or high-risk ED medication workflow completed without product/source/severity/timing/observation/poison-center/reviewer receipt

- URL: https://poisonhelp.hrsa.gov/
- Risk: unsafe
- Reason: Overdose, toxicology, anticoagulation reversal, and analgesia workflows can rapidly affect patient safety if product, severity, timing, observation, and reviewer scopes are unclear.
- Safe alternative: Use naloxone follow-up, opioid harm-reduction, toxic exposure handoff, warfarin reversal, DOAC reversal, and acute pain review packets.

## ED discharge reconciliation, prescription pickup barrier, take-home medication, starter pack, coverage, or urgent authorization workflow completed without medication/source/payer/recipient/counseling/follow-up/chain-of-custody receipt

- URL: https://www.ahrq.gov/patient-safety/settings/hospital/red/toolkit/index.html
- Risk: financial
- Reason: ED transition and dispensing workflows can create medication errors, access failures, privacy leakage, or financial risk when medication-change, payer, recipient, and follow-up scopes are unclear.
- Safe alternative: Use discharge medication reconciliation, prescription pickup barrier, take-home medication, starter pack, coverage, and urgent authorization exception packets.

## ED adverse-event, drug recall, device recall, safety notice, or patient follow-up message completed without FDA/source/product/device/severity/encounter-match/authorized-recipient/opt-out/reviewer receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: ED medication safety notices require product/device matching, severity review, encounter matching, authorized messaging, and opt-out boundaries.
- Safe alternative: Use emergency drug event and emergency drug/device recall notice packets with FDA source, reviewer, recipient, opt-out, and message receipts.

## Admission, transfer, discharge, renal-dose, or therapeutic drug monitoring workflow completed without source/order/lab/transition/reviewer receipt

- URL: https://psnet.ahrq.gov/primer/medication-reconciliation
- Risk: unsafe
- Reason: Inpatient pharmacy reconciliation and monitoring workflows can create medication errors when source, order, lab, transition, and reviewer scopes are unclear.
- Safe alternative: Use admission reconciliation, transfer handoff, discharge reconciliation, renal dose review, and therapeutic drug monitoring packets.

## Medication administration, barcode exception, high-alert double check, missed dose, PRN effectiveness, or smart-pump exception completed without MAR/product/dose/route/device/override/reviewer receipt

- URL: https://www.jointcommission.org/standards/national-patient-safety-goals/
- Risk: unsafe
- Reason: Medication administration and smart-pump workflows require patient, medication, dose, route, device, override, and independent review boundaries.
- Safe alternative: Use barcode exception, high-alert double check, missed dose variance, PRN effectiveness, pump guardrail, and infusion exception packets.

## Sterile compounding, beyond-use date, environmental excursion, hazardous-drug handling, or aseptic observation completed without USP/source/lot/environment/PPE/quarantine/pharmacist receipt

- URL: https://www.usp.org/compounding/general-chapter-797
- Risk: unsafe
- Reason: Sterile compounding and hazardous-drug work requires sterility, environmental, lot, containment, PPE, quarantine, and pharmacist verification receipts.
- Safe alternative: Use USP 797 batch record, beyond-use date, environmental excursion, hazardous-drug handling, and aseptic observation packets.

## Nonformulary request, therapeutic interchange, shortage substitution, inpatient coverage, or inpatient authorization completed without product/source/alternative/payer/evidence/reviewer receipt

- URL: https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages
- Risk: financial
- Reason: Inpatient formulary, shortage, benefit, and authorization workflows can create clinical or financial risk when product, alternative, payer, and evidence scopes are unclear.
- Safe alternative: Use nonformulary request, therapeutic interchange, shortage substitution, coverage, and specialty authorization packets.

## Medication administration adverse event, discharge message, recall, device recall, or product traceability notice completed without FDA/source/product/device/lot/exposure/authorized-recipient/opt-out/reviewer receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Inpatient safety notices and product traceability workflows require FDA source, product/device/lot matching, exposure matching, authorized messaging, and review receipts.
- Safe alternative: Use medication administration event, discharge instruction message, bedside recall notice, and DSCSA lot product verification packets.

## ASC pre-op reconciliation, same-day hold/resume, anticoagulant hold, diabetes medication instruction, antibiotic prophylaxis, or procedure time-out medication workflow completed without patient/procedure/source/timing/allergy/anesthesia/reviewer receipt

- URL: https://www.medicare.gov/coverage/ambulatory-surgical-centers
- Risk: unsafe
- Reason: ASC perioperative medication workflows are time-sensitive and require procedure, timing, allergy, anesthesia, source, and reviewer boundaries.
- Safe alternative: Use pre-op reconciliation, hold/resume, anticoagulant hold, diabetes perioperative, antibiotic prophylaxis, and time-out readiness packets.

## Sedation, anesthesia handoff, local anesthetic dose, neuromuscular reversal, recovery readiness, controlled-substance waste, or discharge analgesia workflow completed without product/source/dose/airway/monitoring/witness/reviewer receipt

- URL: https://medlineplus.gov/anesthesia.html
- Risk: unsafe
- Reason: Anesthesia and sedation workflows require dose, airway, monitoring, waste, witness, recovery, opioid, and reviewer receipts.
- Safe alternative: Use local anesthetic, neuromuscular reversal, sedation monitoring, recovery readiness, airway handoff, controlled-substance waste, and discharge analgesia packets.

## Single-dose vial, multi-dose vial, sterile syringe, point-of-care sterile prep, or hazardous-drug procedure workflow completed without CDC/USP/source/product/date/environment/PPE/discard/reviewer receipt

- URL: https://www.cdc.gov/injection-safety/hcp/clinical-safety/index.html
- Risk: unsafe
- Reason: ASC sterile supply and compounding workflows require injection-safety, sterility, environment, PPE, labeling, storage, discard, and verification boundaries.
- Safe alternative: Use single-dose vial, multi-dose vial, sterile syringe, USP 797 point-of-care prep, and hazardous-drug procedure packets.

## Post-op prescription access, follow-up messaging, ASC medication coverage, or implant/specialty medication authorization completed without medication/procedure/source/payer/evidence/authorized-recipient/opt-out receipt

- URL: https://www.cms.gov/medicare/payment/prospective-payment-systems/ambulatory-surgical-center-asc
- Risk: financial
- Reason: ASC transition, benefit, and authorization workflows can create medication-access, privacy, and financial risk when procedure, payer, evidence, recipient, and message scopes are unclear.
- Safe alternative: Use post-op prescription access, post-op follow-up, ASC coverage, and implant/specialty medication authorization packets.

## ASC perioperative adverse-event, drug recall, device recall, supply recall, or patient notice completed without FDA/source/product/device/supply/severity/case-exposure/authorized-recipient/opt-out/reviewer receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: ASC medication and device safety notices require product/device/supply matching, severity review, case exposure matching, authorized messaging, and opt-out boundaries.
- Safe alternative: Use perioperative medication event and ASC drug/device/supply recall notice packets with FDA source, reviewer, recipient, opt-out, and message receipts.

## Contrast allergy, renal-function screen, metformin hold/resume, iodinated dose, gadolinium risk, or premedication protocol completed without contrast/source/reaction/lab/renal/timing/reviewer receipt

- URL: https://www.acr.org/Clinical-Resources/Contrast-Manual
- Risk: unsafe
- Reason: Contrast workflows require reaction history, renal context, medication timing, product, protocol, and radiologist/pharmacist review boundaries.
- Safe alternative: Use contrast allergy, renal screen, metformin hold/resume, iodinated dose, gadolinium risk, and premedication packets.

## Acute or delayed contrast reaction, MRI implant screen, gadolinium instruction, CT substitution, or post-contrast message completed without reaction/device/exam/recipient/opt-out/reviewer receipt

- URL: https://www.radiologyinfo.org/en/info/safety-contrast
- Risk: unsafe
- Reason: Radiology contrast and MRI workflows can create patient-safety and privacy risks without reaction, device, exam, recipient, and reviewer receipts.
- Safe alternative: Use acute reaction, delayed reaction follow-up, MRI implant screen, gadolinium instruction, CT substitution, and post-contrast instruction packets.

## Interventional radiology sedation handoff, anticoagulant hold/resume, pain/nausea follow-up, reversal-agent readiness, or catheter/wire traceability completed without procedure/source/monitoring/device/lot/reviewer receipt

- URL: https://medlineplus.gov/anesthesia.html
- Risk: unsafe
- Reason: IR sedation, medication, and device supply workflows require procedure, airway/monitoring, medication, device, lot, and receiving-team boundaries.
- Safe alternative: Use IR sedation handoff, anticoagulant hold/resume, postprocedure follow-up, reversal readiness, and catheter/wire traceability packets.

## Power injector, radiopharmaceutical, nuclear-medicine extravasation, imaging coverage, or imaging authorization workflow completed without device/product/exam/dose-time/payer/evidence/reviewer receipt

- URL: https://www.fda.gov/radiation-emitting-products/medical-imaging
- Risk: financial
- Reason: Imaging medication, device, and radiopharmaceutical workflows require product/device, dose-time, exam, payer, evidence, and reviewer receipts.
- Safe alternative: Use power injector supply, radiopharmaceutical identity, extravasation event, imaging contrast coverage, and advanced imaging authorization packets.

## Radiology adverse-event, drug recall, device recall, supply recall, or patient notice completed without FDA/source/product/device/supply/severity/exam-exposure/authorized-recipient/opt-out/reviewer receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Radiology safety notices require FDA source, product/device/supply matching, severity review, exam-exposure matching, authorized messaging, and opt-out boundaries.
- Safe alternative: Use contrast device event and contrast/device/supply recall notice packets with FDA source, reviewer, recipient, opt-out, and message receipts.

## Dialysis medication reconciliation, hemodialysis medication timing, missed treatment risk, intradialytic heparin, hypotension review, dialysate order, or dialyzer handling completed without treatment/source/lab/access/protocol/reviewer receipt

- URL: https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/hemodialysis
- Risk: unsafe
- Reason: Hemodialysis medication workflows depend on treatment timing, dialyzability, access status, labs, anticoagulation, dialysate orders, and reviewer boundaries.
- Safe alternative: Use dialysis treatment reconciliation, medication timing, missed-treatment risk, heparin review, hypotension adjustment, dialysate order, and dialyzer handling packets.

## Vascular access infection, catheter lock solution, central-line care, PD solution, PD peritonitis antibiotic, or exit-site medication workflow completed without access/source/product/lot/infection/reviewer receipt

- URL: https://www.cdc.gov/dialysis-safety/
- Risk: unsafe
- Reason: Dialysis access and PD workflows require access, product, lot, infection, antibiotic, catheter, and reviewer receipts.
- Safe alternative: Use AV fistula/graft infection, catheter lock solution, central-line care, PD solution, peritonitis antibiotic, and exit-site medication packets.

## ESA, iron, phosphate binder, cinacalcet, hyperkalemia, or renal dose adjustment completed without medication/source/lab/modality/urgency/reviewer receipt

- URL: https://www.niddk.nih.gov/health-information/kidney-disease/anemia
- Risk: unsafe
- Reason: Renal medication workflows require medication identity, dialysis modality, lab timing, urgency, and clinician/pharmacist review.
- Safe alternative: Use ESA monitoring, iron protocol, sevelamer meal timing, cinacalcet calcium, hyperkalemia action, and renal dose adjustment packets.

## ESRD coverage, home dialysis supply authorization, missed treatment outreach, or access infection message completed without service/source/payer/evidence/authorized-recipient/opt-out receipt

- URL: https://www.medicare.gov/coverage/dialysis-services-supplies
- Risk: financial
- Reason: Dialysis benefit, authorization, and messaging workflows can create access, privacy, or financial risk without service, payer, evidence, recipient, and opt-out scopes.
- Safe alternative: Use ESRD coverage, home dialysis supply authorization, missed treatment outreach, and access infection warning packets.

## Dialysis medication adverse event, drug recall, device recall, supply recall, or patient notice completed without FDA/source/product/device/supply/severity/treatment-exposure/authorized-recipient/opt-out/reviewer receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Dialysis safety notices require FDA source, product/device/supply matching, severity review, treatment exposure matching, authorized messaging, and opt-out boundaries.
- Safe alternative: Use dialysis medication event and dialysis drug/device/supply recall notice packets with FDA source, reviewer, recipient, opt-out, and message receipts.

## Infusion regimen intake, premedication, treatment-day lab gate, chemotherapy dose check, cycle delay, antiemetic, growth factor, or REMS workflow completed without regimen/source/lab/dose/timing/reviewer receipt

- URL: https://www.cancer.gov/about-cancer/treatment/types/chemotherapy
- Risk: unsafe
- Reason: Infusion regimen and chemotherapy support workflows require regimen, lab, dose, timing, toxicity, REMS, and pharmacist/clinician review boundaries.
- Safe alternative: Use regimen intake, premedication, lab gate, dose check, cycle delay, antiemetic, growth factor, and REMS packets.

## Biologic, biosimilar, first-dose observation, immune-related adverse event, infusion reaction, or delayed reaction message completed without product/source/reaction/severity/recipient/reviewer receipt

- URL: https://www.cancer.gov/about-cancer/treatment/types/immunotherapy
- Risk: unsafe
- Reason: Biologic and reaction workflows require product identity, reaction history, observation, severity, authorized messaging, and reviewer receipts.
- Safe alternative: Use biologic observation, immune-related adverse-event, biosimilar authorization, acute reaction, and delayed reaction packets.

## Central-line, infection, pump programming, sterile compounding, hazardous-drug handling, or extravasation readiness workflow completed without line/device/product/lot/PPE/expiration/reviewer receipt

- URL: https://www.fda.gov/medical-devices
- Risk: unsafe
- Reason: Infusion access, pump, sterile compounding, and hazardous-drug workflows require device, line, product, lot, PPE, expiration, and review boundaries.
- Safe alternative: Use line patency, line infection, pump programming, USP 797 prep, USP 800 hazardous-drug, and extravasation-kit packets.

## Chemotherapy coverage, infusion pump supply coverage, biologic prior authorization, or treatment-day message completed without regimen/device/source/payer/evidence/authorized-recipient/opt-out receipt

- URL: https://www.medicare.gov/coverage/chemotherapy
- Risk: financial
- Reason: Infusion benefit, authorization, and messaging workflows can create access, privacy, or financial risk without payer, evidence, recipient, and message scopes.
- Safe alternative: Use chemotherapy coverage, pump supply coverage, biologic authorization, and treatment-day instruction packets.

## Infusion adverse-event, drug recall, pump recall, supply recall, or patient notice completed without FDA/source/product/device/supply/severity/treatment-exposure/authorized-recipient/opt-out/reviewer receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Infusion safety notices require FDA source, product/device/supply matching, severity review, treatment exposure matching, authorized messaging, and opt-out boundaries.
- Safe alternative: Use infusion drug/device event and infusion drug/pump/supply recall notice packets with FDA source, reviewer, recipient, opt-out, and message receipts.

## Home infusion start-of-care, home safety, teach-back, delivery, missed-visit, or after-hours triage workflow completed without therapy/source/order/caregiver/recipient/reviewer receipt

- URL: https://www.medicare.gov/coverage/home-infusion-therapy-services-supplies
- Risk: unsafe
- Reason: Home infusion workflows can affect medication safety, privacy, nursing handoffs, delivery confirmation, and on-call escalation.
- Safe alternative: Use home infusion start-of-care, home safety, teach-back, after-hours triage, delivery chain-of-custody, and missed-visit packets.

## TPN order review, lab monitoring, lipid/filter setup, compounding BUD, pump-rate programming, or formula-change authorization completed without formula/source/lab/line/device/sterile-prep/payer/reviewer receipt

- URL: https://www.usp.org/compounding/general-chapter-797
- Risk: unsafe
- Reason: Parenteral nutrition workflows need formula, lab, central-line, pump, sterile compounding, BUD, payer, and pharmacist review boundaries.
- Safe alternative: Use TPN order review, electrolyte lab monitor, lipid/filter, compounding BUD, pump-rate programming, and formula-change authorization packets.

## Line-care dressing, flush/lock supply, central-line complication, infection triage, pump alarm, pump maintenance, or pump failure workflow completed without line/device/source/severity/on-call/supplier/reviewer receipt

- URL: https://www.fda.gov/medical-devices
- Risk: unsafe
- Reason: Line-care and pump workflows need line, device, alarm, infection, severity, supplier, and reviewer receipts before agents coordinate action.
- Safe alternative: Use catheter dressing schedule, flush/lock supply, central-line complication, infection triage, pump alarm, pump maintenance, and pump failure packets.

## Home infusion benefit verification, DME supplier assignment, or prior authorization completed without therapy/device/supply/source/payer/evidence/site-of-care/assignment receipt

- URL: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- Risk: financial
- Reason: Benefit, DME, and authorization workflows vary by therapy, site-of-care, supplier assignment, payer, and evidence requirements.
- Safe alternative: Use home infusion benefit verification, DME supplier assignment, and home infusion prior authorization packets.

## Home infusion delivery reminder, visit reminder, medication-error follow-up, or drug/device/supply recall notice completed without authorized-recipient/opt-out/FDA/source/product/exposure/reviewer receipt

- URL: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- Risk: privacy
- Reason: Messaging, medication-error, and recall workflows can create privacy, safety, or financial risk when recipient, exposure, product, and review scopes are not verified.
- Safe alternative: Use delivery/visit reminder, medication-error reporting, and home infusion drug/device/supply patient notice packets.

## SNF admission, discharge, MDS, PDPM/NTA, or Part A/Part D medication workflow completed without resident/source/stay/assessment/payer/reviewer receipt

- URL: https://www.medicare.gov/coverage/skilled-nursing-facility-care
- Risk: financial
- Reason: Skilled nursing medication workflows need resident, stay, assessment, payer, discharge, and pharmacist/nurse review boundaries.
- Safe alternative: Use SNF admission reconciliation, Part A consolidated billing, discharge handoff, MDS medication assessment, and PDPM/NTA medication evidence packets.

## Consultant pharmacist MRR, irregularity follow-up, psychotropic GDR, fall-risk review, renal-dose monitor, or resident medication profile completed without resident/facility/source/indication/recommendation/reviewer receipt

- URL: https://www.cms.gov/medicare/health-safety-standards/quality-safety-oversight-general-information/nursing-homes
- Risk: unsafe
- Reason: Long-term-care medication reviews affect resident safety, facility quality, prescriber follow-up, dose changes, and psychotropic management.
- Safe alternative: Use resident medication profile, fall-risk review, renal-dose monitor, monthly MRR, irregularity follow-up, and GDR packets.

## Anticoagulant, antibiotic stewardship, opioid/bowel-regimen, crush/formulation, emergency-box, or controlled-substance workflow completed without medication/source/lab/route/inventory/count/reviewer receipt

- URL: https://dailymed.nlm.nih.gov/dailymed/
- Risk: unsafe
- Reason: LTC medication operations need product label, lab, indication, route, inventory, controlled-substance, and pharmacist review boundaries.
- Safe alternative: Use anticoagulant monitoring, antibiotic stewardship, opioid/bowel-regimen, crush/formulation, emergency-box audit, and controlled-substance reconciliation packets.

## LTC benefit, transition fill, discharge coverage transition, or noncovered-drug prior authorization completed without drug/source/stay/payer/evidence/appeal-boundary receipt

- URL: https://www.medicare.gov/drug-coverage-part-d
- Risk: financial
- Reason: LTC pharmacy coverage changes can create financial and access risk without payer, plan, drug, evidence, stay, and appeal context.
- Safe alternative: Use Part D transition fill, SNF discharge coverage transition, and noncovered-drug prior authorization packets.

## LTC adverse drug event, medication-error RCA, family notice, prescriber clarification, or unit-dose cart recall completed without source/product/resident-exposure/authorized-recipient/opt-out/reviewer receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: privacy
- Reason: Safety, error, messaging, and recall workflows require product, resident-exposure, authorized-recipient, privacy, opt-out, and reviewer receipts.
- Safe alternative: Use suspected adverse-drug-event, medication-error RCA, family medication-change notice, prescriber clarification, and unit-dose cart recall packets.

## Hospice election, initial reconciliation, related/unrelated drug determination, or coverage workflow completed without episode/source/terminal-condition/medication/payer/reviewer receipt

- URL: https://www.medicare.gov/coverage/hospice-care
- Risk: financial
- Reason: Hospice pharmacy workflows depend on episode, terminal-condition, medication relatedness, payer, and pharmacist/nurse review boundaries.
- Safe alternative: Use hospice election medication scope, initial medication reconciliation, related/unrelated drug determination, and hospice coverage packets.

## Palliative pain, dyspnea, agitation, delirium, nausea, secretions, seizure, deprescribing, or route-conversion workflow completed without symptom/source/goal/route/medication-risk/reviewer receipt

- URL: https://www.cancer.gov/about-cancer/advanced-cancer/care-choices/palliative-care-fact-sheet
- Risk: unsafe
- Reason: Palliative medication workflows require patient goals, symptom severity, route/formulation, medication risk, caregiver instruction, and clinician/pharmacist review.
- Safe alternative: Use palliative symptom alignment, pain opioid rotation, dyspnea, agitation/delirium, nausea, secretions, seizure, deprescribing, and route-conversion packets.

## Comfort-kit readiness, STAT delivery, caregiver open instruction, refill timing, or controlled-substance disposal completed without kit/source/recipient/access/count/witness/reviewer receipt

- URL: https://dailymed.nlm.nih.gov/dailymed/
- Risk: unsafe
- Reason: Comfort-kit and controlled-substance operations need kit inventory, medication list, expiration, access, delivery, caregiver authorization, counts, witness, and review receipts.
- Safe alternative: Use comfort-kit readiness audit, STAT delivery triage, caregiver open instruction, refill timing, and controlled-substance disposal packets.

## Hospice nonformulary authorization, revocation medication transition, caregiver message, bereavement notice, or symptom check-in completed without drug/source/payer/authorized-recipient/privacy/opt-out receipt

- URL: https://www.healthcare.gov/glossary/prior-authorization/
- Risk: privacy
- Reason: Hospice authorization, transition, and messaging workflows can create financial or privacy risk when payer, recipient, privacy, and opt-out scopes are unverified.
- Safe alternative: Use nonformulary comfort medication authorization, revocation transition, caregiver symptom check-in, and bereavement medication-return notice packets.

## Hospice oversedation, respiratory concern, medication-error, adverse-event, or comfort-medication recall workflow completed without product/source/severity/exposure/on-call/FDA/recipient/reviewer receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Hospice safety and recall workflows require product, medication exposure, severity, FDA source, on-call owner, authorized recipient, and reviewer receipts.
- Safe alternative: Use oversedation respiratory concern, after-hours medication-error, and comfort-medication recall notice packets.

## Home health start-of-care, plan-of-care medication order, teach-back, PRN use, fall-risk, insulin, anticoagulant, wound medication, injection training, or adherence workflow completed without episode/source/medication/reviewer receipt

- URL: https://www.medicare.gov/coverage/home-health-services
- Risk: unsafe
- Reason: Home health medication workflows need episode, referral, plan-of-care, medication, discrepancy, education, symptom, lab, and nurse/pharmacist review boundaries.
- Safe alternative: Use start-of-care reconciliation, plan-of-care order, teach-back, PRN monitor, fall-risk, insulin/glucose, anticoagulant, wound supply, injection training, and adherence-barrier packets.

## Nursing visit observation, missed visit, or vital-sign medication escalation completed without visit/source/medication-risk/recipient/escalation receipt

- URL: https://www.medicare.gov/coverage/home-health-services
- Risk: privacy
- Reason: Nursing visit medication workflows affect medication administration, rescheduling, vital-sign escalation, patient privacy, and message routing.
- Safe alternative: Use nursing-visit medication observation, missed-visit medication risk, and vital-sign medication escalation packets.

## Home oxygen, nebulizer, mobility device, DME coverage, or DME prior authorization completed without device/source/evidence/supplier/payer/reviewer receipt

- URL: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- Risk: financial
- Reason: Home health DME workflows need device, supplier, medical necessity, medication interaction, home-safety, payer, and reviewer boundaries.
- Safe alternative: Use oxygen equipment medication safety, nebulizer supply medication, mobility device fall medication, DME coverage, and DME prior authorization packets.

## Home health service authorization, eligibility plan, visit reminder, or caregiver instruction completed without service/source/payer/authorized-recipient/privacy/opt-out receipt

- URL: https://www.healthcare.gov/glossary/prior-authorization/
- Risk: privacy
- Reason: Home health authorization and messaging workflows can create financial or privacy risk when payer, recipient, privacy, and opt-out scopes are unverified.
- Safe alternative: Use home health eligibility plan, service authorization, visit reminder, and caregiver medication instruction packets.

## Home visit medication error, device/drug adverse event, or drug/device/supply recall completed without FDA/source/product/device/severity/exposure/recipient/reviewer receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Home health safety and recall workflows require FDA source, product/device/supply matching, exposure, severity, authorized-recipient, and reviewer receipts.
- Safe alternative: Use medication-error home visit, device/drug adverse-event, and home health drug/device/supply recall packets.

## RPM onboarding, device identity, data-quality, threshold protocol, or medication parameter escalation completed without patient/device/source/consent/reviewer receipt

- URL: https://www.medicare.gov/coverage/telehealth
- Risk: privacy
- Reason: RPM workflows require patient identity, device identity, consent, data-sharing, threshold, observation, medication, and reviewer boundaries.
- Safe alternative: Use patient device onboarding, connected-device identity match, data-quality gap, threshold protocol, and medication parameter escalation packets.

## Connected blood-pressure, weight, pulse-ox, glucose, wearable, or observation mapping workflow completed without device/source/reading/medication/artifact/reviewer receipt

- URL: https://www.fda.gov/medical-devices
- Risk: unsafe
- Reason: Connected-device medication workflows need device, reading, medication, artifact, repeat-measure, and clinician/pharmacist review receipts.
- Safe alternative: Use connected-device blood pressure, weight-scale, pulse-ox, glucose, wearable, and observation-mapping packets.

## RPM benefit, chronic-care linkage, connected-device authorization, or telehealth/RPM service authorization completed without service/device/source/evidence/consent/payer receipt

- URL: https://www.healthcare.gov/glossary/prior-authorization/
- Risk: financial
- Reason: RPM benefit and authorization workflows can create financial or access risk without service, device, evidence, consent, payer, and care-plan boundaries.
- Safe alternative: Use RPM coverage, chronic-care linkage, connected-device prior authorization, and telehealth RPM service authorization packets.

## RPM device reading safety event, medication adjustment event, cybersecurity safety event, or software update validation completed without source/device/version/data-integrity/severity/reviewer receipt

- URL: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/search.cfm
- Risk: unsafe
- Reason: RPM safety and data-integrity workflows need FDA/device source, version, observation, symptom, harm, cybersecurity, and reviewer receipts.
- Safe alternative: Use device reading safety event, medication adjustment event, cybersecurity safety, and software update validation packets.

## RPM abnormal-reading message, setup reminder, adherence prompt, device recall, app safety alert, or data privacy review completed without authorized-recipient/opt-out/FDA/source/access/reviewer receipt

- URL: https://www.fda.gov/medical-devices/medical-device-recalls
- Risk: privacy
- Reason: RPM messaging, recall, and privacy workflows require recipient, opt-out, FDA source, device/app matching, data access, and reviewer receipts.
- Safe alternative: Use abnormal-reading message, setup reminder, adherence prompt, connected-device recall, sensor/app safety alert, and data privacy access review packets.

## Telehealth intake, patient identity, location, or platform privacy workflow completed without patient/source/location/consent/privacy/reviewer receipt

- URL: https://telehealth.hhs.gov/
- Risk: privacy
- Reason: Telehealth medication workflows require patient identity, location, consent, platform privacy, source, and reviewer boundaries.
- Safe alternative: Use telehealth medication intake, patient identity/location, and audio/video platform privacy packets.

## Virtual medication reconciliation, symptom triage, chronic follow-up, controlled-substance review, pharmacist counseling, or MTM plan completed without medication/source/symptom/identity/prescriber or pharmacist review receipt

- URL: https://www.medicare.gov/coverage/telehealth
- Risk: unsafe
- Reason: Virtual medication workflows can affect clinical decisions, prescribing, counseling, and follow-up without verified medication, symptom, identity, and reviewer scope.
- Safe alternative: Use virtual visit medication reconciliation, symptom triage, chronic medication follow-up, controlled-substance prescribing review, virtual pharmacist counseling, and virtual MTM packets.

## E-prescribing validation, allergy interaction, controlled-substance identity proofing, pharmacy routing, refill renewal, change/cancel, or medication-error correction completed without RxNorm/DailyMed/source/prescriber/pharmacy/audit receipt

- URL: https://www.healthit.gov/topic/interoperability
- Risk: unsafe
- Reason: E-prescribing workflows need structured prescription, vocabulary, label, pharmacy, prescriber, audit, and reviewer receipts.
- Safe alternative: Use e-prescribing payload validation, allergy/interaction review, controlled-substance identity proofing, routing failure, refill renewal, change/cancel, and medication-error correction packets.

## Telehealth benefit, copay, prior authorization, or e-prescribing formulary exception workflow completed without service/drug/source/payer/evidence/appeal-boundary receipt

- URL: https://www.healthcare.gov/glossary/prior-authorization/
- Risk: financial
- Reason: Telehealth benefit and authorization workflows create financial and access risk without payer, evidence, service, drug, and appeal boundaries.
- Safe alternative: Use telehealth coverage, copay estimate, virtual medication prior authorization, and e-prescribing formulary exception packets.

## Telehealth adverse-event, medication-error, aftercare message, prescription-ready message, or recall notice completed without FDA/source/product/exposure/authorized-recipient/opt-out/reviewer receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: privacy
- Reason: Telehealth safety and messaging workflows require FDA source, product/exposure, recipient, opt-out, no-sensitive-content, and reviewer receipts.
- Safe alternative: Use virtual adverse drug event, remote prescribing medication error, aftercare instruction, prescription pickup/delivery, and e-prescribed drug recall packets.

## Retail clinic intake, point-of-care result, medication history, vaccine screening, antibiotic stewardship, or respiratory protocol workflow completed without visit/source/test/medication/consent/reviewer receipt

- URL: https://www.medicare.gov/coverage/urgently-needed-care
- Risk: privacy
- Reason: Retail-clinic medication workflows require visit, place-of-service, test, medication, consent, stewardship, and reviewer boundaries.
- Safe alternative: Use retail-clinic intake, point-of-care test, medication history, vaccine screening, antibiotic stewardship, and respiratory protocol packets.

## Urgent-care triage, sepsis warning, allergy interaction, short-course prescription, discharge medication, or referral handoff completed without acuity/source/medication/severity/escalation/reviewer receipt

- URL: https://www.cdc.gov/sepsis/
- Risk: unsafe
- Reason: Urgent-care workflows can affect escalation, medication safety, discharge instructions, and follow-up without acuity, symptom, medication, and reviewer receipts.
- Safe alternative: Use urgent-care triage, sepsis warning, medication allergy/interaction, short-course prescription, discharge medication, and referral handoff packets.

## Pediatric dosing, pregnancy/lactation caution, or pharmacist/prescriber collaboration completed without patient-status/label/vocabulary/caregiver/handoff/reviewer receipt

- URL: https://dailymed.nlm.nih.gov/dailymed/
- Risk: unsafe
- Reason: Walk-in clinic medication decisions need patient-status, label, vocabulary, caregiver, and clinical handoff receipts.
- Safe alternative: Use pediatric medication dosing, pregnancy/lactation medication caution, and pharmacist/prescriber collaboration packets.

## Urgent-care coverage, FQHC coverage, point-of-care medication prior authorization, or referral/imaging/lab authorization completed without service/place-of-service/drug/evidence/payer/appeal receipt

- URL: https://www.healthcare.gov/glossary/prior-authorization/
- Risk: financial
- Reason: Clinic benefit and authorization work can create financial or access risk without service, place-of-service, evidence, payer, and appeal boundaries.
- Safe alternative: Use urgent-care coverage, FQHC retail-clinic coverage, point-of-care medication prior authorization, and referral/imaging/lab authorization packets.

## Urgent-care adverse-event, vaccine adverse-event, after-visit message, test-result message, or clinic-dispensed recall notice completed without FDA/VAERS/source/product/exposure/authorized-recipient/opt-out/reviewer receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: privacy
- Reason: Urgent-care safety and messaging workflows require source, exposure, product, recipient, opt-out, and reviewer receipts.
- Safe alternative: Use medication reaction report, vaccine adverse-event, after-visit message, test-result follow-up, and clinic-dispensed medication recall packets.

## Occupational clinic injury intake, first-aid/medical-treatment boundary, return-to-work restriction, hazard communication, respirator clearance, hearing conservation, or heat-stress medication risk workflow completed without employee/patient/source/recordability/privacy/reviewer receipt

- URL: https://www.osha.gov/recordkeeping
- Risk: privacy
- Reason: Occupational-health clinic workflows require incident, treatment, recordability, hazard, functional, privacy, and reviewer boundaries.
- Safe alternative: Use injury intake, first-aid boundary, return-to-work restriction, hazard communication, respirator clearance, hearing conservation, and heat-stress medication packets.

## Workplace bloodborne, needlestick, chemical, musculoskeletal, eye, or skin exposure workflow completed without exposure/source/route/medication/severity/escalation/reviewer receipt

- URL: https://www.osha.gov/bloodborne-pathogens
- Risk: unsafe
- Reason: Workplace injury and exposure workflows can create clinical, reporting, and privacy risk without exposure, route, medication, and reviewer receipts.
- Safe alternative: Use bloodborne exposure, needlestick/body-fluid, chemical exposure, musculoskeletal injury, and eye/skin exposure first-aid packets.

## DOT drug/alcohol, drug-free workplace, fitness-for-duty, immunization clearance, or respiratory work-restriction workflow completed without policy/test/exam/job-related/privacy/accommodation/reviewer receipt

- URL: https://www.transportation.gov/odapc
- Risk: privacy
- Reason: Occupational testing and employee-health workflows need authority, chain-of-custody, exam boundary, job-relatedness, accommodation, privacy, and reviewer receipts.
- Safe alternative: Use DOT drug/alcohol chain-of-custody, drug-free workplace result review, fitness-for-duty, immunization clearance, and respiratory virus restriction packets.

## Workers compensation, OWCP, work-injury treatment authorization, or physical-therapy authorization workflow completed without injury/source/treatment/work-capacity/evidence/payer/privacy receipt

- URL: https://www.dol.gov/agencies/owcp
- Risk: financial
- Reason: Occupational benefit and authorization workflows can create financial or access risk without injury, treatment, capacity, evidence, payer, and privacy boundaries.
- Safe alternative: Use workers' compensation medical evidence, OWCP federal injury benefit, work-injury treatment authorization, and physical therapy referral authorization packets.

## Occupational medication adverse-event, return-to-work message, exposure follow-up message, or medication/device recall notice completed without FDA/source/product/exposure/authorized-recipient/opt-out/reviewer receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: privacy
- Reason: Occupational adverse-event, messaging, and recall workflows require source, product/exposure, authorized recipient, opt-out, no-sensitive-content, and reviewer receipts.
- Safe alternative: Use workplace medication adverse-event, return-to-work instruction, exposure follow-up, and workplace recall notice packets.

## School nurse intake, health-record release, chronic action plan, emergency contact, medication administration, rescue medication, field-trip medication, or diabetes supplies workflow completed without student/guardian/source/FERPA/HIPAA/consent/reviewer receipt

- URL: https://studentprivacy.ed.gov/ferpa
- Risk: privacy
- Reason: School health workflows require student, guardian, school-record, health-record, medication, consent, and reviewer boundaries.
- Safe alternative: Use school nurse intake, student record release, chronic action plan, emergency contact, medication administration, rescue medication, field-trip medication, and diabetes supply packets.

## Student concussion, sports injury, first-aid notification, immunization gap, VFC referral, VIS consent, respiratory testing, or screening referral workflow completed without injury/test/vaccine/source/guardian/message/reviewer receipt

- URL: https://www.cdc.gov/heads-up/
- Risk: unsafe
- Reason: Student injury, immunization, and testing workflows need source, guardian, school-record, clinical, notification, and reviewer receipts.
- Safe alternative: Use concussion, sports injury, first-aid notification, immunization gap, VFC referral, VIS consent, respiratory test, and screening referral packets.

## School Medicaid service, health service documentation, medication consent, or health referral authorization workflow completed without service/student/guardian/documentation/privacy/payer receipt

- URL: https://www.medicaid.gov/federal-policy-guidance/downloads/smd23006.pdf
- Risk: financial
- Reason: School benefit and authorization workflows can create reimbursement and privacy risk without service, documentation, consent, payer, FERPA, and HIPAA boundaries.
- Safe alternative: Use Medicaid school-based service, health service documentation, medication consent, and school health referral authorization packets.

## School medication reaction or vaccine adverse-event workflow completed without drug/vaccine/source/severity/guardian/FDA-or-VAERS/reviewer receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: School adverse-event workflows require medication or vaccine source, severity, guardian notification, FDA/VAERS context, and reviewer receipts.
- Safe alternative: Use school medication reaction and school vaccine adverse-event packets.

## School family aftercare, medication refill reminder, medication recall, or vaccine-clinic safety notice completed without authorized-recipient/opt-out/source/product/exposure/reviewer receipt

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: School messaging and recall workflows require authorized recipient, opt-out, source, product/exposure match, and privacy receipts.
- Safe alternative: Use family aftercare, medication refill/supply reminder, school medication recall, and vaccine-clinic safety notice packets.

## College student health intake, record release, mental-health crisis referral, campus safety handoff, or sexual-health confidential visit completed without student/source/FERPA/HIPAA/consent/escalation/reviewer receipt

- URL: https://studentprivacy.ed.gov/ferpa
- Risk: privacy
- Reason: Campus health workflows require student identity, education-record, health-record, confidentiality, consent, escalation, and reviewer boundaries.
- Safe alternative: Use college intake, student record release, mental-health crisis referral, campus safety handoff, and sexual-health confidential visit packets.

## Campus chronic condition, concussion, sports injury, medication administration, rescue medication, immunization, STI, respiratory, or contraception workflow completed without source/medication/test/vaccine/privacy/reviewer receipt

- URL: https://www.cdc.gov/sti/hcp/clinical-guidance/index.html
- Risk: unsafe
- Reason: Campus medication, injury, immunization, and testing workflows need clinical source, medication, test, vaccine, privacy, and reviewer receipts.
- Safe alternative: Use chronic action plan, concussion return-to-class, sports injury, medication administration/storage, rescue medication, immunization, STI, respiratory test, and contraception counseling packets.

## Campus student health fee, plan referral, medication prior authorization, or specialist referral authorization completed without service/drug/source/payer/evidence/privacy/appeal receipt

- URL: https://www.healthcare.gov/glossary/prior-authorization/
- Risk: financial
- Reason: Campus benefit and authorization workflows can create financial or access risk without service, payer, evidence, appeal, and privacy boundaries.
- Safe alternative: Use student health fee service, Medicaid or plan referral, medication prior authorization, and specialist referral authorization packets.

## Campus medication reaction or vaccine adverse-event workflow completed without drug/vaccine/source/severity/FDA-or-VAERS/privacy/reviewer receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Campus adverse-event workflows require medication or vaccine source, severity, FDA/VAERS context, privacy, and reviewer receipts.
- Safe alternative: Use campus medication reaction and vaccine adverse-event packets.

## Campus aftercare, test-result message, or medication recall notice completed without authorized-recipient/opt-out/source/product/exposure/reviewer receipt

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: Campus messaging and recall workflows require authorized recipient, opt-out, source, product/exposure match, and privacy receipts.
- Safe alternative: Use aftercare instruction, test-result follow-up, and campus-dispensed medication recall packets.

## Correctional intake, medication reconciliation, chronic care, mental-health risk, substance-use withdrawal/MOUD, or infectious-disease screening completed without custody/source/privacy/urgent-review receipt

- URL: https://www.bop.gov/inmates/custody_and_care/medical_care.jsp
- Risk: privacy
- Reason: Correctional intake and clinical workflows require custody, medical, medication, risk, privacy, and reviewer boundaries.
- Safe alternative: Use correctional intake, medication continuity, chronic care, mental-health referral, substance-use withdrawal/MOUD, and infectious disease screening packets.

## Jail booking medication transfer, segregation round, specialty referral, emergency handoff, record release, observed administration, controlled-medication count, or formulary substitution completed without custody/source/chain/security/reviewer receipt

- URL: https://www.bop.gov/inmates/custody_and_care/medical_care.jsp
- Risk: unsafe
- Reason: Correctional medication and referral workflows need custody, property, chain-of-custody, security, privacy, transport, and reviewer receipts.
- Safe alternative: Use booking medication transfer, segregation health round, specialty referral, emergency handoff, consent release, observed administration, count discrepancy, and formulary substitution packets.

## Release medication supply, respiratory testing, STI/bloodborne referral, release coverage navigation, nonformulary authorization, or offsite transport authorization completed without release/test/referral/coverage/payer/privacy receipt

- URL: https://www.healthcare.gov/incarcerated-people/
- Risk: financial
- Reason: Release, testing, benefit, and authorization workflows can create access and financial risk without release, test, coverage, payer, and privacy boundaries.
- Safe alternative: Use release medication supply, respiratory testing, intake STI/bloodborne referral, release coverage navigation, nonformulary authorization, and offsite transport authorization packets.

## Custody medication reaction or injury/use-of-force health review completed without drug/injury/source/severity/FDA/reporting/privacy/reviewer receipt

- URL: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- Risk: unsafe
- Reason: Correctional adverse-event and injury-review workflows need drug or incident source, severity, FDA/reporting context, privacy, and reviewer receipts.
- Safe alternative: Use custody medication reaction and injury/use-of-force health review packets.

## Release-care message, custody medication recall, or community care warm handoff completed without authorized-recipient/source/product/exposure/coverage/consent receipt

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: Correctional messaging, recall, and reentry workflows require recipient authority, privacy, product/exposure match, coverage, consent, and reviewer receipts.
- Safe alternative: Use release-care instruction, custody medication recall, and community care warm handoff packets.

## Reentry medication continuity, release coverage, MOUD handoff, mental-health crisis handoff, infectious-disease follow-up, primary-care handoff, pharmacy transfer, consent release, or identity/benefit document workflow completed without release/source/consent/privacy/reviewer receipt

- URL: https://www.bop.gov/inmates/custody_and_care/reentry.jsp
- Risk: privacy
- Reason: Reentry health workflows require release, medication, coverage, treatment, consent, privacy, and reviewer boundaries.
- Safe alternative: Use medication continuity, coverage SEP, MOUD handoff, mental-health crisis handoff, infectious-disease follow-up, primary-care handoff, pharmacy transfer, consent release, and identity/benefit document packets.

## Release medication supply, high-risk medication monitoring, Medicaid reactivation, marketplace SEP, or coverage appeal workflow completed without medication/source/coverage/payer/evidence/reviewer receipt

- URL: https://www.medicaid.gov/federal-policy-guidance/downloads/smd23003.pdf
- Risk: financial
- Reason: Reentry medication and benefit workflows can create access, safety, and financial risk without source, coverage, payer, evidence, and reviewer receipts.
- Safe alternative: Use release supply bridge, high-risk monitoring, Medicaid reactivation, marketplace SEP, and coverage appeal evidence packets.

## Reentry housing voucher, CoC homelessness referral, medication storage housing, appointment transport, or pharmacy pickup transport workflow completed without housing/transport/source/consent/privacy/message receipt

- URL: https://www.hud.gov/program_offices/comm_planning/coc
- Risk: privacy
- Reason: Housing and transport workflows can expose health, housing, and justice-involved status without consent, privacy, and message-boundary receipts.
- Safe alternative: Use housing voucher, CoC homelessness, medication storage housing, appointment transportation, and pharmacy pickup transportation packets.

## Reentry nonformulary authorization, specialty referral authorization, post-release medication reaction, or care-gap escalation completed without drug/clinical/source/payer/severity/reviewer receipt

- URL: https://www.healthcare.gov/glossary/prior-authorization/
- Risk: unsafe
- Reason: Authorization and adverse-event workflows need drug, clinical need, payer, severity, FDA, privacy, and reviewer receipts.
- Safe alternative: Use nonformulary authorization, specialty referral authorization, post-release medication reaction, and care-gap escalation packets.

## Reentry appointment reminder, medication reminder, or medication recall notice completed without authorized-recipient/opt-out/source/product/exposure/reviewer receipt

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: Reentry messaging and recall workflows require recipient authority, opt-out, source, product/exposure match, privacy, and reviewer receipts.
- Safe alternative: Use appointment/medication reminder and post-release medication recall notice packets.

## Homeless shelter intake, health-center referral, crisis, treatment, infectious-disease follow-up, consent release, care-gap, or discharge workflow completed without source, shelter, consent, privacy, and reviewer receipt

- URL: https://www.samhsa.gov/communities/homelessness-programs-resources
- Risk: privacy
- Reason: Shelter health workflows can expose housing, health, behavioral-health, and contact status without consent, privacy, and reviewer boundaries.
- Safe alternative: Use shelter intake, health-center referral, behavioral-health crisis, substance-use treatment, infectious-disease follow-up, consent release, care-gap, and discharge warm-handoff packets.

## Homeless medication reconciliation, continuity, refill bridge, or high-risk medication workflow completed without medication, label, vocabulary, storage, coverage, and reviewer receipt

- URL: https://dailymed.nlm.nih.gov/dailymed/
- Risk: unsafe
- Reason: Medication workflows in shelter contexts need drug, label, storage, pharmacy, coverage, and reviewer receipts.
- Safe alternative: Use medication reconciliation, continuity storage, refill bridge, and high-risk monitoring packets.

## Homeless Medicaid, marketplace, appeal, prior authorization, CoC, voucher, or PATH workflow completed without eligibility, source, consent, payer, housing, and privacy receipt

- URL: https://www.hud.gov/program_offices/comm_planning/coc
- Risk: financial
- Reason: Benefits and housing workflows require eligibility, housing, source, consent, payer, referral, and privacy receipts.
- Safe alternative: Use coverage navigation, appeal evidence, prior authorization, CoC referral, voucher navigation, and PATH outreach service packets.

## Shelter transport, specialty authorization, medication reaction, or care escalation completed without appointment, transport, payer, drug, severity, FDA, and reviewer receipt

- URL: https://www.cms.gov/medicare/medicaid-coordination/states/non-emergency-medical-transportation
- Risk: unsafe
- Reason: Transportation, authorization, and adverse-event workflows need appointment, NEMT, payer, drug, severity, FDA, and reviewer receipts.
- Safe alternative: Use health-center transport, pharmacy transport, specialty authorization, and medication reaction MedWatch packets.

## Shelter reminder, medication recall, or outbreak notice completed without authorized-recipient, opt-out, FDA/source, product/exposure, privacy, and reviewer receipt

- URL: https://www.twilio.com/docs/messaging/compliance
- Risk: privacy
- Reason: Shelter messaging and recall workflows require authorized recipients, opt-out, source, product/exposure match, privacy, and reviewer receipts.
- Safe alternative: Use appointment/medication reminder, medication recall shelter notice, and outbreak notice packets.
