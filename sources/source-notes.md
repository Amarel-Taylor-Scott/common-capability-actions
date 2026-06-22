# Source Notes

First slice: cloud functions and Kubernetes workers.

Primary sources used:

- AWS Lambda official sample applications, SQS tutorial, scheduled EventBridge
  Lambda examples, and EventBridge documentation.
- Google Cloud Functions sample index and Cloud Run Jobs documentation.
- Microsoft Azure Functions trigger/binding docs and sample references.
- Kubernetes official Job and CronJob docs.
- KEDA official ScaledJob docs.
- Knative Functions docs.
- Dapr Workflow docs.

The catalog does not treat any source as trusted production code. Each source
only supports that the pattern exists and is common enough to classify as a
candidate. Promotion into Teleon requires separate implementation review,
harnessing, receipts, policy checks, and approval.

## Starting Places Added

The starting-place map adds official or primary seed families for:

- AWS serverless processing
- MCP Registry
- n8n workflows/templates
- DBOS queues/workflows
- Trigger.dev background jobs
- PydanticAI tools
- BAML structured outputs
- Instructor structured outputs
- Semantic Kernel plugins
- LangGraph workflows and agents
- Haystack ComponentTool
- Atomic Agents / Atomic Forge tools

See `sources/starting-places.json` and `reports/starting-places.md`.

## Batch 2 MCP Sources

The MCP/read-only tool wrapper batch added official source coverage for:

- MCP tools
- MCP resources
- MCP prompts
- MCP stdio and Streamable HTTP transports
- MCP HTTP authorization
- MCP schema reference
- MCP Registry API reference and terms
- `modelcontextprotocol/servers`

The catalog treats all MCP servers as candidates only. Registry appearance,
README claims, or advertised tools are not promotion authority.

## Batch 3 Workflow Template Sources

The workflow-template batch added public source coverage for:

- n8n workflow-template documentation.
- Zapier public workflow-template catalog.
- Representative n8n templates for lead enrichment, customer support, invoice
  processing, invoice reminders, payment-failure recovery, document RAG, sales
  outreach, contact classification, social publishing, spreadsheet transforms,
  and API retry/backoff.
- Representative Zapier templates for lead capture and lead enrichment.

The catalog treats these templates as pattern evidence only. It does not copy,
install, invoke, or trust any workflow implementation. Promotion into Teleon
still requires a separate adapter, fixture harness, policy review, secret-safe
configuration, receipt logging, and human approval boundaries for external
side effects such as email sends, CRM writes, refunds, payments, or social
publishing.

## Batch 4 Schema-Bound Agent And Tool Sources

The schema-bound agent/tool batch added public source coverage for:

- PydanticAI toolsets and structured output validation.
- BAML reference, CLI tests, and retry policies.
- Instructor structured-output extraction and validation retries.
- LangGraph stateful graph workflow and orchestration patterns.
- Haystack ComponentTool, PipelineTool, and Toolset wrappers.
- Semantic Kernel plugin/function import framing.
- Claude Code skills, SKILL.md frontmatter, allowed/disallowed tools,
  progressive disclosure, and dynamic context injection.
- Google ADK custom function tools and agent framework positioning.
- Atomic Agents input/output schema tools and explicit call-graph patterns.

The catalog treats all framework pages and repos as source evidence for
recurring patterns, not as trusted production code. No dependency was installed,
no skill was loaded, no plugin was imported, no framework was invoked, and no
provider call was made. Promotion into Teleon still requires local adapters,
fixture tests, policy gates, receipt logging, and human approval for boundary
expansion.

## Batch 5 Document Processing And RAG Sources

The document/RAG batch added public source coverage for:

- Microsoft MarkItDown document-to-Markdown conversion.
- Docling document conversion, PDF layout, table extraction, and parsing.
- Unstructured partitioning into typed document elements.
- Apache Tika content detection, metadata, text extraction, and server-style
  extraction.
- LangChain RAG loading, splitting, retrieval, and generation flow.
- LlamaIndex data loading and ingestion pipeline guidance.
- Haystack indexing pipeline patterns.
- Chroma collections and add-data behavior.
- Qdrant collections, points, payloads, and filtering.
- Milvus insert/upsert/delete behavior.
- LanceDB search patterns.
- Ragas and DeepEval RAG evaluation metrics.
- OWASP GenAI LLM01 prompt-injection guidance.

The catalog treats these sources as evidence for recurring document/RAG action
patterns only. No parser, vector store, OCR engine, evaluator, cloud resource,
container, paid API, or untrusted code was installed or invoked. Promotion into
Teleon still requires local adapters, fixture corpora, conversion benchmarks,
retrieval evals, policy gates, source-handle receipts, and review boundaries
for private or restricted documents.

## Batch 6 LLM Endpoint Due-Diligence Sources

The official free/limited LLM endpoint due-diligence batch added public source
coverage for:

- GitHub Models billing, responsible-use, and model catalog API docs.
- GroqCloud rate limits, OpenAI compatibility, and data-use docs.
- Gemini API rate limits, terms, and OpenAI compatibility docs.
- Mistral rate-limit tier docs and legal terms index.
- Cerebras rate-limit docs.
- Cloudflare Workers AI overview and pricing/free allocation docs.
- OpenRouter rate-limit docs.
- Hugging Face Inference Providers pricing and monthly-credit docs.
- NVIDIA Build and NIM LLM API docs.
- Together AI billing docs showing paid-required platform access.
- Fireworks pricing and adaptive rate-limit docs.
- Curated free-LLM lists as discovery-only seeds.

The catalog treats official provider docs as source authority for endpoint
classification and treats curated lists as metadata-only discovery inputs.
No provider API was called, no key was used, no paid quota was consumed, and no
endpoint adapter was executed. Promotion into Teleon still requires policy
review, budget guards, redacted request receipts, live probe approval,
provider-specific terms snapshots, and model/route eval harnesses.

## Batch 7 - Domain business worker actions

Primary-source sweep for domain worker actions:

- Stripe, QuickBooks, Xero, and Plaid for billing/accounting event workers.
- Docusign, Clio, SEC EDGAR, and OFAC for legal/compliance evidence workers.
- HL7 FHIR, CMS Blue Button, and SMART App Launch for healthcare admin boundaries.
- Zendesk and Intercom for support ticket/conversation state workers.
- HubSpot and Salesforce for CRM/GTM relationship and duplicate-preflight workers.
- EasyPost, Shippo, USITC HTS, and CBP ACE/CATAIR for logistics and trade workers.

No live API calls were made. Sources were used as public documentation and
candidate-contract evidence only.

## Batch 8 - DevOps security compliance worker actions

Primary-source sweep for DevOps/security/compliance worker actions:

- GitHub CI/CD, security alert, SBOM, attestation, and audit APIs.
- OSV, SLSA, in-toto, CycloneDX, SPDX, SARIF, and Trivy.
- AWS CloudTrail/Config/IAM Access Analyzer/Security Hub.
- Google Cloud Audit Logs and Cloud Asset Inventory.
- Azure Activity Log and Azure Resource Graph.
- Kubernetes admission/audit docs, Gatekeeper, and Kyverno policy reports.
- Prometheus Alertmanager, PagerDuty incidents, and OpenTelemetry traces/logs.

No live provider, scanner, cloud, cluster, incident, or repository API was
called. Sources were used as public documentation and candidate-contract
evidence only.

## Batch 9 - Data engineering analytics worker actions

Primary-source sweep for data engineering and analytics worker actions:

- Airbyte, dlt, Singer/Meltano, Debezium, Delta Lake, and Databricks CDF.
- dbt artifacts, tests, and freshness docs.
- Great Expectations checkpoints and validation workflows.
- OpenLineage, DataHub, and OpenMetadata.
- BigQuery, Snowflake, Iceberg, Airflow, Dagster, Census, Hightouch, RudderStack, and Segment.

No live connector, warehouse, catalog, orchestrator, quality engine, reverse-ETL,
analytics, or provider API was called. Sources were used as public
documentation and candidate-contract evidence only.

## Batch 10 - AI operations evaluation worker actions

Primary-source sweep for AI operations and evaluation worker actions:

- LangSmith evaluation, prompt management, annotation queues, and feedback.
- MLflow model evaluation and model registry.
- Phoenix experiments and prompt testing.
- Langfuse prompt-to-trace links and OpenTelemetry GenAI semantic conventions.
- Ragas, DeepEval, Promptfoo, Giskard, Humanloop, Label Studio, NIST AI RMF,
  OWASP LLM Top 10, and MLCommons benchmarks.

No live provider, eval engine, prompt registry, trace system, label tool,
red-team tool, model registry, or paid API was called. Sources were used as
public documentation and candidate-contract evidence only.

## Batch 11 - Browser Automation And Web Extraction

Primary sources were official docs or project READMEs for Playwright,
Puppeteer, Selenium, Crawlee, Scrapy, Chrome DevTools Protocol, Lighthouse CI,
axe-core, and Google Search Central robots.txt guidance. The batch focused on
source-backed browser-worker patterns: render snapshots, screenshots, visual
diffs, DOM extraction, crawl queues, robots checks, politeness throttles,
network capture, trace packs, accessibility scans, Lighthouse budgets,
downloads, PDFs, and no-submit form dry runs.

## Batch 12 - Product analytics, experimentation, and growth sources

Official sources used for product analytics, feature flags, experimentation, notifications, and recommendation worker patterns.

- Feature flags: https://posthog.com/docs/feature-flags
- Capture events: https://posthog.com/docs/product-analytics/capture-events
- Flag variations: https://launchdarkly.com/docs/home/flags/variations
- Progressive rollouts: https://launchdarkly.com/docs/home/releases/progressive-rollouts
- Evaluation API: https://openfeature.dev/docs/reference/concepts/evaluation-api/
- GrowthBook Documentation: https://docs.growthbook.io/
- Statsig Docs: https://docs.statsig.com/
- OneSignal Docs: https://documentation.onesignal.com/docs
- Create message API: https://documentation.onesignal.com/reference/create-message
- RudderStack JavaScript SDK: https://www.rudderstack.com/docs/sources/event-streams/sdks/rudderstack-javascript-sdk/
- How Amazon Personalize works: https://docs.aws.amazon.com/personalize/latest/dg/how-it-works.html
- Firebase Remote Config: https://firebase.google.com/docs/remote-config
- Feature toggles: https://docs.getunleash.io/reference/feature-toggles

## Batch 13 - Billing, metering, entitlements, and revenue operations sources

Official sources used for subscription billing, usage metering, entitlements, invoice lifecycle, revenue recovery, tax, reporting, disputes, and revenue operations worker patterns.

- Billing: https://docs.stripe.com/billing
- Receive Stripe events in your webhook endpoint: https://docs.stripe.com/webhooks
- Using webhooks with subscriptions: https://docs.stripe.com/billing/subscriptions/webhooks
- Record usage for billing with the API: https://docs.stripe.com/billing/subscriptions/usage-based/recording-usage-api
- Entitlements: https://docs.stripe.com/billing/entitlements
- How invoicing works: https://docs.stripe.com/invoicing/overview
- Revenue recovery: https://docs.stripe.com/billing/revenue-recovery
- Revenue Recognition: https://docs.stripe.com/revenue-recognition
- Provide a customer portal to your customers: https://docs.stripe.com/customer-management
- Stripe Tax: https://docs.stripe.com/tax
- Stripe reporting: https://docs.stripe.com/reports
- Disputes: https://docs.stripe.com/disputes
- Webhooks: https://developer.paddle.com/webhooks/
- Events: https://apidocs.chargebee.com/docs/api/events
- Documentation: https://openmeter.io/docs
- API quickstart: https://docs.metronome.com/guides/get-started/api-quickstart
- Welcome to Lago: https://docs.getlago.com/
- Kill Bill subscription guide: https://docs.killbill.io/latest/userguide_subscription

## Batch 14 - Identity, access, RBAC, SCIM, audit, and secrets sources

Official sources used for OAuth/OIDC, JWKS, SCIM, RBAC, IAM policy evaluation, audit logs, Kubernetes authorization and secrets, Vault leases, secret scanning, and policy-as-code worker patterns.

- OAuth 2.0 Authorization Framework: https://www.rfc-editor.org/rfc/rfc6749
- OpenID Connect Core 1.0: https://openid.net/specs/openid-connect-core-1_0.html
- OpenID Connect Discovery 1.0: https://openid.net/specs/openid-connect-discovery-1_0.html
- JSON Web Key: https://www.rfc-editor.org/rfc/rfc7517
- SCIM Core Schema: https://www.rfc-editor.org/rfc/rfc7643
- SCIM Protocol: https://www.rfc-editor.org/rfc/rfc7644
- Understanding SCIM: https://developer.okta.com/docs/concepts/scim/
- Directory Sync: https://workos.com/docs/directory-sync
- Role-Based Access Control: https://auth0.com/docs/manage-users/access-control/rbac
- JSON Web Key Sets: https://auth0.com/docs/secure/tokens/json-web-tokens/json-web-key-sets
- Using RBAC Authorization: https://kubernetes.io/docs/reference/access-authn-authz/rbac/
- Secrets: https://kubernetes.io/docs/concepts/configuration/secret/
- Policy evaluation logic: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html
- Validate policies with IAM Access Analyzer: https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-policy-validation.html
- Identity and Access Management audit logging: https://cloud.google.com/iam/docs/audit-logging
- Microsoft Entra audit logs: https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-audit-logs
- Secrets engines: https://developer.hashicorp.com/vault/docs/secrets
- Lease, Renew, and Revoke: https://developer.hashicorp.com/vault/docs/concepts/lease
- Secret scanning: https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning
- Managing personal access tokens: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens
- Create an API token: https://developer.okta.com/docs/guides/create-an-api-token/main/
- Policy Testing: https://www.openpolicyagent.org/docs/policy-testing
- OPA for Kubernetes Admission Control: https://www.openpolicyagent.org/docs/kubernetes

## Batch 15 - Privacy, data governance, retention, DLP, consent, and cross-border sources

Official and primary sources used for privacy-rights, consent, GPC, sensitive-data discovery, DLP, redaction, retention, legal hold, classification, lineage, and data-governance worker patterns.

- Regulation (EU) 2016/679: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- California Consumer Privacy Act: https://oag.ca.gov/privacy/ccpa
- Right of access: https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/right-of-access/
- Global Privacy Control: https://w3c.github.io/gpc/
- Global Privacy Control: https://globalprivacycontrol.org/
- Set up consent mode on websites: https://developers.google.com/tag-platform/security/guides/consent
- Transparency and Consent Framework: https://iabeurope.eu/transparency-consent-framework/
- Sensitive Data Protection documentation: https://cloud.google.com/sensitive-data-protection/docs
- De-identifying sensitive data: https://cloud.google.com/sensitive-data-protection/docs/deidentify-sensitive-data
- What is Amazon Macie?: https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html
- Learn about data loss prevention: https://learn.microsoft.com/en-us/purview/dlp-learn-about-dlp
- Microsoft Presidio: https://microsoft.github.io/presidio/
- Managing the lifecycle of objects: https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html
- Locking objects with Object Lock: https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html
- Manage tables: https://cloud.google.com/bigquery/docs/managing-tables
- Learn about retention policies and retention labels: https://learn.microsoft.com/en-us/purview/retention
- OpenMetadata classification: https://docs.open-metadata.org/latest/how-to-guides/data-governance/classification
- DataHub tags: https://docs.datahub.com/docs/tags/
- OpenLineage documentation: https://openlineage.io/docs/
- Components of an AWS Config Rule: https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config_components.html
- Understanding Column-level Security: https://docs.snowflake.com/en/user-guide/security-column-intro

## Batch 16 - Observability, SRE, cost, capacity, and runtime sources

Official and primary sources used for observability, alerting, incident response, SLO, Kubernetes autoscaling, KEDA, resource management, cloud budgets, cost allocation, and runtime optimization worker patterns.

- Signals: https://opentelemetry.io/docs/concepts/signals/
- OpenTelemetry semantic conventions: https://opentelemetry.io/docs/specs/semconv/
- Alerting rules: https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/
- Alertmanager: https://prometheus.io/docs/alerting/latest/alertmanager/
- Grafana Alerting: https://grafana.com/docs/grafana/latest/alerting/
- Prometheus Alerting: Turn SLOs into Alerts: https://sre.google/workbook/alerting-on-slos/
- Incident Response: https://sre.google/workbook/incident-response/
- Horizontal Pod Autoscaling: https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/
- Resource Management for Pods and Containers: https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/
- Scaling Deployments, StatefulSets & Custom Resources: https://keda.sh/docs/2.20/concepts/scaling-deployments/
- What is Amazon CloudWatch?: https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html
- What is AWS Compute Optimizer?: https://docs.aws.amazon.com/compute-optimizer/latest/ug/what-is-compute-optimizer.html
- Managing your costs with AWS Budgets: https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html
- Cloud Monitoring documentation: https://docs.cloud.google.com/monitoring/docs
- Create, edit, or delete budgets and budget alerts: https://docs.cloud.google.com/billing/docs/how-to/budgets
- Azure Monitor overview: https://learn.microsoft.com/en-us/azure/azure-monitor/fundamentals/overview
- Create and manage budgets: https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets
- OpenCost overview: https://opencost.io/docs/
- Using workflow run logs: https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs
- GitHub Actions billing: https://docs.github.com/en/billing/concepts/product-billing/github-actions

## Batch 17 - Reliability, rollback, chaos, DR, backup, and release-governance sources

Official and primary sources used for platform reliability harnesses, Kubernetes rollout/rollback safety, progressive delivery, GitOps release governance, chaos/resilience checks, disaster recovery, backup validation, and restore drills.

- Deployments: https://kubernetes.io/docs/concepts/workloads/controllers/deployment/
- Configure Liveness, Readiness and Startup Probes: https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/
- Specifying a Disruption Budget for your Application: https://kubernetes.io/docs/tasks/run-application/configure-pdb/
- Volume Snapshots: https://kubernetes.io/docs/concepts/storage/volume-snapshots/
- Safely Drain a Node: https://kubernetes.io/docs/tasks/administer-cluster/safely-drain-node/
- Running in multiple zones: https://kubernetes.io/docs/setup/best-practices/multiple-zones/
- Argo Rollouts: https://argo-rollouts.readthedocs.io/en/stable/
- Flagger: https://docs.flagger.app/
- Sync Phases and Waves: https://argo-cd.readthedocs.io/en/stable/user-guide/sync-waves/
- Flux GitOps Toolkit: https://fluxcd.io/flux/concepts/
- helm rollback: https://helm.sh/docs/helm/helm_rollback/
- Managing environments for deployment: https://docs.github.com/en/actions/deployment/targeting-different-environments/managing-environments-for-deployment
- SLSA Requirements: https://slsa.dev/spec/v1.0/requirements
- Chaos Mesh documentation: https://chaos-mesh.org/docs/
- Litmus documentation: https://docs.litmuschaos.io/
- Reliability Pillar: https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/welcome.html
- What is AWS Backup?: https://docs.aws.amazon.com/aws-backup/latest/devguide/whatisbackup.html
- Disaster recovery planning guide: https://cloud.google.com/architecture/dr-scenarios-planning-guide
- Backup and DR Service overview: https://cloud.google.com/backup-disaster-recovery/docs/concepts/backup-dr
- Azure reliability documentation: https://learn.microsoft.com/en-us/azure/reliability/
- Azure Backup overview: https://learn.microsoft.com/en-us/azure/backup/backup-overview
- Velero documentation: https://velero.io/docs/
- Disaster recovery: https://etcd.io/docs/v3.5/op-guide/recovery/

## Batch 18 - Data protection, secrets, certificates, KMS, policy, and SecOps sources

Official and primary sources used for data protection, secrets inventory and rotation, KMS/key-vault lifecycle, certificate and PKI operations, workload identity, admission-policy enforcement, runtime detection, and security operations worker patterns.

- PKI secrets engine: https://developer.hashicorp.com/vault/docs/secrets/pki
- KV secrets engine - version 2: https://developer.hashicorp.com/vault/docs/secrets/kv/kv-v2
- Database secrets engine: https://developer.hashicorp.com/vault/docs/secrets/databases
- Rotate AWS Secrets Manager secrets: https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotating-secrets.html
- AWS Key Management Service: https://docs.aws.amazon.com/kms/latest/developerguide/overview.html
- Rotating AWS KMS keys: https://docs.aws.amazon.com/kms/latest/developerguide/rotating-keys.html
- What is AWS Certificate Manager?: https://docs.aws.amazon.com/acm/latest/userguide/acm-overview.html
- Secret Manager documentation: https://docs.cloud.google.com/secret-manager/docs
- Cloud Key Management Service documentation: https://docs.cloud.google.com/kms/docs
- Azure Key Vault overview: https://learn.microsoft.com/en-us/azure/key-vault/general/overview
- Azure Key Vault secrets: https://learn.microsoft.com/en-us/azure/key-vault/secrets/overview
- Certificate resource: https://cert-manager.io/docs/usage/certificate/
- ACME Client Implementations: https://letsencrypt.org/docs/client-options/
- SPIFFE Overview: https://spiffe.io/docs/latest/spiffe-about/overview/
- SPIRE Concepts: https://spiffe.io/docs/latest/spire-about/spire-concepts/
- Kyverno ClusterPolicy: https://kyverno.io/docs/policy-types/cluster-policy/
- Constraint Templates: https://open-policy-agent.github.io/gatekeeper/website/docs/constrainttemplates/
- Validating Admission Policy: https://kubernetes.io/docs/reference/access-authn-authz/validating-admission-policy/
- Falco documentation: https://falco.org/docs/
- Manage secret scanning alerts: https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-secret-scanning-alerts
- Secrets Management Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html
- NIST SP 800-63B: https://pages.nist.gov/800-63-4/sp800-63b.html
- Cosign signing overview: https://docs.sigstore.dev/cosign/signing/overview/

## Batch 19 - Networking, service mesh, gateways, DNS, and connectivity sources

Official and primary sources used for Kubernetes networking, service mesh, Gateway API, API gateways, DNS automation, ingress/egress controls, firewall policy, load-balancer health, WAF attachment, and connectivity diagnostics.

- Service: https://kubernetes.io/docs/concepts/services-networking/service/
- Ingress: https://kubernetes.io/docs/concepts/services-networking/ingress/
- Network Policies: https://kubernetes.io/docs/concepts/services-networking/network-policies/
- DNS for Services and Pods: https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/
- Gateway API: https://gateway-api.sigs.k8s.io/
- Istio Traffic Management: https://istio.io/latest/docs/concepts/traffic-management/
- Traffic Split: https://linkerd.io/2.18/features/traffic-split/
- Overview of Network Policy: https://docs.cilium.io/en/stable/security/policy/
- What is Amazon API Gateway?: https://docs.aws.amazon.com/apigateway/latest/developerguide/welcome.html
- What is Amazon Route 53?: https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/Welcome.html
- Control traffic to your AWS resources using security groups: https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html
- Control subnet traffic with network access control lists: https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html
- Health checks for Application Load Balancer target groups: https://docs.aws.amazon.com/elasticloadbalancing/latest/application/target-group-health-checks.html
- What is AWS WAF?: https://docs.aws.amazon.com/waf/latest/developerguide/what-is-aws-waf.html
- VPC firewall rules: https://docs.cloud.google.com/firewall/docs/firewalls
- Azure network security groups overview: https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- Manage DNS records: https://developers.cloudflare.com/dns/manage-dns-records/how-to/create-dns-records/
- Kong Gateway: https://developer.konghq.com/gateway/
- Ingress-NGINX Controller: https://kubernetes.github.io/ingress-nginx/
- ExternalDNS: https://github.com/kubernetes-sigs/external-dns#readme
- CoreDNS manual: https://coredns.io/manual/toc/
- xDS configuration API overview: https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/operations/dynamic_configuration

## Batch 20 - Storage, database, cache, search, and stateful platform sources

Official sources used for object lifecycle, inventory, batch operations, Kubernetes persistent storage and StatefulSets, PostgreSQL maintenance, managed database backups, DynamoDB TTL/PITR/indexes, Redis persistence/eviction, ElastiCache snapshots, Elasticsearch/OpenSearch lifecycle, and MongoDB index/backup methods.

- Managing the lifecycle of objects: https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html
- Cataloging and analyzing your data with S3 Inventory: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory.html
- Performing object operations in bulk with Batch Operations: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops.html
- Object Lifecycle Management: https://docs.cloud.google.com/storage/docs/lifecycle
- Azure Blob Storage lifecycle management overview: https://learn.microsoft.com/en-us/azure/storage/blobs/lifecycle-management-overview
- Persistent Volumes: https://kubernetes.io/docs/concepts/storage/persistent-volumes/
- Storage Classes: https://kubernetes.io/docs/concepts/storage/storage-classes/
- Volume Snapshots: https://kubernetes.io/docs/concepts/storage/volume-snapshots/
- StatefulSets: https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/
- Routine Vacuuming: https://www.postgresql.org/docs/current/routine-vacuuming.html
- Backup and Restore: https://www.postgresql.org/docs/current/backup.html
- REINDEX: https://www.postgresql.org/docs/current/sql-reindex.html
- Introduction to backups: https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithAutomatedBackups.html
- Using time to live in DynamoDB: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TTL.html
- Enable point-in-time recovery in DynamoDB: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/PointInTimeRecovery_Howitworks.html
- Best practices for using secondary indexes in DynamoDB: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-indexes.html
- Redis persistence: https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/
- Key eviction: https://redis.io/docs/latest/develop/reference/eviction/
- Snapshot and restore: https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/backups.html
- Index lifecycle management in Elasticsearch: https://www.elastic.co/docs/manage-data/lifecycle/index-lifecycle-management
- Snapshot and restore: https://www.elastic.co/docs/deploy-manage/tools/snapshot-and-restore
- Index State Management: https://docs.opensearch.org/latest/im-plugin/ism/index/
- Indexes: https://www.mongodb.com/docs/manual/indexes/
- Backup Methods for a Self-Managed Deployment: https://www.mongodb.com/docs/manual/core/backups/

## Batch 21 - Queues, streams, event buses, CDC, webhooks, and event-driven runtime sources

Official sources used for message queues, pub/sub systems, event buses, stream processors, CDC connectors, webhook verification, KEDA scaling, Knative Eventing, and Lambda event source mappings.

- What is Amazon Simple Queue Service?: https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html
- Using dead-letter queues in Amazon SQS: https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html
- Amazon SQS visibility timeout: https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html
- What is Pub/Sub?: https://docs.cloud.google.com/pubsub/docs/overview
- Subscription properties: https://docs.cloud.google.com/pubsub/docs/subscription-properties
- Order messages: https://docs.cloud.google.com/pubsub/docs/ordering
- Dead-letter topics: https://docs.cloud.google.com/pubsub/docs/dead-letter-topics
- What Is Amazon EventBridge?: https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-what-is.html
- Rules in Amazon EventBridge: https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-rules.html
- Creating Amazon EventBridge event patterns: https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-patterns.html
- What is Amazon Kinesis Data Streams?: https://docs.aws.amazon.com/streams/latest/dev/introduction.html
- What is Amazon SNS?: https://docs.aws.amazon.com/sns/latest/dg/welcome.html
- Amazon SNS message delivery retries: https://docs.aws.amazon.com/sns/latest/dg/sns-message-delivery-retries.html
- How Lambda processes records from stream and queue-based event sources: https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html
- What is Azure Service Bus?: https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-messaging-overview
- Overview of Service Bus dead-letter queues: https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-dead-letter-queues
- Introduction to Azure Event Grid: https://learn.microsoft.com/en-us/azure/event-grid/overview
- What is Azure Event Hubs: https://learn.microsoft.com/en-us/azure/event-hubs/event-hubs-about
- CloudEvents: https://cloudevents.io/
- CloudEvents Specification: https://github.com/cloudevents/spec
- Queues: https://www.rabbitmq.com/docs/queues
- Dead Letter Exchanges: https://www.rabbitmq.com/docs/dlx
- JetStream: https://docs.nats.io/nats-concepts/jetstream
- Consumers: https://docs.nats.io/nats-concepts/jetstream/consumers
- Redis Streams: https://redis.io/docs/latest/develop/data-types/streams/
- XREADGROUP: https://redis.io/docs/latest/commands/xreadgroup/
- Debezium Documentation: https://debezium.io/documentation/reference/stable/index.html
- Debezium connector for PostgreSQL: https://debezium.io/documentation/reference/stable/connectors/postgresql.html
- Outbox Event Router: https://debezium.io/documentation/reference/stable/transformations/outbox-event-router.html
- Validating webhook deliveries: https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries
- Handling webhook deliveries: https://docs.github.com/en/webhooks/using-webhooks/handling-webhook-deliveries
- Webhooks: https://docs.stripe.com/webhooks
- Resolve webhook signature verification errors: https://docs.stripe.com/webhooks/signature
- Scaling Deployments, StatefulSets and Custom Resources: https://keda.sh/docs/2.20/concepts/scaling-deployments/
- Scaling Jobs: https://keda.sh/docs/2.20/concepts/scaling-jobs/
- Knative Eventing overview: https://knative.dev/docs/eventing/

## Batch 22 - Durable workflows, schedules, sagas, approvals, and long-running workers

Official sources used for durable workflow engines, scheduler systems, Kubernetes batch runtimes, data orchestrators, background workers, callback waits, saga compensation, human approval tasks, and long-running process workers.

- Temporal Workflow: https://docs.temporal.io/workflows
- Schedules - Python SDK: https://docs.temporal.io/develop/python/workflows/schedules
- Error handling - Python SDK: https://docs.temporal.io/develop/python/best-practices/error-handling
- Child Workflows: https://docs.temporal.io/child-workflows
- What is Step Functions?: https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html
- Discover service integration patterns in Step Functions: https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html
- Handling errors in Step Functions workflows: https://docs.aws.amazon.com/step-functions/latest/dg/concepts-error-handling.html
- What is Amazon EventBridge Scheduler?: https://docs.aws.amazon.com/scheduler/latest/UserGuide/what-is-scheduler.html
- Durable Functions overview: https://learn.microsoft.com/en-us/azure/durable-task/durable-functions/durable-functions-overview
- Durable timers: https://learn.microsoft.com/en-us/azure/durable-task/common/durable-task-timers
- Timer trigger for Azure Functions: https://learn.microsoft.com/en-us/azure/azure-functions/functions-bindings-timer
- Overview - Azure Logic Apps: https://learn.microsoft.com/en-us/azure/logic-apps/logic-apps-overview
- Workflows overview: https://docs.cloud.google.com/workflows/docs/overview
- About Cloud Scheduler: https://docs.cloud.google.com/scheduler/docs/overview
- Jobs: https://kubernetes.io/docs/concepts/workloads/controllers/job/
- CronJob: https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/
- Core Concepts - Argo Workflows: https://argo-workflows.readthedocs.io/en/latest/workflow-concepts/
- Cron Workflows - Argo Workflows: https://argo-workflows.readthedocs.io/en/latest/cron-workflows/
- DAGs: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html
- Deferrable Operators & Triggers: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/deferring.html
- Flows: https://docs.prefect.io/v3/concepts/flows
- Task runners: https://docs.prefect.io/v3/concepts/task-runners
- Schedules: https://docs.dagster.io/guides/automate/schedules
- Sensors: https://docs.dagster.io/guides/automate/sensors
- Tasks: https://docs.celeryq.dev/en/stable/userguide/tasks.html
- Periodic Tasks: https://docs.celeryq.dev/en/stable/userguide/periodic-tasks.html
- Inngest Functions: https://www.inngest.com/docs/learn/inngest-functions
- Workflow overview: https://docs.dapr.io/developing-applications/building-blocks/workflow/workflow-overview/
- Workflow patterns: https://docs.dapr.io/developing-applications/building-blocks/workflow/workflow-patterns/
- Jobs overview: https://docs.dapr.io/developing-applications/building-blocks/jobs/jobs-overview/
- Workflows: https://docs.dbos.dev/python/tutorials/workflow-tutorial
- Welcome to the Trigger.dev docs: https://trigger.dev/docs/introduction
- User tasks: https://docs.camunda.io/docs/components/modeler/bpmn/user-tasks/
- Service tasks: https://docs.camunda.io/docs/components/modeler/bpmn/service-tasks/

## Batch 23 - Agent orchestration, tool routing, memory, eval loops, and runtime control

Official sources used for AI agent orchestration, tool-use routing, handoffs, memory/state workers, sandbox boundaries, model gateways, GenAI tracing, and eval loops.

- OpenAI Agents SDK: https://openai.github.io/openai-agents-python/
- Agents: https://openai.github.io/openai-agents-python/agents/
- Handoffs: https://openai.github.io/openai-agents-python/handoffs/
- Guardrails: https://openai.github.io/openai-agents-python/guardrails/
- Tracing: https://openai.github.io/openai-agents-python/tracing/
- Working with evals: https://developers.openai.com/api/docs/guides/evals
- LangGraph overview: https://docs.langchain.com/oss/python/langgraph/overview
- Persistence: https://docs.langchain.com/oss/python/langgraph/persistence
- Interrupts: https://docs.langchain.com/oss/python/langgraph/interrupts
- Streaming: https://docs.langchain.com/oss/python/langgraph/streaming
- Agents: https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/agents.html
- Teams: https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/teams.html
- Termination: https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/termination.html
- Human-in-the-Loop: https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/human-in-the-loop.html
- Agents: https://docs.crewai.com/en/concepts/agents
- Tasks: https://docs.crewai.com/en/concepts/tasks
- Processes: https://docs.crewai.com/en/concepts/processes
- Memory: https://docs.crewai.com/en/concepts/memory
- Building an agent: https://developers.llamaindex.ai/python/framework/understanding/agent/
- Workflows: https://developers.llamaindex.ai/python/llamaagents/workflows/
- Agents: https://developers.llamaindex.ai/python/framework/module_guides/deploying/agents/
- Memory: https://developers.llamaindex.ai/python/framework/module_guides/deploying/agents/memory/
- Semantic Kernel Agent Framework: https://learn.microsoft.com/en-us/semantic-kernel/frameworks/agent/
- Semantic Kernel Agent Orchestration: https://learn.microsoft.com/en-us/semantic-kernel/frameworks/agent/agent-orchestration/
- Function calling with chat completion: https://learn.microsoft.com/en-us/semantic-kernel/concepts/ai-services/chat-completion/function-calling/
- Observability in Semantic Kernel: https://learn.microsoft.com/en-us/semantic-kernel/concepts/enterprise-readiness/observability/
- Agent: https://docs.haystack.deepset.ai/docs/agent
- Agents: https://pydantic.dev/docs/ai/core-concepts/agent/
- Tools: https://modelcontextprotocol.io/specification/2025-06-18/server/tools
- Resources: https://modelcontextprotocol.io/specification/2025-06-18/server/resources
- Roots: https://modelcontextprotocol.io/specification/2025-06-18/client/roots
- Authorization: https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization
- smolagents: https://huggingface.co/docs/smolagents/index
- What are agents?: https://huggingface.co/docs/smolagents/conceptual_guides/intro_agents
- Agents - Guided tour: https://huggingface.co/docs/smolagents/guided_tour
- Building good agents: https://huggingface.co/docs/smolagents/tutorials/building_good_agents
- Virtual Keys: https://docs.litellm.ai/docs/proxy/virtual_keys
- Restrict Model Access: https://docs.litellm.ai/docs/proxy/model_access
- Guardrails - Quick Start: https://docs.litellm.ai/docs/proxy/guardrails/quick_start
- Semantic conventions for generative AI systems: https://opentelemetry.io/docs/specs/semconv/gen-ai/
- Semantic conventions for generative client AI spans: https://opentelemetry.io/docs/specs/semconv/gen-ai/gen-ai-spans/
- LangSmith Evaluation: https://docs.langchain.com/langsmith/evaluation
- Evaluation concepts: https://docs.langchain.com/langsmith/evaluation-concepts
- LLM and Agent Evaluation: https://mlflow.org/docs/latest/genai/eval-monitor/

## Batch 24 - Browser automation, computer use, crawler governance, and visual QA

Official sources used for browser automation actionability, screenshots, traces, WebDriver/BiDi, CDP, Puppeteer, crawler queues/throttling, Stagehand, Browser Use, and computer-use safety gates.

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

## Batch 25 - Document intelligence, OCR, PDF/table/image workers, and evidence-backed processing

Official sources used for document conversion, OCR, layout analysis, table extraction, partitioning, page geometry, managed document AI processors, and human-review routing.

- docling-project/docling: https://github.com/docling-project/docling
- Docling documentation: https://docling-project.github.io/docling/
- microsoft/markitdown: https://github.com/microsoft/markitdown
- Apache Tika: https://tika.apache.org/
- Getting Started with Apache Tika: https://tika.apache.org/3.2.3/gettingstarted.html
- Tesseract User Manual: https://tesseract-ocr.github.io/tessdoc/
- OCRmyPDF documentation: https://ocrmypdf.readthedocs.io/en/latest/
- ocrmypdf/OCRmyPDF: https://github.com/ocrmypdf/OCRmyPDF
- PyMuPDF documentation: https://pymupdf.readthedocs.io/en/latest/
- jsvine/pdfplumber: https://github.com/jsvine/pdfplumber
- Camelot: PDF Table Extraction for Humans: https://camelot-py.readthedocs.io/en/master/
- tabula-py documentation: https://tabula-py.readthedocs.io/en/latest/
- Unstructured open source overview: https://docs.unstructured.io/open-source/introduction/overview
- Unstructured partitioning: https://docs.unstructured.io/open-source/core-functionality/partitioning
- PaddlePaddle/PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- EasyOCR: https://www.jaided.ai/easyocr/
- JaidedAI/EasyOCR: https://github.com/JaidedAI/EasyOCR
- What is Amazon Textract?: https://docs.aws.amazon.com/textract/latest/dg/what-is.html
- AnalyzeDocument: https://docs.aws.amazon.com/textract/latest/APIReference/API_AnalyzeDocument.html
- Document AI overview: https://docs.cloud.google.com/document-ai/docs/overview
- Process documents by using client libraries: https://docs.cloud.google.com/document-ai/docs/process-documents-client-libraries
- Azure Document Intelligence overview: https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/overview?view=doc-intel-4.0.0
- Azure Document Intelligence layout model: https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/concept-layout?view=doc-intel-4.0.0

## Batch 26 - Knowledge graph, entity resolution, reconciliation, source authority, and context quality

Official sources used for RDF/SPARQL/SHACL/PROV/JSON-LD graph standards, graph libraries, GraphRAG, metadata catalogs, entity-resolution tooling, reconciliation, and data-quality gates.

- RDF 1.1 Concepts and Abstract Syntax: https://www.w3.org/TR/rdf11-concepts/
- SPARQL 1.1 Query Language: https://www.w3.org/TR/sparql11-query/
- Shapes Constraint Language: https://www.w3.org/TR/shacl/
- PROV-O: The PROV Ontology: https://www.w3.org/TR/prov-o/
- JSON-LD 1.1: https://www.w3.org/TR/json-ld11/
- Schema.org Data Model: https://schema.org/docs/datamodel.html
- RDFLib Documentation: https://rdflib.readthedocs.io/en/stable/
- Apache Jena Documentation: https://jena.apache.org/documentation/
- RDFLib/pySHACL: https://github.com/RDFLib/pySHACL
- Neo4j GraphRAG for Python: https://neo4j.com/docs/neo4j-graphrag-python/current/
- Neo4j Vector Indexes: https://neo4j.com/docs/cypher-manual/current/indexes/semantic-indexes/vector-indexes/
- OpenLineage Object Model: https://openlineage.io/docs/spec/object-model/
- DataHub Metadata Model: https://docs.datahub.com/docs/metadata-modeling/metadata-model/
- OpenMetadata Metadata Standard: https://docs.open-metadata.org/latest/main-concepts/metadata-standard
- Splink Documentation: https://moj-analytical-services.github.io/splink/
- Dedupe Documentation: https://docs.dedupe.io/
- Python Record Linkage Toolkit Documentation: https://recordlinkage.readthedocs.io/en/latest/
- OpenRefine Reconciling: https://openrefine.org/docs/manual/reconciling
- Great Expectations GX Core Introduction: https://docs.greatexpectations.io/docs/core/introduction/
- Soda Documentation: https://docs.soda.io/
- sodadata/soda-core: https://github.com/sodadata/soda-core

## Batch 27 - Search, crawling, retrieval, indexing, and source monitoring

Official sources used for robots and sitemap policy, HTTP freshness, feed/WebSub monitoring, crawler/browser workers, content extraction, archive lookup, full-text search, vector search, and RAG retrieval evaluation.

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

## Batch 28 - Observability, evals, benchmark, incident, telemetry, and runtime health

Official sources used for telemetry pipeline integrity, scrape/export health, trace/log correlation, performance benchmarks, GenAI eval monitoring, incident communication, and runtime readiness.

- OpenTelemetry Collector: https://opentelemetry.io/docs/collector/
- OpenTelemetry Collector Configuration: https://opentelemetry.io/docs/collector/configuration/
- OpenTelemetry Protocol Specification: https://opentelemetry.io/docs/specs/otlp/
- OpenTelemetry Semantic Conventions: https://opentelemetry.io/docs/specs/semconv/
- OpenTelemetry Signals: https://opentelemetry.io/docs/concepts/signals/
- Prometheus Configuration: https://prometheus.io/docs/prometheus/latest/configuration/configuration/
- Prometheus Recording Rules: https://prometheus.io/docs/prometheus/latest/configuration/recording_rules/
- Prometheus Querying Basics: https://prometheus.io/docs/prometheus/latest/querying/basics/
- OpenMetrics Specification: https://github.com/prometheus/OpenMetrics/blob/main/specification/OpenMetrics.md
- Grafana Loki Documentation: https://grafana.com/docs/loki/latest/
- Grafana Tempo Documentation: https://grafana.com/docs/tempo/latest/
- Jaeger Documentation: https://www.jaegertracing.io/docs/latest/
- Grafana k6 Documentation: https://grafana.com/docs/k6/latest/
- Locust Documentation: https://docs.locust.io/en/stable/
- Kubernetes Liveness, Readiness, and Startup Probes: https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/
- Kubernetes Event API: https://kubernetes.io/docs/reference/kubernetes-api/cluster-resources/event-v1/
- LangSmith Evaluation Concepts: https://docs.langchain.com/langsmith/evaluation-concepts
- LangSmith Evaluation: https://docs.langchain.com/langsmith/evaluation
- MLflow LLM and Agent Evaluation: https://mlflow.org/docs/latest/genai/eval-monitor/
- Ragas Documentation: https://docs.ragas.io/en/stable/
- DeepEval Documentation: https://deepeval.com/
- Arize Phoenix Documentation: https://arize.com/docs/phoenix
- Promptfoo Intro: https://www.promptfoo.dev/docs/intro/
- Promptfoo Red Teaming: https://www.promptfoo.dev/docs/red-team/
- PagerDuty Incidents: https://support.pagerduty.com/main/docs/incidents
- PagerDuty Escalation Policy Basics: https://support.pagerduty.com/main/docs/escalation-policies
- Statuspage Getting Started: https://support.atlassian.com/statuspage/docs/get-started-with-statuspage/
- Using workflow run logs: https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs

## Batch 29 - Identity, access, secrets, policy, compliance, and security review

Official sources used for federated identity, token lifecycle, passkeys, conditional and privileged access, authorization policy, least privilege, secret delivery, compliance evidence, and supply-chain security review.

- RFC 7662: OAuth 2.0 Token Introspection: https://www.rfc-editor.org/rfc/rfc7662
- RFC 7009: OAuth 2.0 Token Revocation: https://www.rfc-editor.org/rfc/rfc7009
- RFC 8414: OAuth 2.0 Authorization Server Metadata: https://www.rfc-editor.org/rfc/rfc8414
- Web Authentication Level 3: https://www.w3.org/TR/webauthn-3/
- SAML 2.0 Core: https://docs.oasis-open.org/security/saml/v2.0/saml-core-2.0-os.pdf
- OpenID Connect Front-Channel Logout 1.0: https://openid.net/specs/openid-connect-frontchannel-1_0.html
- OpenID Connect RP-Initiated Logout 1.0: https://openid.net/specs/openid-connect-rpinitiated-1_0.html
- Cedar Policy Language Reference Guide: https://docs.cedarpolicy.com/
- Amazon Verified Permissions: https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/what-is-avp.html
- OPA Policy Testing: https://www.openpolicyagent.org/docs/policy-testing
- OPA Policy Language: https://www.openpolicyagent.org/docs/policy-language
- Microsoft Entra Conditional Access: https://learn.microsoft.com/en-us/entra/identity/conditional-access/overview
- Microsoft Entra Privileged Identity Management: https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-configure
- IAM Access Analyzer policy generation: https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-policy-generation.html
- Google Cloud role recommendations: https://docs.cloud.google.com/policy-intelligence/docs/role-recommendations-overview
- SpiceDB Schema Language Reference: https://authzed.com/docs/spicedb/concepts/schema
- SpiceDB Relationships: https://authzed.com/docs/spicedb/concepts/relationships
- External Secrets Operator: https://external-secrets.io/latest/
- SOPS: Secrets OPerationS: https://getsops.io/docs/
- Vault Audit Devices: https://developer.hashicorp.com/vault/docs/audit
- Vault Response Wrapping: https://developer.hashicorp.com/vault/docs/concepts/response-wrapping
- NIST SP 800-53 Rev. 5: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
- OSCAL: https://pages.nist.gov/OSCAL/
- CIS Critical Security Controls: https://www.cisecurity.org/controls/cis-controls-list
- About SLSA: https://slsa.dev/spec/v1.1/about
- Sigstore Rekor: https://docs.sigstore.dev/logging/overview/
- SPDX Specifications: https://spdx.dev/use/specifications/
- CycloneDX SBOM: https://cyclonedx.org/capabilities/sbom/
- NIST SP 800-63B: https://pages.nist.gov/800-63-4/sp800-63b.html

## Batch 30 - Finance, billing, payments, invoicing, tax, procurement, and accounting

Official sources used for AP, procurement, payment approval, bank reconciliation, expenses, GL accounting, tax, e-invoicing, and finance close workflows.

- Stripe Invoices API: https://docs.stripe.com/api/invoices
- Stripe Treasury Outbound Payments API: https://docs.stripe.com/api/treasury/outbound_payments
- Stripe Tax: https://docs.stripe.com/tax
- Plaid Transactions: https://plaid.com/docs/transactions/
- Xero Accounting API Invoices: https://developer.xero.com/documentation/api/accounting/invoices
- Xero Accounting API Bank Transactions: https://developer.xero.com/documentation/api/accounting/banktransactions
- QuickBooks Online Bill API: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/bill
- QuickBooks Online PurchaseOrder API: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/purchaseorder
- QuickBooks Online JournalEntry API: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/journalentry
- QuickBooks Online Vendor API: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/vendor
- Peppol BIS Billing 3.0: https://docs.peppol.eu/poacc/billing/3.0/
- ISO 20022 Message Definitions: https://www.iso20022.org/iso-20022-message-definitions
- IRS Form W-9: https://www.irs.gov/forms-pubs/about-form-w-9
- IRS Form 1099-NEC: https://www.irs.gov/forms-pubs/about-form-1099-nec
- IRS TIN Matching: https://www.irs.gov/tax-professionals/taxpayer-identification-number-tin-matching
- Odoo Accounting: https://www.odoo.com/documentation/18.0/applications/finance/accounting.html
- Odoo Expenses: https://www.odoo.com/documentation/18.0/applications/finance/expenses.html
- Coupa Purchase Orders: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/resources/transactional-resources/purchase-orders-api
- Coupa Invoices: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/resources/transactional-resources/invoices-api
- Lago Documentation: https://docs.getlago.com/
- OpenMeter Documentation: https://openmeter.io/docs

## Batch 31 - Sales, marketing, CRM, customer success, and revops

Official sources used for CRM, campaign, audience, ad conversion, support, conversation, customer-success, and revenue-operations worker actions.

- Salesforce Lead Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_lead.htm
- Salesforce Opportunity Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_opportunity.htm
- Salesforce CampaignMember Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_campaignmember.htm
- Salesforce Task Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_task.htm
- Salesforce OpportunityContactRole Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_opportunitycontactrole.htm
- Salesforce Duplicate Management: https://help.salesforce.com/s/articleView?id=sf.managing_duplicates_overview.htm&type=5
- HubSpot CRM Contacts: https://developers.hubspot.com/docs/api-reference/crm-contacts-v3/guide
- HubSpot CRM Companies: https://developers.hubspot.com/docs/api-reference/crm-companies-v3/guide
- HubSpot CRM Deals: https://developers.hubspot.com/docs/api-reference/crm-deals-v3/guide
- HubSpot CRM Associations: https://developers.hubspot.com/docs/api-reference/crm-associations-v4/guide
- HubSpot CRM Owners: https://developers.hubspot.com/docs/api-reference/crm-owners-v3/guide
- HubSpot Marketing Events: https://developers.hubspot.com/docs/api-reference/marketing-marketing-events-v3/guide
- Mailchimp Marketing API List Members: https://mailchimp.com/developer/marketing/api/list-members/
- Mailchimp Marketing API Campaigns: https://mailchimp.com/developer/marketing/api/campaigns/
- Braze Send Messages API: https://www.braze.com/docs/api/endpoints/messaging/send_messages/post_send_messages
- Braze User Track API: https://www.braze.com/docs/api/endpoints/user_data/post_user_track
- Google Ads API Conversions: https://developers.google.com/google-ads/api/docs/conversions/overview
- Google Ads API Customer Match: https://developers.google.com/google-ads/api/docs/remarketing/audience-segments/customer-match/get-started
- Zendesk Tickets API: https://developer.zendesk.com/api-reference/ticketing/tickets/tickets/
- Zendesk Webhooks: https://developer.zendesk.com/documentation/webhooks/
- Intercom Conversations API: https://developers.intercom.com/docs/references/rest-api/api.intercom.io/conversations/conversation/
- Intercom Webhooks: https://developers.intercom.com/docs/references/rest-api/webhooks/webhook-models/

## Batch 32 - HR, recruiting, payroll, workforce, learning, and people-ops

Official sources used for ATS, HRIS, payroll, SCIM provisioning, calendar scheduling, LMS, tax-withholding, labor, leave, and offboarding worker actions.

- Greenhouse Harvest API: https://developers.greenhouse.io/harvest.html
- Greenhouse Harvest v3: https://harvestdocs.greenhouse.io/
- Lever API Documentation: https://hire.lever.co/developer/documentation
- Ashby API Introduction: https://developers.ashbyhq.com/reference/introduction
- BambooHR API Reference: https://documentation.bamboohr.com/reference
- Gusto Embedded Payroll API: https://docs.gusto.com/embedded-payroll/docs/introduction
- SCIM Core Schema RFC 7643: https://www.rfc-editor.org/rfc/rfc7643
- SCIM Protocol RFC 7644: https://www.rfc-editor.org/rfc/rfc7644
- Microsoft Graph User Resource: https://learn.microsoft.com/en-us/graph/api/resources/user?view=graph-rest-1.0
- Okta User Lifecycle API: https://developer.okta.com/docs/api/openapi/okta-management/management/tags/userlifecycle
- Google Calendar Events API: https://developers.google.com/workspace/calendar/api/v3/reference/events
- Canvas LMS REST API: https://canvas.instructure.com/doc/api/
- Microsoft Graph Education APIs: https://learn.microsoft.com/en-us/graph/api/resources/education-overview?view=graph-rest-1.0
- IRS Form W-4: https://www.irs.gov/forms-pubs/about-form-w-4
- USCIS Form I-9: https://www.uscis.gov/i-9
- DOL Fair Labor Standards Act: https://www.dol.gov/agencies/whd/flsa
- DOL Family and Medical Leave Act: https://www.dol.gov/agencies/whd/fmla
- GitHub Organization Members API: https://docs.github.com/en/rest/orgs/members

## Batch 33 - Legal, contracts, governance, procurement-adjacent, and board-ops

Official sources used for contract intake, e-signature, legal hold, matter, filings, company registry, board packet, procurement contract, and open-source license obligation worker actions.

- Docusign eSignature Envelopes: https://developers.docusign.com/docs/esign-rest-api/reference/envelopes/envelopes/
- Docusign eSignature Templates: https://developers.docusign.com/docs/esign-rest-api/reference/templates/templates/
- Docusign Connect Webhooks: https://developers.docusign.com/platform/webhooks/connect/
- Dropbox Sign Send Signature Request: https://developers.hellosign.com/api/signature-request/send
- Acrobat Sign Developer Guide: https://opensource.adobe.com/acrobat-sign/developer_guide/index.html
- Google Vault Holds API: https://developers.google.com/vault/reference/rest/v1/matters.holds
- Clio API Reference: https://docs.developers.clio.com/api-reference/
- SEC EDGAR APIs: https://www.sec.gov/search-filings/edgar-application-programming-interfaces
- SEC Forms List: https://www.sec.gov/about/forms/sec-forms
- Companies House API Overview: https://developer.company-information.service.gov.uk/
- Open Contracting Data Standard: https://standard.open-contracting.org/latest/en/
- Microsoft Graph DriveItem: https://learn.microsoft.com/en-us/graph/api/resources/driveitem?view=graph-rest-1.0
- Microsoft Graph Event: https://learn.microsoft.com/en-us/graph/api/resources/event?view=graph-rest-1.0
- SPDX Specification 3.0.1: https://spdx.github.io/spdx-spec/v3.0.1/
- SPDX License List: https://spdx.org/licenses/
- GitHub Licenses API: https://docs.github.com/en/rest/licenses/licenses
- Coupa Purchase Orders: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/resources/transactional-resources/purchase-orders-api

## Batch 34 - Insurance, risk, claims, real estate, facilities, and asset management

Official and standards-oriented sources used for insurance policy/claims, hazard/risk, real estate, mortgage, facilities, environmental compliance, safety, and asset-lifecycle worker actions.

- NAIC About: https://content.naic.org/about
- ACORD Data Standards: https://www.acord.org/standards-architecture/acord-data-standards
- FEMA National Risk Index / RAPT Transition: https://hazards.fema.gov/nri/
- National Weather Service API: https://www.weather.gov/documentation/services-web-api
- NOAA Storm Events Database: https://www.ncei.noaa.gov/stormevents/
- USGS Earthquake Catalog API: https://earthquake.usgs.gov/fdsnws/event/1/
- RESO Web API: https://www.reso.org/reso-web-api/
- RESO Data Dictionary: https://www.reso.org/data-dictionary/
- MISMO Residential Specifications: https://www.mismo.org/standards-and-resources/residential-specifications
- ENERGY STAR Portfolio Manager Web Services: https://portfoliomanager.energystar.gov/webservices/home
- EPA ECHO Web Services: https://echo.epa.gov/tools/web-services
- OSHA Establishment Search: https://www.osha.gov/ords/imis/establishment.html
- Open311: https://www.open311.org/
- Snipe-IT API Overview: https://snipe-it.readme.io/reference/api-overview

## Batch 35 - Manufacturing, supply chain, warehouse, field service, fleet, and IoT

Official and standards-oriented sources used for manufacturing execution, industrial telemetry, supply-chain traceability, warehouse operations, field service, fleet position, and IoT sensing worker actions.

- GS1 EPCIS Standard: https://ref.gs1.org/standards/epcis/
- GS1 Core Business Vocabulary: https://ref.gs1.org/standards/cbv/
- MTConnect Documentation: https://docs.mtconnect.org/
- OPC UA: https://opcfoundation.org/about/opc-technologies/opc-ua/
- MQTT Specifications: https://mqtt.org/mqtt-specification/
- Sparkplug 3.0.0 Specification: https://sparkplug.eclipse.org/specification/version/3.0/documents/sparkplug-specification-3.0.0.pdf
- OGC SensorThings API Part 1: Sensing: https://docs.ogc.org/is/18-088/18-088.html
- ThingsBoard Time-Series Data: https://thingsboard.io/docs/user-guide/digital-twins/time-series-data/
- NISTIR 8183 Cybersecurity Framework Manufacturing Profile: https://csrc.nist.gov/pubs/ir/8183/final
- GTFS Realtime Reference: https://gtfs.org/documentation/realtime/reference/
- RFC 7946 GeoJSON: https://datatracker.ietf.org/doc/html/rfc7946
- Open311: https://www.open311.org/
- Snipe-IT API Overview: https://snipe-it.readme.io/reference/api-overview

## Batch 36 - Retail, ecommerce, marketplace, merchandising, returns, and omnichannel

Official and standards-oriented sources used for retail catalog, orders, inventory, marketplace listing, product structured data, payments, refunds, returns, and omnichannel worker actions.

- Shopify Admin GraphQL Order: https://shopify.dev/docs/api/admin-graphql/latest/objects/order
- Shopify Admin GraphQL Product: https://shopify.dev/docs/api/admin-graphql/latest/objects/product
- Shopify Admin GraphQL InventoryLevel: https://shopify.dev/docs/api/admin-graphql/latest/objects/inventorylevel
- Shopify Admin GraphQL Return: https://shopify.dev/docs/api/admin-graphql/latest/objects/return
- BigCommerce Orders V2: https://docs.bigcommerce.com/developer/api-reference/rest/admin/management/orders
- Amazon Selling Partner API Orders v0: https://developer-docs.amazon.com/sp-api/reference/orders-v0
- eBay Inventory API createOrReplaceInventoryItem: https://developer.ebay.com/api-docs/sell/inventory/resources/inventory_item/methods/createOrReplaceInventoryItem
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Catalog API: https://developer.squareup.com/reference/square/catalog-api
- Square Inventory API: https://developer.squareup.com/reference/square/inventory-api
- Square Refunds API: https://developer.squareup.com/reference/square/refunds-api
- Stripe Payment Intents API: https://docs.stripe.com/api/payment_intents
- Stripe Refunds API: https://docs.stripe.com/api/refunds
- Google Merchant API: https://developers.google.com/merchant/api
- Schema.org Product: https://schema.org/Product
- Schema.org Offer: https://schema.org/Offer
- Google Product Structured Data: https://developers.google.com/search/docs/appearance/structured-data/product
- GS1 Digital Link: https://ref.gs1.org/standards/digital-link/

## Batch 37 - Travel, hospitality, reservations, ticketing, events, and guest operations

Official and standards-oriented sources used for flight offer/order, lodging ARI/reservation, hotel operations, restaurant reservations, event discovery, ticket reserve/commit, guest profile, calendar sync, and payment/refund worker actions.

- IATA Distribution with Offers and Orders (NDC): https://www.iata.org/en/programs/airline-distribution/retailing/ndc/
- IATA ONE Record Specification: https://iata-cargo.github.io/ONE-Record/stable/
- Amadeus Flight APIs Tutorial: https://developers.amadeus.com/self-service/apis-docs/guides/developer-guides/resources/flights/
- Google Hotel Prices ARI Overview: https://developers.google.com/hotels/hotel-prices/dev-guide/ari-overview
- Mews Connector API: https://docs.mews.com/connector-api/
- Oracle Hospitality Integration Platform: https://docs.oracle.com/en/industries/hospitality/integration-platform/
- OpenTravel: https://opentravel.org/
- Ticketmaster Discovery API: https://developer.ticketmaster.com/products-and-docs/apis/discovery-api/v2/
- Ticketmaster Partner API: https://developer.ticketmaster.com/products-and-docs/apis/partner/
- Google Calendar Events API: https://developers.google.com/workspace/calendar/api/v3/reference/events
- Schema.org Event: https://schema.org/Event
- Schema.org Ticket: https://schema.org/Ticket
- Schema.org Reservation: https://schema.org/Reservation
- Schema.org LodgingReservation: https://schema.org/LodgingReservation
- Schema.org FlightReservation: https://schema.org/FlightReservation
- Schema.org FoodEstablishmentReservation: https://schema.org/FoodEstablishmentReservation
- Schema.org EventReservation: https://schema.org/EventReservation
- Stripe Payment Intents API: https://docs.stripe.com/api/payment_intents
- Stripe Refunds API: https://docs.stripe.com/api/refunds

## Batch 38 - Education, campus operations, grants, research administration, and academic workflows

Official sources used for student rosters, LMS/LTI/gradebook flows, learning analytics, campus scheduling, student account lifecycle, FERPA/accessibility gates, grant submissions, awards, researcher profiles, scholarly metadata, and organization reconciliation.

- 1EdTech OneRoster: https://www.1edtech.org/standards/oneroster
- 1EdTech Learning Tools Interoperability: https://www.1edtech.org/standards/lti
- 1EdTech Caliper Analytics: https://www.1edtech.org/standards/caliper
- Google Classroom API: https://developers.google.com/workspace/classroom/reference/rest
- Microsoft Graph Education APIs: https://learn.microsoft.com/en-us/graph/api/resources/education-overview?view=graph-rest-1.0
- Canvas LMS REST API: https://canvas.instructure.com/doc/api/
- Moodle Web Service API Functions: https://docs.moodle.org/dev/Web_service_API_functions
- Ed-Fi API Design Guidelines: https://docs.ed-fi.org/reference/data-exchange/api-guidelines/design-and-implementation-guidelines/api-design-guidelines/
- Google Workspace Admin SDK Directory API: https://developers.google.com/workspace/admin/directory/reference/rest
- Google Calendar Events API: https://developers.google.com/workspace/calendar/api/v3/reference/events
- Grants.gov Applicant System-to-System: https://www.grants.gov/system-to-system/applicant-system-to-system
- NIH RePORTER API: https://api.reporter.nih.gov/
- ORCID API Tutorial: Read Data on a Record: https://info.orcid.org/documentation/api-tutorials/api-tutorial-read-data-on-a-record/
- Crossref REST API: https://www.crossref.org/documentation/retrieve-metadata/rest-api/
- DataCite REST API: https://support.datacite.org/docs/api
- ROR REST API: https://ror.readme.io/docs/rest-api
- Family Educational Rights and Privacy Act Regulations: https://studentprivacy.ed.gov/ferpa
- Web Content Accessibility Guidelines 2.2: https://www.w3.org/TR/WCAG22/
- IPEDS Use The Data: https://nces.ed.gov/ipeds/use-the-data
- College Scorecard API Documentation: https://collegescorecard.ed.gov/data/api-documentation/
- OpenAlex API Overview: https://developers.openalex.org/

## Batch 39 - Media, publishing, creator ops, content provenance, rights, moderation, and editorial workflows

Official sources used for CMS publishing, media assets, video metadata, captions, creator operations, C2PA/IPTC provenance, Creative Commons rights, structured data, ActivityPub, moderation reports, SafeSearch, and editorial annotation workflows.

- WordPress REST API Posts: https://developer.wordpress.org/rest-api/reference/posts/
- WordPress REST API Media: https://developer.wordpress.org/rest-api/reference/media/
- Ghost Admin API: https://docs.ghost.org/admin-api/
- Contentful Content Management API: https://www.contentful.com/developers/docs/references/content-management-api/
- Sanity Content Lake HTTP API: https://www.sanity.io/docs/http-reference
- YouTube Data API Videos: https://developers.google.com/youtube/v3/docs/videos
- YouTube Data API Comments Moderation: https://developers.google.com/youtube/v3/docs/comments/setModerationStatus
- Vimeo API Reference: https://developer.vimeo.com/api/reference
- C2PA Content Credentials Technical Specification: https://spec.c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification.html
- IPTC Photo Metadata Standard: https://iptc.org/standards/photo-metadata/iptc-standard/
- IPTC NewsML-G2: https://iptc.org/standards/newsml-g2/
- schema.org CreativeWork: https://schema.org/CreativeWork
- schema.org MediaObject: https://schema.org/MediaObject
- schema.org Article: https://schema.org/Article
- Creative Commons Licenses: https://creativecommons.org/cc-licenses/
- Creative Commons Rights Expression Language: https://creativecommons.org/ns
- W3C ActivityPub: https://www.w3.org/TR/activitypub/
- Mastodon Reports API: https://docs.joinmastodon.org/methods/reports/
- Google Cloud Vision SafeSearch: https://docs.cloud.google.com/vision/docs/detecting-safe-search
- W3C Web Annotation Data Model: https://www.w3.org/TR/annotation-model/
- Google Article Structured Data: https://developers.google.com/search/docs/appearance/structured-data/article
- Google Video Structured Data: https://developers.google.com/search/docs/appearance/structured-data/video
- Google Image License Metadata: https://developers.google.com/search/docs/appearance/structured-data/image-license-metadata

## Batch 40 - Energy, utilities, climate, grid operations, sustainability, and environmental compliance workflows

Official sources used for utility usage data, building benchmarking, grid demand and market data, demand response, reliability evidence, climate/weather features, GHG accounting, renewable claims, air quality, water data, and facility environmental compliance workflows.

- EIA Open Data API: https://www.eia.gov/opendata/
- NOAA Climate Data Online API: https://www.ncei.noaa.gov/cdo-web/webservices/v2
- NASA POWER API: https://power.larc.nasa.gov/docs/services/api/
- NREL Developer Network APIs: https://developer.nrel.gov/docs/
- EPA Air Quality System API: https://aqs.epa.gov/aqsweb/documents/data_api.html
- AirNow API Documentation: https://docs.airnowapi.org/
- EPA ECHO Web Services: https://echo.epa.gov/tools/web-services
- EPA GHGRP Reported Data: https://www.epa.gov/ghgreporting/ghgrp-reported-data
- ENERGY STAR Portfolio Manager Web Services: https://portfoliomanager.energystar.gov/webservices/home
- Green Button Data: https://www.greenbuttondata.org/
- OpenADR Alliance: https://www.openadr.org/
- NERC Reliability Standards: https://www.nerc.com/standards/reliability-standards
- Elexon Insights Solution API: https://developer.data.elexon.co.uk/
- USGS Water Services: https://waterservices.usgs.gov/
- GHG Protocol Corporate Standard: https://ghgprotocol.org/corporate-standard
- GHG Protocol Scope 2 Guidance: https://ghgprotocol.org/scope-2-guidance
- EPA eGRID: https://www.epa.gov/egrid
- EPA Scope 1 and Scope 2 Inventory Guidance: https://www.epa.gov/climateleadership/scope-1-and-scope-2-inventory-guidance
- EPA Renewable Energy Certificates: https://www.epa.gov/green-power-markets/renewable-energy-certificates-recs
- EPA U.S. Renewable Electricity Market: https://www.epa.gov/green-power-markets/us-renewable-electricity-market
- EPA Greenhouse Gas Equivalencies Calculator: https://www.epa.gov/energy/greenhouse-gas-equivalencies-calculator

## Batch 41 - Agriculture, food systems, land use, forestry, water management, and natural-resource operations workflows

Official sources used for agriculture statistics, crop cover, soil survey, farm economics, market news, food nutrients, food recall enforcement, forestry inventory, research datasets, land cover, Landsat scene selection, FIRMS fire hotspots, LANDFIRE fuels/vegetation, biodiversity occurrence data, water services, water quality, WATERS hydrology, and FAOSTAT food/agriculture data.

- USDA NASS QuickStats API: https://quickstats.nass.usda.gov/api
- USDA NASS Cropland Data Layer: https://www.nass.usda.gov/Research_and_Science/Cropland/SARS1a.php
- USDA NRCS Soil Data Access: https://sdmdataaccess.sc.egov.usda.gov/
- USDA ERS Developer: https://www.ers.usda.gov/developer/
- USDA ERS Data APIs: https://www.ers.usda.gov/developer/data-apis/
- USDA ERS Geospatial APIs: https://www.ers.usda.gov/developer/geospatial-apis/
- USDA AMS MyMarketNews API: https://mymarketnews.ams.usda.gov/mymarketnews-api
- USDA FoodData Central API: https://fdc.nal.usda.gov/api-guide.html
- openFDA Food Enforcement API: https://open.fda.gov/apis/food/enforcement/
- USFS FIA DataMart: https://apps.fs.usda.gov/fia/datamart/datamart.html
- USFS Research Data Archive: https://www.fs.usda.gov/rds/archive/
- USGS National Land Cover Database: https://www.usgs.gov/centers/eros/science/national-land-cover-database
- USGS LandsatLook STAC API: https://landsatlook.usgs.gov/stac-server/
- NASA FIRMS API: https://firms.modaps.eosdis.nasa.gov/api/
- LANDFIRE: https://www.landfire.gov/
- GBIF API Reference: https://techdocs.gbif.org/en/openapi/
- USGS Water Services: https://waterservices.usgs.gov/
- Water Quality Portal Web Services: https://www.waterqualitydata.us/webservices_documentation/
- EPA WATERS Web Services: https://www.epa.gov/waterdata/waters-web-services
- FAOSTAT: https://www.fao.org/faostat/en/#data

## Batch 42 - Telecommunications, media delivery, edge networks, CDN, streaming operations, and communications compliance workflows

Official sources used for CDN cache purge/invalidation, edge configuration, HTTP caching, QUIC/HTTP/3, HLS/low-latency streaming, browser media buffering, WebRTC stats, HTTP telemetry, messaging compliance, STIR/SHAKEN, robocall mitigation, broadband reporting, and network API workflows.

- Amazon CloudFront CreateInvalidation API: https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_CreateInvalidation.html
- Cloudflare Cache Purge API: https://developers.cloudflare.com/api/resources/cache/methods/purge/
- Fastly API Reference: https://www.fastly.com/documentation/reference/api/
- Google Cloud CDN Documentation: https://cloud.google.com/cdn/docs
- Azure Content Delivery Network Overview: https://learn.microsoft.com/en-us/azure/cdn/cdn-overview
- RFC 9111 HTTP Caching: https://www.rfc-editor.org/rfc/rfc9111
- RFC 9110 HTTP Semantics: https://www.rfc-editor.org/rfc/rfc9110
- RFC 9000 QUIC: https://www.rfc-editor.org/rfc/rfc9000
- RFC 9114 HTTP/3: https://www.rfc-editor.org/rfc/rfc9114
- RFC 8216 HTTP Live Streaming: https://datatracker.ietf.org/doc/html/rfc8216
- Apple HTTP Live Streaming: https://developer.apple.com/streaming/
- W3C Media Source Extensions: https://www.w3.org/TR/media-source-2/
- W3C WebRTC: https://www.w3.org/TR/webrtc/
- W3C WebRTC Stats: https://www.w3.org/TR/webrtc-stats/
- OpenTelemetry HTTP Semantic Conventions: https://opentelemetry.io/docs/specs/semconv/http/
- Twilio Messages Resource: https://www.twilio.com/docs/messaging/api/message-resource
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- FCC Call Authentication: https://www.fcc.gov/call-authentication
- FCC Robocall Mitigation Database: https://www.fcc.gov/robocall-mitigation-database
- FCC Broadband Data Collection: https://www.fcc.gov/BroadbandData
- GSMA Open Gateway: https://www.gsma.com/solutions-and-impact/technologies/networks/gsma-open-gateway/

## Batch 43 - Gaming, interactive entertainment, app stores, digital goods, virtual worlds, and live operations workflows

Official sources used for app-store publishing, in-app purchases, game services, Steamworks commerce/inventory/builds, PlayFab economy/UGC, Unity LiveOps/Cloud Code, Epic/Roblox services, Discord/Twitch community integrations, glTF, OpenXR, WebXR, and age-rating workflows.

- App Store Connect API: https://developer.apple.com/documentation/appstoreconnectapi
- Google Play Developer API: https://developers.google.com/android-publisher
- Google Play Billing: https://developer.android.com/google/play/billing
- Google Play Games Services: https://developers.google.com/games/services
- Steamworks Web API Overview: https://partner.steamgames.com/doc/webapi_overview
- Steam Microtransactions: https://partner.steamgames.com/doc/features/microtransactions
- Steam Inventory Service: https://partner.steamgames.com/doc/features/inventory
- SteamPipe Uploading To Steam: https://partner.steamgames.com/doc/sdk/uploading
- PlayFab Documentation: https://learn.microsoft.com/en-us/gaming/playfab/
- PlayFab Economy v2: https://learn.microsoft.com/en-us/gaming/playfab/economy-monetization/
- Unity Services Overview: https://docs.unity.com/en-us/services
- Unity Cloud Code: https://docs.unity.com/en-us/cloud-code
- Epic Online Services Documentation: https://dev.epicgames.com/docs/epic-online-services
- Roblox Open Cloud: https://create.roblox.com/docs/cloud
- Discord Developer Platform: https://discord.com/developers/docs/intro
- Twitch API: https://dev.twitch.tv/docs/api/
- glTF 2.0 Specification: https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html
- OpenXR 1.1 Specification: https://registry.khronos.org/OpenXR/specs/1.1/html/xrspec.html
- WebXR Device API: https://www.w3.org/TR/webxr/
- International Age Rating Coalition: https://www.globalratings.com/
- ESRB Ratings Guide: https://www.esrb.org/ratings-guide/

## Batch 44 - Public sector, civic services, permitting, elections, emergency management, and grants administration workflows

Official sources used for grant discovery/reporting, SAM entity/exclusion/opportunity checks, USAspending reconciliation, regulatory dockets, Federal Register monitoring, Login.gov readiness, Vote.gov/EAC election administration, CISA election-security context, NWS/FEMA emergency data, Open311 civic requests, Census geocoding, Data.gov cataloging, and FedRAMP marketplace evidence.

- Search Grants: https://www.grants.gov/search-grants
- Grant Reporting: https://www.grants.gov/learn-grants/grant-reporting
- SAM.gov Entity Management API: https://open.gsa.gov/api/entity-api/
- SAM.gov Exclusions API: https://open.gsa.gov/api/exclusions-api/
- SAM.gov Get Opportunities Public API: https://open.gsa.gov/api/get-opportunities-public-api/
- USAspending API: https://api.usaspending.gov/docs/
- Regulations.gov API: https://open.gsa.gov/api/regulationsgov/
- Federal Register API Documentation: https://www.federalregister.gov/developers/documentation/api/v1
- Login.gov Developer Guide: https://developers.login.gov/
- Vote.gov: https://vote.gov/
- EAC Election Management Guidelines: https://www.eac.gov/election-officials/election-management-guidelines
- EAC Voluntary Voting System Guidelines: https://www.eac.gov/voting-equipment/voluntary-voting-system-guidelines
- CISA Election Security: https://www.cisa.gov/topics/election-security
- NWS API Web Service: https://www.weather.gov/documentation/services-web-api
- Open311 GeoReport v2: https://wiki.open311.org/GeoReport_v2/
- Census Geocoding Services API: https://geocoding.geo.census.gov/geocoder/Geocoding_Services_API.html
- Data.gov Catalog: https://catalog.data.gov/
- FedRAMP Marketplace: https://www.fedramp.gov/
- OpenFEMA API: https://www.fema.gov/about/openfema/api
- Integrated Public Alert and Warning System: https://www.fema.gov/emergency-managers/practitioners/integrated-public-alert-warning-system

## Batch 45 - Education, workforce development, credentialing, admissions, student services, and learning operations workflows

Official sources used for K-12 and postsecondary data standards, roster/gradebook exchange, LMS and classroom APIs, LTI tool launches, learning analytics, xAPI, digital credentials, credential registries, institution/program data, student privacy, workforce APIs, admissions, advising, accommodations, financial aid, and learning operations workflows.

- Ed-Fi Data Standard: https://docs.ed-fi.org/reference/data-exchange/data-standard/
- CEDS Data Model: https://ceds.ed.gov/dataModel.aspx
- CEDS Connect: https://ceds.ed.gov/connect.aspx
- 1EdTech OneRoster: https://www.1edtech.org/standards/oneroster
- 1EdTech Learning Tools Interoperability: https://www.1edtech.org/standards/lti
- 1EdTech Open Badges: https://www.1edtech.org/standards/open-badges
- 1EdTech Comprehensive Learner Record: https://www.1edtech.org/standards/clr
- 1EdTech Caliper Analytics: https://www.1edtech.org/standards/caliper
- 1EdTech CASE: https://www.1edtech.org/standards/case
- Google Classroom API: https://developers.google.com/workspace/classroom
- Microsoft Graph Education APIs: https://learn.microsoft.com/en-us/graph/api/resources/education-overview
- Canvas LMS REST API: https://canvas.instructure.com/doc/api/
- Moodle External Services: https://moodledev.io/docs/5.0/apis/subsystems/external
- IPEDS Use The Data: https://nces.ed.gov/ipeds/use-the-data
- College Scorecard Data: https://collegescorecard.ed.gov/data/
- Student Privacy FERPA Guidance: https://studentprivacy.ed.gov/resources/eligible-student-guide-family-educational-rights-and-privacy-act-ferpa
- Student Privacy Data Security Checklist: https://studentprivacy.ed.gov/resources/data-security-checklist
- Credential Engine CTDL Handbook: https://credreg.net/ctdl/handbook
- O*NET Web Services: https://services.onetcenter.org/
- CareerOneStop Web API: https://www.careeronestop.org/Developers/WebAPI/web-api.aspx
- ADL Experience API Standard: https://www.adlnet.gov/projects/xapi/
- Federal Student Aid FAFSA School-State Data: https://studentaid.gov/data-center/student/application-volume/fafsa-school-state

## Batch 46 - Scientific research, labs, grants, clinical studies, instrumentation, and research data management workflows

Official sources used for clinical-study registries, study-data standards, FHIR study metadata, NCBI/PubMed/SRA/BioSample/GenBank workflows, NIH DMS/public-access/clinical-trial policies, NSF award/proposal context, DataCite/Zenodo repository deposits, RO-Crate/CWL/CFF reproducibility metadata, FAIR principles, protocols.io method snapshots, openFDA public safety datasets, and NIST NVLAP laboratory accreditation workflows.

- ClinicalTrials.gov Data API: https://clinicaltrials.gov/data-api/about-api
- ClinicalTrials.gov API Reference: https://clinicaltrials.gov/data-api/api
- CDISC SDTM: https://www.cdisc.org/standards/foundational/sdtm
- CDISC Define-XML: https://www.cdisc.org/standards/data-exchange/define-xml
- HL7 FHIR ResearchStudy: https://hl7.org/fhir/researchstudy.html
- NCBI Entrez Programming Utilities: https://www.ncbi.nlm.nih.gov/books/NBK25499/
- NCBI SRA Submission Quick Start: https://www.ncbi.nlm.nih.gov/sra/docs/submit/
- NCBI BioProject And BioSample Submission: https://www.ncbi.nlm.nih.gov/sra/docs/submitbio/
- NCBI GenBank Submission: https://www.ncbi.nlm.nih.gov/genbank/submit/
- NIH Data Management And Sharing Policy: https://grants.nih.gov/policy-and-compliance/policy-topics/sharing-policies/dms
- NIH Clinical Trials Registration And Results Reporting: https://grants.nih.gov/policy-and-compliance/policy-topics/clinical-trials/registration-reporting
- NIH Public Access Policy: https://grants.nih.gov/policy-and-compliance/policy-topics/public-access
- NSF Proposal And Award Policies And Procedures Guide: https://nsf-gov-resources.nsf.gov/files/nsf26001.pdf
- NSF Award Search: https://www.nsf.gov/awardsearch/
- DataCite REST API: https://support.datacite.org/docs/api
- Zenodo Developers: https://developers.zenodo.org/
- RO-Crate Specification: https://www.researchobject.org/ro-crate/1.1/
- Common Workflow Language v1.2: https://www.commonwl.org/v1.2/
- Citation File Format: https://citation-file-format.github.io/
- openFDA API: https://open.fda.gov/apis/
- FAIR Principles: https://www.go-fair.org/fair-principles/
- protocols.io Developers: https://www.protocols.io/developers
- NIST NVLAP: https://www.nist.gov/nvlap

## Batch 47 - Research compute, HPC, notebooks, bioinformatics, ML experiments, simulation, and artifact provenance workflows

Official sources used for notebook formats and sessions, parameterized notebooks, ML experiments, Kubeflow pipelines, Nextflow/nf-core/Snakemake/WDL workflows, Slurm, Lmod, MPI, Dask, Ray, PyTorch/TensorFlow distributed training, OpenLineage, W3C PROV, OCI image digests, Bioconda environments, CycloneDX SBOMs, Kubernetes Jobs, and DVC experiment workflows.

- Jupyter Notebook Format: https://nbformat.readthedocs.io/en/latest/format_description.html
- Jupyter Server REST API: https://jupyter-server.readthedocs.io/en/latest/developers/rest-api.html
- Papermill Usage: https://papermill.readthedocs.io/en/latest/usage-execute.html
- MLflow Tracking: https://mlflow.org/docs/latest/tracking.html
- Kubeflow Pipelines: https://www.kubeflow.org/docs/components/pipelines/
- Nextflow Documentation: https://www.nextflow.io/docs/latest/index.html
- nf-core Documentation: https://nf-co.re/docs
- Snakemake Documentation: https://snakemake.readthedocs.io/en/stable/
- OpenWDL: https://openwdl.org/
- Slurm Documentation: https://slurm.schedmd.com/documentation.html
- Lmod Documentation: https://lmod.readthedocs.io/en/latest/
- MPI Forum Documentation: https://www.mpi-forum.org/docs/
- Dask Deployment: https://docs.dask.org/en/stable/deploying.html
- Ray Jobs: https://docs.ray.io/en/latest/cluster/running-applications/job-submission/index.html
- PyTorch Elastic Run: https://pytorch.org/docs/stable/elastic/run.html
- TensorFlow Distributed Training: https://www.tensorflow.org/guide/distributed_training
- OpenLineage Object Model: https://openlineage.io/docs/spec/object-model/
- W3C PROV Overview: https://www.w3.org/TR/prov-overview/
- OCI Image Specification: https://github.com/opencontainers/image-spec/blob/main/spec.md
- RO-Crate Specification: https://www.researchobject.org/ro-crate/1.1/
- Bioconda Documentation: https://bioconda.github.io/
- Citation File Format: https://citation-file-format.github.io/
- CycloneDX JSON Schema: https://cyclonedx.org/docs/1.6/json/
- Kubernetes Jobs: https://kubernetes.io/docs/concepts/workloads/controllers/job/
- DVC Experiment Management: https://dvc.org/doc/user-guide/experiment-management

## Batch 48 - AI governance, model risk, benchmark operations, eval harnesses, red-team review, and deployment approval workflows

Official sources used for AI risk management, generative-AI profiles, AI management systems, AI Act role/risk obligations, model-risk governance, LLM application security, adversarial ML knowledge bases, eval harnesses, benchmark reporting, model/dataset cards, fairness and robustness assessment, secure software practices, lineage, and experiment tracking.

- NIST AI Risk Management Framework: https://www.nist.gov/itl/ai-risk-management-framework
- NIST AI RMF Playbook: https://airc.nist.gov/AI_RMF_Knowledge_Base/Playbook
- NIST AI 600-1 Generative AI Profile: https://doi.org/10.6028/NIST.AI.600-1
- NIST Dioptra: https://pages.nist.gov/dioptra/
- ISO/IEC 42001 AI Management System: https://www.iso.org/standard/81230.html
- EU Artificial Intelligence Act: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689
- Federal Reserve SR 11-7 Model Risk Management: https://www.federalreserve.gov/supervisionreg/srletters/sr1107.htm
- OWASP Top 10 for LLM Applications: https://owasp.org/www-project-top-10-for-large-language-model-applications/
- MITRE ATLAS: https://atlas.mitre.org/
- OpenAI Evals: https://github.com/openai/evals
- Inspect AI: https://inspect.ai-safety-institute.org.uk/
- HELM: https://crfm.stanford.edu/helm/latest/
- MLCommons AILuminate: https://mlcommons.org/ailuminate/
- Hugging Face Model Cards: https://huggingface.co/docs/hub/model-cards
- Hugging Face Dataset Cards: https://huggingface.co/docs/hub/datasets-cards
- Fairlearn Assessment: https://fairlearn.org/main/user_guide/assessment/
- AI Fairness 360: https://aif360.readthedocs.io/en/stable/
- Adversarial Robustness Toolbox: https://adversarial-robustness-toolbox.readthedocs.io/en/latest/
- NIST Secure Software Development Framework: https://csrc.nist.gov/pubs/sp/800/218/final
- Hugging Face Evaluation Results Metadata: https://huggingface.co/docs/hub/model-cards#evaluation-results
- OpenLineage Object Model: https://openlineage.io/docs/spec/object-model/
- MLflow Tracking: https://mlflow.org/docs/latest/tracking.html

## Batch 49 - Privacy engineering, data protection, consent, identity, access governance, and records retention workflows

Official sources used for privacy frameworks, PII safeguards, GDPR/CCPA/HIPAA workflows, consent and GPC signals, digital identity, OAuth/OIDC/SAML/SCIM/WebAuthn, ABAC, zero trust, policy-as-code, audit accountability, NARA records schedules, legal holds, and OSCAL assessment evidence.

- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- NIST SP 800-53 Rev. 5: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
- NIST SP 800-63-4 Digital Identity Guidelines: https://pages.nist.gov/800-63-4/
- NIST SP 800-122 PII Confidentiality Guide: https://csrc.nist.gov/pubs/sp/800/122/final
- NIST SP 800-207 Zero Trust Architecture: https://csrc.nist.gov/pubs/sp/800/207/final
- NIST SP 800-162 Attribute Based Access Control: https://csrc.nist.gov/pubs/sp/800/162/final
- General Data Protection Regulation: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- California Privacy Protection Agency Regulations: https://cppa.ca.gov/regulations/
- HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- NARA Records Management: https://www.archives.gov/records-mgmt
- NARA General Records Schedules: https://www.archives.gov/records-mgmt/grs
- OAuth 2.0 Authorization Framework: https://www.rfc-editor.org/rfc/rfc6749
- OpenID Connect Core: https://openid.net/specs/openid-connect-core-1_0.html
- SCIM Protocol: https://www.rfc-editor.org/rfc/rfc7644
- SAML 2.0 Specifications: https://docs.oasis-open.org/security/saml/v2.0/
- Web Authentication Level 3: https://www.w3.org/TR/webauthn-3/
- Global Privacy Control: https://w3c.github.io/gpc/
- Kantara Consent Receipt Specification: https://kantarainitiative.org/download/7902/
- ISO/IEC 27701 Privacy Information Management: https://www.iso.org/standard/71670.html
- Open Policy Agent Policy Language: https://www.openpolicyagent.org/docs/latest/policy-language/
- OSCAL Assessment Results: https://pages.nist.gov/OSCAL/reference/latest/assessment-results/json-reference/

## Batch 50 - Security operations, vulnerability management, incident response, resilience, backup, and disaster recovery workflows

Official sources used for cybersecurity framework profiles, incident handling, patch management, resiliency, contingency planning, log management, forensic evidence, KEV/NVD/CVE/CVSS/EPSS vulnerability context, CSAF/VEX/OSV advisories, STIX/TAXII threat intelligence, ATT&CK mappings, Sigma/YARA detection content, OCSF normalization, ransomware readiness, backup tests, and disaster recovery workflows.

- NIST Cybersecurity Framework 2.0: https://www.nist.gov/cyberframework
- NIST SP 800-61 Rev. 2 Computer Security Incident Handling Guide: https://csrc.nist.gov/pubs/sp/800/61/r2/final
- NIST SP 800-40 Rev. 4 Enterprise Patch Management Planning: https://csrc.nist.gov/pubs/sp/800/40/r4/final
- NIST SP 800-184 Guide for Cybersecurity Event Recovery: https://csrc.nist.gov/pubs/sp/800/184/final
- NIST SP 800-34 Rev. 1 Contingency Planning Guide: https://csrc.nist.gov/pubs/sp/800/34/r1/final
- NIST SP 800-92 Computer Security Log Management: https://csrc.nist.gov/pubs/sp/800/92/final
- NIST SP 800-86 Forensic Techniques: https://csrc.nist.gov/pubs/sp/800/86/final
- NIST SP 800-53 Rev. 5: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
- CISA Known Exploited Vulnerabilities Catalog: https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- CISA Incident And Vulnerability Response Playbooks: https://www.cisa.gov/resources-tools/resources/federal-government-cybersecurity-incident-and-vulnerability-response-playbooks
- CISA Ransomware Guide: https://www.cisa.gov/stopransomware/ransomware-guide
- NVD Vulnerability APIs: https://nvd.nist.gov/developers/vulnerabilities
- CVE Record Format: https://www.cve.org/ResourcesSupport/AllResources/CVERecord
- CVSS v4.0 Specification: https://www.first.org/cvss/v4.0/specification-document
- Exploit Prediction Scoring System: https://www.first.org/epss/
- Common Security Advisory Framework 2.0: https://docs.oasis-open.org/csaf/csaf/v2.0/csaf-v2.0.html
- STIX 2.1: https://docs.oasis-open.org/cti/stix/v2.1/stix-v2.1.html
- TAXII 2.1: https://docs.oasis-open.org/cti/taxii/v2.1/taxii-v2.1.html
- MITRE ATT&CK: https://attack.mitre.org/
- Sigma Rule Specification: https://sigmahq.io/docs/basics/rules.html
- YARA Documentation: https://yara.readthedocs.io/en/stable/
- Open Cybersecurity Schema Framework: https://schema.ocsf.io/
- Open Source Vulnerability Schema: https://ossf.github.io/osv-schema/
- OpenVEX Specification: https://github.com/openvex/spec
- CycloneDX JSON Schema: https://cyclonedx.org/docs/1.6/json/

## Batch 51 - Secure SDLC, software supply chain, artifact signing, release engineering, dependency governance, and provenance workflows

Official sources used for secure software development, SLSA and in-toto provenance, Sigstore signing and transparency logs, SBOMs, OCI image digests, GitHub dependency and secret scanning, artifact attestations, dependency update automation, OpenSSF Scorecard and package analysis, OSV/OpenVEX/CSAF, secure-by-design guidance, OWASP SAMM/ASVS/Dependency-Track, npm provenance, and PyPI trusted publishing workflows.

- NIST Secure Software Development Framework: https://csrc.nist.gov/pubs/sp/800/218/final
- SLSA Specification: https://slsa.dev/spec/v1.0/
- SLSA Provenance: https://slsa.dev/spec/v1.0/provenance
- in-toto Attestation Framework: https://github.com/in-toto/attestation
- Sigstore Cosign Verification: https://docs.sigstore.dev/cosign/verifying/
- Sigstore Rekor: https://docs.sigstore.dev/logging/overview/
- Sigstore Fulcio: https://docs.sigstore.dev/certificate_authority/overview/
- SPDX Specification: https://spdx.github.io/spdx-spec/v2.3/
- CycloneDX JSON Schema: https://cyclonedx.org/docs/1.6/json/
- OCI Image Specification: https://github.com/opencontainers/image-spec/blob/main/spec.md
- GitHub Dependency Graph: https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/about-the-dependency-graph
- Dependabot Alerts: https://docs.github.com/en/code-security/dependabot/dependabot-alerts/about-dependabot-alerts
- GitHub Secret Scanning: https://docs.github.com/en/code-security/secret-scanning/about-secret-scanning
- GitHub Artifact Attestations: https://docs.github.com/en/actions/security-guides/using-artifact-attestations-to-establish-provenance-for-builds
- Renovate Documentation: https://docs.renovatebot.com/
- OpenSSF Scorecard: https://github.com/ossf/scorecard
- OpenSSF Package Analysis: https://github.com/ossf/package-analysis
- OSV-Scanner: https://google.github.io/osv-scanner/
- Open Source Vulnerability Schema: https://ossf.github.io/osv-schema/
- OpenVEX Specification: https://github.com/openvex/spec
- Common Security Advisory Framework 2.0: https://docs.oasis-open.org/csaf/csaf/v2.0/csaf-v2.0.html
- CISA Secure by Design: https://www.cisa.gov/securebydesign
- OWASP SAMM: https://owaspsamm.org/model/
- OWASP Application Security Verification Standard: https://owasp.org/www-project-application-security-verification-standard/
- OWASP Dependency-Track: https://docs.dependencytrack.org/
- npm Package Provenance: https://docs.npmjs.com/generating-provenance-statements
- PyPI Trusted Publishing: https://docs.pypi.org/trusted-publishers/

## Batch 52 - Observability, telemetry, SLOs, incident analytics, cost governance, and runtime optimization workflows

Official sources used for OpenTelemetry instrumentation, OTLP, semantic conventions, collector pipelines, W3C trace context, Prometheus/OpenMetrics queries and rules, OpenSLO objects, Loki/Pyroscope telemetry, CloudEvents, OpenCost, FinOps/FOCUS, Kubernetes requests/limits/HPA/VPA/quotas, KEDA scaling, post-incident learning, and lineage-aware incident analytics.

- OpenTelemetry Documentation: https://opentelemetry.io/docs/
- OpenTelemetry Protocol: https://opentelemetry.io/docs/specs/otlp/
- OpenTelemetry Semantic Conventions: https://opentelemetry.io/docs/specs/semconv/
- OpenTelemetry Collector Configuration: https://opentelemetry.io/docs/collector/configuration/
- W3C Trace Context: https://www.w3.org/TR/trace-context/
- Prometheus Alerting Rules: https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/
- Prometheus Recording Rules: https://prometheus.io/docs/prometheus/latest/configuration/recording_rules/
- Prometheus Querying Basics: https://prometheus.io/docs/prometheus/latest/querying/basics/
- OpenMetrics Specification: https://github.com/prometheus/OpenMetrics/blob/main/specification/OpenMetrics.md
- OpenSLO Specification: https://github.com/OpenSLO/OpenSLO
- Grafana Loki Documentation: https://grafana.com/docs/loki/latest/
- Grafana Pyroscope Documentation: https://grafana.com/docs/pyroscope/latest/
- CloudEvents Specification: https://github.com/cloudevents/spec
- OpenCost Documentation: https://opencost.io/docs/
- OpenCost Specification: https://opencost.io/docs/specification/
- FinOps Framework: https://www.finops.org/framework/
- FOCUS Specification: https://focus.finops.org/
- Kubernetes Resource Management: https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/
- Kubernetes Horizontal Pod Autoscaling: https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/
- Kubernetes Vertical Pod Autoscaler: https://github.com/kubernetes/autoscaler/tree/master/vertical-pod-autoscaler
- Kubernetes Resource Quotas: https://kubernetes.io/docs/concepts/policy/resource-quotas/
- KEDA ScaledObject: https://keda.sh/docs/2.16/concepts/scaling-deployments/
- KEDA ScaledJob: https://keda.sh/docs/2.16/concepts/scaling-jobs/
- NIST SP 800-61 Rev. 2 Computer Security Incident Handling Guide: https://csrc.nist.gov/pubs/sp/800/61/r2/final
- OpenLineage Object Model: https://openlineage.io/docs/spec/object-model/

## Batch 53 - Platform engineering, internal developer platforms, golden paths, service catalogs, scorecards, and developer experience workflows

Official sources used for platform engineering, platform maturity, Backstage catalog/templates/TechDocs/permissions/Kubernetes plugins, GitHub ownership/rulesets/environments, DORA delivery metrics, devcontainers, OpenAPI/AsyncAPI contracts, OpenSSF Scorecard, Kubernetes runtime signals, OpenTelemetry/OpenSLO, SLSA/SSDF, OpenCost, and FinOps workflows.

- CNCF Platforms White Paper: https://tag-app-delivery.cncf.io/whitepapers/platforms/
- CNCF Platform Engineering Maturity Model: https://tag-app-delivery.cncf.io/whitepapers/platform-eng-maturity-model/
- Backstage Software Catalog: https://backstage.io/docs/features/software-catalog/
- Backstage Catalog Descriptor Format: https://backstage.io/docs/features/software-catalog/descriptor-format/
- Backstage Well-known Annotations: https://backstage.io/docs/features/software-catalog/well-known-annotations/
- Backstage Software Templates: https://backstage.io/docs/features/software-templates/
- Backstage TechDocs: https://backstage.io/docs/features/techdocs/
- Backstage Permission Framework: https://backstage.io/docs/permissions/overview/
- Backstage Kubernetes Plugin: https://backstage.io/docs/features/kubernetes/
- GitHub CODEOWNERS: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
- GitHub Rulesets: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets
- GitHub Deployment Environments: https://docs.github.com/en/actions/deployment/targeting-different-environments/using-environments-for-deployment
- DORA Four Keys Project: https://github.com/dora-team/fourkeys
- Development Containers Specification: https://containers.dev/implementors/spec/
- OpenAPI Specification: https://spec.openapis.org/oas/latest.html
- AsyncAPI Specification: https://www.asyncapi.com/docs/reference/specification/latest
- OpenSSF Scorecard: https://github.com/ossf/scorecard
- Kubernetes Horizontal Pod Autoscaling: https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/
- Kubernetes Resource Management: https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/
- OpenTelemetry Documentation: https://opentelemetry.io/docs/
- OpenSLO Specification: https://github.com/OpenSLO/OpenSLO
- SLSA Specification: https://slsa.dev/spec/v1.0/
- NIST Secure Software Development Framework: https://csrc.nist.gov/pubs/sp/800/218/final
- NIST SP 800-61 Rev. 2 Computer Security Incident Handling Guide: https://csrc.nist.gov/pubs/sp/800/61/r2/final
- OpenCost Documentation: https://opencost.io/docs/
- FinOps Framework: https://www.finops.org/framework/

## Batch 54 - AI agent operations, tool governance, prompt lifecycle, autonomous workflow controls, and human approval workflows

Official sources used for MCP tools/resources/prompts/authorization/sampling/elicitation, Claude Code settings/hooks/subagents/skills/security, LangGraph human-in-loop/persistence/streaming, Temporal message passing and failure detection, OWASP LLM and agentic threats, NIST AI RMF and GenAI profile, Promptfoo evals/assertions/red-team workflows, and Langfuse prompt/tracing lifecycle workflows.

- Model Context Protocol Specification: https://modelcontextprotocol.io/specification/2025-06-18
- MCP Tools: https://modelcontextprotocol.io/specification/2025-06-18/server/tools
- MCP Authorization: https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization
- MCP Resources: https://modelcontextprotocol.io/specification/2025-06-18/server/resources
- MCP Prompts: https://modelcontextprotocol.io/specification/2025-06-18/server/prompts
- MCP Elicitation: https://modelcontextprotocol.io/specification/2025-06-18/client/elicitation
- MCP Sampling: https://modelcontextprotocol.io/specification/2025-06-18/client/sampling
- Claude Code Settings: https://docs.anthropic.com/en/docs/claude-code/settings
- Claude Code Hooks: https://docs.anthropic.com/en/docs/claude-code/hooks
- Claude Code Subagents: https://docs.anthropic.com/en/docs/claude-code/sub-agents
- Claude Code Skills: https://docs.anthropic.com/en/docs/claude-code/skills
- Claude Code Security: https://docs.anthropic.com/en/docs/claude-code/security
- LangGraph Human-in-the-loop: https://docs.langchain.com/oss/python/langgraph/human-in-the-loop
- LangGraph Persistence: https://docs.langchain.com/oss/python/langgraph/persistence
- LangGraph Streaming: https://docs.langchain.com/oss/python/langgraph/streaming
- Temporal Python Message Passing: https://docs.temporal.io/develop/python/message-passing
- Temporal Python Failure Detection: https://docs.temporal.io/develop/python/failure-detection
- OWASP Top 10 for LLM Applications: https://genai.owasp.org/llm-top-10/
- OWASP Agentic AI Threats and Mitigations: https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/
- NIST AI Risk Management Framework: https://www.nist.gov/itl/ai-risk-management-framework
- NIST AI RMF Generative AI Profile: https://www.nist.gov/itl/ai-risk-management-framework/ai-rmf-generative-ai-profile
- Promptfoo Documentation: https://www.promptfoo.dev/docs/intro/
- Promptfoo Assertions: https://www.promptfoo.dev/docs/configuration/expected-outputs/
- Promptfoo Red Team: https://www.promptfoo.dev/docs/red-team/
- Langfuse Prompt Management: https://langfuse.com/docs/prompt-management
- Langfuse Tracing: https://langfuse.com/docs/tracing

## Batch 55 - Workflow automation templates, integration platforms, no-code agent workflows, and business process automation workflows

Official sources used for n8n workflows/templates/credentials/executions/error handling/AI automation, Zapier Platform triggers/actions, Make scenarios/webhooks, Pipedream workflows/sources, Activepieces flows, Airtable automations, Power Automate cloud flows, GitHub Actions workflows/events, Slack workflows, Jira Automation, HubSpot workflows, Salesforce Flow Builder, Apps Script triggers, Workato recipes, and Camunda BPMN process modeling.

- n8n Workflows: https://docs.n8n.io/workflows/
- n8n Workflow Templates: https://docs.n8n.io/workflows/templates/
- n8n Credentials: https://docs.n8n.io/credentials/
- n8n Executions: https://docs.n8n.io/workflows/executions/
- n8n Error Handling: https://docs.n8n.io/flow-logic/error-handling/
- n8n Advanced AI: https://docs.n8n.io/advanced-ai/
- Zapier Platform Build: https://docs.zapier.com/platform/build
- Zapier Platform Triggers: https://docs.zapier.com/platform/build/triggers
- Zapier Platform Creates and Searches: https://docs.zapier.com/platform/build/creates
- Make Scenarios: https://www.make.com/en/help/scenarios/getting-started-with-scenarios
- Make Webhooks: https://www.make.com/en/help/tools/webhooks
- Pipedream Workflows: https://pipedream.com/docs/workflows/
- Pipedream Sources: https://pipedream.com/docs/sources/
- Activepieces Flows: https://www.activepieces.com/docs/building-flows/overview
- Airtable Automations Overview: https://support.airtable.com/docs/automations-overview
- Power Automate Cloud Flows: https://learn.microsoft.com/en-us/power-automate/get-started-logic-flow
- GitHub Actions Workflow Syntax: https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions
- GitHub Actions Events: https://docs.github.com/en/actions/writing-workflows/choosing-when-your-workflow-runs/events-that-trigger-workflows
- Slack Workflows: https://api.slack.com/automation/workflows
- Jira Automation: https://support.atlassian.com/cloud-automation/docs/what-is-automation/
- HubSpot Workflows: https://knowledge.hubspot.com/workflows/create-workflows
- Salesforce Flow Builder: https://help.salesforce.com/s/articleView?id=sf.flow_builder.htm&type=5
- Apps Script Triggers: https://developers.google.com/apps-script/guides/triggers
- Workato Recipes: https://docs.workato.com/recipes.html
- Camunda BPMN Primer: https://docs.camunda.io/docs/components/modeler/bpmn/bpmn-primer/

## Batch 56 - Data integration connectors, ETL and ELT pipelines, reverse ETL, CDC, sync reliability, and data quality workflows

Official sources used for Airbyte connectors and sync modes, dlt incremental loading and destinations, Meltano/Singer taps and targets, dbt sources/snapshots/tests, Dagster assets/partitions, Prefect flows, Airflow datasets, Debezium CDC, Kafka Connect, NiFi provenance, OpenLineage events, DataHub/OpenMetadata ingestion, Great Expectations and Soda quality checks, and Hightouch/Census reverse ETL syncs.

- Airbyte Connector Development: https://docs.airbyte.com/platform/connector-development/
- Airbyte Sync Modes: https://docs.airbyte.com/platform/operator-guides/connection-sync-modes
- Airbyte Refreshes and Clear: https://docs.airbyte.com/platform/operator-guides/clear
- dlt Incremental Loading: https://dlthub.com/docs/general-usage/incremental-loading
- dlt Destinations: https://dlthub.com/docs/dlt-ecosystem/destinations/
- Meltano EL: https://docs.meltano.com/concepts/el
- Singer Specification: https://hub.meltano.com/singer/spec
- n8n Error Handling: https://docs.n8n.io/flow-logic/error-handling/
- Zapier Platform Build: https://docs.zapier.com/platform/build
- dbt Sources: https://docs.getdbt.com/docs/build/sources
- dbt Snapshots: https://docs.getdbt.com/docs/build/snapshots
- dbt Data Tests: https://docs.getdbt.com/docs/build/data-tests
- Dagster Assets: https://docs.dagster.io/concepts/assets/software-defined-assets
- Dagster Partitions: https://docs.dagster.io/concepts/partitions-schedules-sensors/partitioning-assets
- Prefect Flows: https://docs.prefect.io/v3/concepts/flows
- Airflow Datasets: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/datasets.html
- Debezium Tutorial: https://debezium.io/documentation/reference/stable/tutorial.html
- Kafka Connect: https://kafka.apache.org/documentation/#connect
- Apache NiFi User Guide: https://nifi.apache.org/documentation/nifi-latest/html/user-guide.html
- OpenLineage Object Model: https://openlineage.io/docs/spec/object-model/
- DataHub Metadata Ingestion: https://docs.datahub.com/docs/metadata-ingestion/
- OpenMetadata Ingestion Framework: https://docs.open-metadata.org/latest/connectors/ingestion/workflows
- OpenMetadata Data Quality: https://docs.open-metadata.org/latest/how-to-guides/data-quality-observability/quality
- Great Expectations Core: https://docs.greatexpectations.io/docs/core/introduction/try_gx/
- Hightouch Syncs: https://hightouch.com/docs/syncs/overview
- Census Syncs: https://docs.getcensus.com/basics/core-concepts/syncs
- Soda Checks: https://docs.soda.io/soda-cl/overview.html

## Batch 57 - Knowledge management, document repositories, enterprise search, RAG operations, semantic indexing, and retrieval quality workflows

Official sources used for Microsoft Graph Drive delta/permissions/search, Google Drive files/changes, Confluence and Notion content APIs, Unstructured partitioning, LlamaIndex ingestion/documents/nodes, LangChain text splitters, Haystack retrievers, OpenAI embeddings, Elasticsearch/OpenSearch/Weaviate/Qdrant/Milvus/Pinecone/Chroma search behavior, and Ragas retrieval/grounding metrics.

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

## Batch 58 - Customer support knowledge bases, help centers, ticket deflection, support QA, escalation, and customer-success workflows

Official sources used for Zendesk Guide/tickets/triggers/automations/SLA/macros/CSAT, Intercom articles/conversations/tickets/AI content, Freshdesk tickets/solutions/SLA, Help Scout conversations/docs/saved replies/reports, Jira Service Management SLAs, Salesforce Case/Knowledge, HubSpot tickets/knowledge base, and Gainsight scorecards.

- Zendesk Help Center Articles API: https://developer.zendesk.com/api-reference/help_center/help-center-api/articles/
- Zendesk Help Center Search API: https://developer.zendesk.com/api-reference/help_center/help-center-api/search/
- Zendesk Tickets API: https://developer.zendesk.com/api-reference/ticketing/tickets/tickets/
- Zendesk Triggers API: https://developer.zendesk.com/api-reference/ticketing/business-rules/triggers/
- Zendesk Automations API: https://developer.zendesk.com/api-reference/ticketing/business-rules/automations/
- Zendesk SLA Policies API: https://developer.zendesk.com/api-reference/ticketing/business-rules/sla_policies/
- Zendesk Macros API: https://developer.zendesk.com/api-reference/ticketing/business-rules/macros/
- Zendesk Satisfaction Ratings API: https://developer.zendesk.com/api-reference/ticketing/ticket-management/satisfaction_ratings/
- Intercom Articles API: https://developers.intercom.com/docs/references/rest-api/api.intercom.io/Articles/listarticles
- Intercom Conversations API: https://developers.intercom.com/docs/references/rest-api/api.intercom.io/conversations/listconversations/
- Intercom Tickets API: https://developers.intercom.com/docs/references/rest-api/api.intercom.io/tickets/listtickets
- Intercom AI Content: https://developers.intercom.com/docs/references/rest-api/api.intercom.io/AI-Content/listcontentimports
- Freshdesk Tickets API: https://developers.freshdesk.com/api/#tickets
- Freshdesk Solutions API: https://developers.freshdesk.com/api/#solutions
- Freshdesk SLA Policies: https://support.freshdesk.com/support/solutions/articles/50000003223-setting-up-sla-policies
- Help Scout Conversations API: https://developer.helpscout.com/mailbox-api/endpoints/conversations/list/
- Help Scout Docs API: https://developer.helpscout.com/docs-api/
- Help Scout Saved Replies API: https://developer.helpscout.com/mailbox-api/endpoints/saved-replies/list/
- Help Scout Reports API: https://developer.helpscout.com/mailbox-api/endpoints/reports/
- Jira Service Management SLAs: https://support.atlassian.com/jira-service-management-cloud/docs/set-up-sla-goals/
- Salesforce Case Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_case.htm
- Salesforce Knowledge Article Version: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_knowledgearticleversion.htm
- HubSpot Tickets API: https://developers.hubspot.com/docs/api-reference/crm-tickets-v3/guide
- HubSpot Knowledge Base Articles: https://knowledge.hubspot.com/knowledge-base/create-and-customize-knowledge-base-articles
- Gainsight Scorecards: https://support.gainsight.com/gainsight_nxt/Scorecards
- Ragas Metrics: https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/

## Batch 59 - Sales operations, revenue operations, account research, prospecting, enrichment, CRM hygiene, and pipeline workflows

Official sources used for Salesforce lead/contact/account/opportunity/campaign/task objects, HubSpot contacts/companies/deals/associations/owners/pipelines, Pipedrive leads/deals/persons/organizations/stages/activities, People Data Labs and ZoomInfo enrichment, Apollo account/person search, Outreach prospects, and Salesloft people workflows.

- Salesforce Lead Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_lead.htm
- Salesforce Contact Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_contact.htm
- Salesforce Account Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_account.htm
- Salesforce Opportunity Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_opportunity.htm
- Salesforce CampaignMember Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_campaignmember.htm
- Salesforce Task Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_task.htm
- HubSpot Contacts API Guide: https://developers.hubspot.com/docs/api-reference/crm-contacts-v3/guide
- HubSpot Companies API Guide: https://developers.hubspot.com/docs/api-reference/crm-companies-v3/guide
- HubSpot Deals API Guide: https://developers.hubspot.com/docs/api-reference/crm-deals-v3/guide
- HubSpot Associations API Guide: https://developers.hubspot.com/docs/api-reference/crm-associations-v4/guide
- HubSpot Owners API Guide: https://developers.hubspot.com/docs/api-reference/crm-crm-owners-v3/guide
- HubSpot Pipelines API Guide: https://developers.hubspot.com/docs/api-reference/crm-pipelines-v3/guide
- Pipedrive Leads API: https://developers.pipedrive.com/docs/api/v1/Leads
- Pipedrive Deals API: https://developers.pipedrive.com/docs/api/v1/Deals
- Pipedrive Persons API: https://developers.pipedrive.com/docs/api/v1/Persons
- Pipedrive Organizations API: https://developers.pipedrive.com/docs/api/v1/Organizations
- Pipedrive Stages API: https://developers.pipedrive.com/docs/api/v1/Stages
- Pipedrive Activities API: https://developers.pipedrive.com/docs/api/v1/Activities
- People Data Labs Person Enrichment API: https://docs.peopledatalabs.com/docs/person-enrichment-api
- People Data Labs Company Enrichment API: https://docs.peopledatalabs.com/docs/company-enrichment-api
- Apollo People Search API: https://docs.apollo.io/reference/people-search
- Apollo Organization Search API: https://docs.apollo.io/reference/organization-search
- Outreach Prospects API: https://api.outreach.io/api/v2/docs#prospect
- Salesloft People API: https://developers.salesloft.com/api.html#!/People
- ZoomInfo Enrich API: https://api-docs.zoominfo.com/#tag/Enrich

## Batch 60 - Marketing operations, campaigns, attribution, lifecycle messaging, consent, analytics, and growth experimentation workflows

Official sources used for HubSpot marketing email/forms/lists/events, Mailchimp campaigns/lists/reports, Klaviyo campaigns/flows/profiles/events, Braze campaigns/Canvas/user tracking, Customer.io tracking/campaigns, Segment tracking/protocols, GA4 Measurement Protocol/Data API, Google Ads/Meta/LinkedIn conversion APIs, and Amplitude/Optimizely/LaunchDarkly experimentation workflows.

- HubSpot Marketing Email API Guide: https://developers.hubspot.com/docs/api-reference/marketing-emails-v3/guide
- HubSpot Marketing Forms API Guide: https://developers.hubspot.com/docs/api-reference/marketing-forms-v3/guide
- HubSpot Lists API Guide: https://developers.hubspot.com/docs/api-reference/crm-lists-v3/guide
- HubSpot Marketing Events API Guide: https://developers.hubspot.com/docs/api-reference/events-marketing-events-v3/guide
- Mailchimp Marketing API Campaigns: https://mailchimp.com/developer/marketing/api/campaigns/
- Mailchimp Marketing API Lists: https://mailchimp.com/developer/marketing/api/lists/
- Mailchimp Marketing API Reports: https://mailchimp.com/developer/marketing/api/reports/
- Klaviyo Campaigns API Overview: https://developers.klaviyo.com/en/reference/campaigns_api_overview
- Klaviyo Flows API Overview: https://developers.klaviyo.com/en/reference/flows_api_overview
- Klaviyo Profiles API Overview: https://developers.klaviyo.com/en/reference/profiles_api_overview
- Klaviyo Events API Overview: https://developers.klaviyo.com/en/reference/events_api_overview
- Braze Export Campaign Details Endpoint: https://www.braze.com/docs/api/endpoints/export/campaigns/get_campaign_details
- Braze Export Canvas Details Endpoint: https://www.braze.com/docs/api/endpoints/export/canvas/get_canvas_details
- Braze User Track Endpoint: https://www.braze.com/docs/api/endpoints/user_data/post_user_track
- Customer.io Track API: https://docs.customer.io/integrations/api/track/
- Customer.io App API Campaigns: https://docs.customer.io/api/app/#operation/listCampaigns
- Segment Track Spec: https://segment.com/docs/connections/spec/track/
- Segment Protocols Overview: https://segment.com/docs/protocols/
- Google Analytics 4 Measurement Protocol: https://developers.google.com/analytics/devguides/collection/protocol/ga4
- Google Analytics Data API: https://developers.google.com/analytics/devguides/reporting/data/v1
- Google Ads API Conversions Overview: https://developers.google.com/google-ads/api/docs/conversions/overview
- Meta Marketing API Conversions API: https://developers.facebook.com/docs/marketing-api/conversions-api/
- LinkedIn Marketing Conversions API: https://learn.microsoft.com/en-us/linkedin/marketing/integrations/ads-reporting/conversions-api?view=li-lms-2025-05
- Amplitude Experiment API: https://amplitude.com/docs/apis/experiment
- Optimizely Full Stack Experimentation Create Experiment: https://docs.developers.optimizely.com/full-stack-experimentation/docs/create-an-experiment
- LaunchDarkly Experimentation Documentation: https://launchdarkly.com/docs/home/releases/experiments

## Batch 61 - Product analytics, onboarding, activation funnels, feature adoption, in-app messaging, retention, and product-led growth workflows

Official sources used for PostHog product analytics/funnels/retention/feature flags/surveys/session replay, Mixpanel tracking/funnels/retention/cohorts/identity, Statsig funnels/retention/feature flags/experiments/segments, Firebase Analytics/In-App Messaging/A/B Testing/Remote Config, Segment tracking/protocols, GA4 Data API, LaunchDarkly flags/experiments, and Optimizely experimentation workflows.

- PostHog Product Analytics: https://posthog.com/docs/product-analytics
- PostHog Funnels: https://posthog.com/docs/product-analytics/funnels
- PostHog Retention: https://posthog.com/docs/product-analytics/retention
- PostHog Feature Flags: https://posthog.com/docs/feature-flags
- PostHog Surveys: https://posthog.com/docs/surveys
- PostHog Session Replay: https://posthog.com/docs/session-replay
- Mixpanel JavaScript SDK: https://docs.mixpanel.com/docs/tracking-methods/sdks/javascript
- Mixpanel Funnels: https://docs.mixpanel.com/docs/reports/funnels
- Mixpanel Retention: https://docs.mixpanel.com/docs/reports/retention
- Mixpanel Cohorts: https://docs.mixpanel.com/docs/users/cohorts
- Mixpanel Identity Management: https://docs.mixpanel.com/docs/tracking-methods/id-management
- Statsig Funnel Analysis: https://docs.statsig.com/product-analytics/funnels
- Statsig Retention Analysis: https://docs.statsig.com/product-analytics/retention
- Statsig Feature Gates: https://docs.statsig.com/feature-flags/overview
- Statsig Experiments: https://docs.statsig.com/experiments/overview
- Statsig Segments: https://docs.statsig.com/segments/overview
- Firebase Analytics Events: https://firebase.google.com/docs/analytics/events
- Firebase Analytics User Properties: https://firebase.google.com/docs/analytics/user-properties
- Firebase In-App Messaging: https://firebase.google.com/docs/in-app-messaging/get-started
- Firebase A/B Testing: https://firebase.google.com/docs/ab-testing
- Firebase Remote Config: https://firebase.google.com/docs/remote-config
- Segment Track Spec: https://segment.com/docs/connections/spec/track/
- Segment Protocols Overview: https://segment.com/docs/protocols/
- Google Analytics Data API: https://developers.google.com/analytics/devguides/reporting/data/v1
- LaunchDarkly Feature Flags: https://launchdarkly.com/docs/home/flags
- LaunchDarkly Experimentation Documentation: https://launchdarkly.com/docs/home/releases/experiments
- Optimizely Full Stack Experimentation Create Experiment: https://docs.developers.optimizely.com/full-stack-experimentation/docs/create-an-experiment

## Batch 62 - Billing, subscription, entitlement, usage metering, pricing, invoicing, and revenue retention workflows

Official sources used for Stripe subscriptions/products/prices/entitlements/usage-based billing/invoicing/revenue recovery/webhooks/trials/customer portal, Chargebee subscriptions/invoices/usages/events/credit notes/item prices, Paddle products/prices/subscriptions/transactions/webhooks/customer portal, RevenueCat entitlements/webhooks, and Metronome product access/usage events/invoices.

- Stripe Subscriptions Overview: https://docs.stripe.com/billing/subscriptions/overview
- Stripe Products and Prices Overview: https://docs.stripe.com/products-prices/overview
- Stripe Entitlements: https://docs.stripe.com/billing/entitlements
- Stripe Usage-Based Billing: https://docs.stripe.com/billing/subscriptions/usage-based
- Stripe Invoicing Overview: https://docs.stripe.com/invoicing/overview
- Stripe Revenue Recovery: https://docs.stripe.com/billing/revenue-recovery
- Stripe Webhooks: https://docs.stripe.com/webhooks
- Stripe Subscription Trials: https://docs.stripe.com/billing/subscriptions/trials
- Stripe Change Subscriptions: https://docs.stripe.com/billing/subscriptions/change
- Stripe Customer Portal: https://docs.stripe.com/customer-management
- Chargebee Subscriptions API: https://apidocs.chargebee.com/docs/api/subscriptions
- Chargebee Invoices API: https://apidocs.chargebee.com/docs/api/invoices
- Chargebee Usages API: https://apidocs.chargebee.com/docs/api/usages
- Chargebee Events API: https://apidocs.chargebee.com/docs/api/events
- Chargebee Credit Notes API: https://apidocs.chargebee.com/docs/api/credit_notes
- Chargebee Item Prices API: https://apidocs.chargebee.com/docs/api/item_prices
- Paddle Products and Prices: https://developer.paddle.com/build/products/create-products-prices
- Paddle Subscriptions: https://developer.paddle.com/build/subscriptions/overview
- Paddle Transactions: https://developer.paddle.com/build/transactions/overview
- Paddle Webhooks: https://developer.paddle.com/webhooks/overview
- Paddle Customer Portal: https://developer.paddle.com/build/customer-portal
- RevenueCat Entitlements: https://www.revenuecat.com/docs/getting-started/entitlements
- RevenueCat Webhooks: https://www.revenuecat.com/docs/integrations/webhooks
- Metronome Product Access: https://docs.metronome.com/guides/customers-billing/manage-customers/manage-product-access
- Metronome Usage Events: https://docs.metronome.com/guides/events/send-usage-events
- Metronome Invoices: https://docs.metronome.com/guides/invoices

## Batch 63 - Procurement, vendor management, spend approvals, purchase orders, contracts, and accounts payable workflows

Official sources used for QuickBooks purchase orders/bills/vendors/purchases/accounts, Xero purchase orders/invoices/contacts/payments/tracking categories, Ramp API index, Coupa suppliers/purchase orders/invoices/core API, SAP Ariba APIs, Oracle NetSuite REST and record browser pages, Bill.com developer docs, DocuSign envelopes/connect, and AWS Textract invoice extraction concepts.

- QuickBooks Online PurchaseOrder API: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/purchaseorder
- QuickBooks Online Bill API: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/bill
- QuickBooks Online Vendor API: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/vendor
- QuickBooks Online Purchase API: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/purchase
- QuickBooks Online Account API: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/account
- Xero Purchase Orders API: https://developer.xero.com/documentation/api/accounting/purchaseorders
- Xero Invoices API: https://developer.xero.com/documentation/api/accounting/invoices
- Xero Contacts API: https://developer.xero.com/documentation/api/accounting/contacts
- Xero Payments API: https://developer.xero.com/documentation/api/accounting/payments
- Xero Tracking Categories API: https://developer.xero.com/documentation/api/accounting/trackingcategories
- Ramp Developer API Index: https://docs.ramp.com/llms-api.txt
- Ramp Expense APIs: https://docs.ramp.com/llms-api.txt
- Ramp Bill Pay APIs: https://docs.ramp.com/llms-api.txt
- Ramp Vendor APIs: https://docs.ramp.com/llms-api.txt
- Coupa Core API: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api
- Coupa Suppliers API: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/resources/suppliers-api
- Coupa Purchase Orders API: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/resources/purchase-orders-api
- Coupa Invoices API: https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/resources/invoices-api
- SAP Ariba APIs: https://api.sap.com/package/SAPAribaAPIs/overview
- Oracle NetSuite SuiteTalk REST Web Services: https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_1540391670.html
- NetSuite Purchase Order Record: https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/purchaseorder.html
- NetSuite Vendor Bill Record: https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/vendorbill.html
- Bill.com Developer Documentation: https://developer.bill.com/
- DocuSign eSignature Envelopes: https://developers.docusign.com/docs/esign-rest-api/esign101/concepts/envelopes/
- DocuSign Connect Webhooks: https://developers.docusign.com/platform/webhooks/connect/
- AWS Textract Analyze Expense: https://docs.aws.amazon.com/textract/latest/dg/invoices-receipts.html

## Batch 64 - Inventory, warehouse operations, order fulfillment, returns, logistics, and supply-chain exception workflows

Official sources used for Shopify inventory/order/fulfillment/returns/refunds, Square inventory/catalog/orders/refunds, BigCommerce orders/catalog, EasyPost shipments/trackers/pickups/carriers, Shippo shipments/tracking/returns, AfterShip tracking/returns, NetSuite inventory adjustment/item fulfillment/transfer order, and Odoo inventory operations.

- Shopify InventoryLevel Object: https://shopify.dev/docs/api/admin-graphql/latest/objects/InventoryLevel
- Shopify InventoryItem Object: https://shopify.dev/docs/api/admin-graphql/latest/objects/InventoryItem
- Shopify Location Object: https://shopify.dev/docs/api/admin-graphql/latest/objects/Location
- Shopify FulfillmentOrder Object: https://shopify.dev/docs/api/admin-graphql/latest/objects/FulfillmentOrder
- Shopify Order Object: https://shopify.dev/docs/api/admin-graphql/latest/objects/Order
- Shopify Return Object: https://shopify.dev/docs/api/admin-graphql/latest/objects/Return
- Shopify Refund Object: https://shopify.dev/docs/api/admin-graphql/latest/objects/Refund
- Shopify ProductVariant Object: https://shopify.dev/docs/api/admin-graphql/latest/objects/ProductVariant
- Square Inventory API: https://developer.squareup.com/docs/inventory-api/what-it-does
- Square Catalog API: https://developer.squareup.com/reference/square/catalog-api
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Refunds API: https://developer.squareup.com/reference/square/refunds-api
- BigCommerce Orders API: https://developer.bigcommerce.com/docs/rest-management/orders
- BigCommerce Catalog Products API: https://developer.bigcommerce.com/docs/rest-catalog/products
- EasyPost Shipments API: https://docs.easypost.com/docs/shipments
- EasyPost Trackers API: https://docs.easypost.com/docs/trackers
- EasyPost Pickups API: https://docs.easypost.com/docs/pickups
- EasyPost Carriers: https://docs.easypost.com/docs/carriers
- Shippo Shipments: https://docs.goshippo.com/docs/shipments/
- Shippo Tracking: https://docs.goshippo.com/docs/tracking/
- Shippo Returns: https://docs.goshippo.com/docs/returns/
- AfterShip Tracking API Quick Start: https://www.aftership.com/docs/tracking/quickstart/api-quick-start
- AfterShip Returns API Quick Start: https://www.aftership.com/docs/returns/quickstart/api-quick-start
- NetSuite Inventory Adjustment Record: https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/inventoryadjustment.html
- NetSuite Item Fulfillment Record: https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/itemfulfillment.html
- NetSuite Transfer Order Record: https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/transferorder.html
- Odoo Inventory Documentation: https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/inventory.html

## Batch 65 - Manufacturing, work orders, maintenance, quality control, field service, and asset operations workflows

Official sources used for Odoo manufacturing/quality/maintenance, NetSuite work order/completion/assembly/routing records, Salesforce Field Service objects, Microsoft Dynamics Asset Management/Quality/Field Service, ServiceNow Field Service, IBM Maximo work orders/inspections/assets, Fiix, MaintainX, UpKeep, and ISO 9001 quality-management context.

- Odoo Manufacturing Documentation: https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/manufacturing.html
- Odoo Quality Documentation: https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/quality.html
- Odoo Maintenance Documentation: https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/maintenance.html
- NetSuite Work Order Record: https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/workorder.html
- NetSuite Work Order Completion Record: https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/workordercompletion.html
- NetSuite Assembly Build Record: https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/assemblybuild.html
- NetSuite Manufacturing Routing Record: https://www.netsuite.com/help/helpcenter/en_US/srbrowser/Browser2024_2/script/record/manufacturingrouting.html
- Salesforce WorkOrder Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_workorder.htm
- Salesforce ServiceAppointment Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_serviceappointment.htm
- Salesforce Asset Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_asset.htm
- Salesforce Field Service Developer Guide Object Model: https://developer.salesforce.com/docs/atlas.en-us.field_service_dev.meta/field_service_dev/fsl_dev_object_model.htm
- Dynamics 365 Asset Management Work Orders: https://learn.microsoft.com/en-us/dynamics365/supply-chain/asset-management/work-orders/work-orders
- Dynamics 365 Asset Management Maintenance Requests: https://learn.microsoft.com/en-us/dynamics365/supply-chain/asset-management/manage-maintenance-requests/maintenance-request-overview
- Dynamics 365 Asset Management Preventive Maintenance: https://learn.microsoft.com/en-us/dynamics365/supply-chain/asset-management/preventive-and-reactive-maintenance/preventive-maintenance-overview
- Dynamics 365 Quality Management Overview: https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/quality-management-processes
- Dynamics 365 Field Service Work Orders: https://learn.microsoft.com/en-us/dynamics365/field-service/work-order-architecture
- Dynamics 365 Field Service Schedule Board: https://learn.microsoft.com/en-us/dynamics365/field-service/schedule-board
- ServiceNow Field Service Management: https://www.servicenow.com/docs/bundle/yokohama-field-service-management/page/product/field-service-management/concept/c_FieldServiceManagement.html
- IBM Maximo Work Order Tracking: https://www.ibm.com/docs/en/maximo-manage/continuous-delivery?topic=applications-work-order-tracking
- IBM Maximo Inspections: https://www.ibm.com/docs/en/maximo-manage/continuous-delivery?topic=inspections-overview
- IBM Maximo Assets Overview: https://www.ibm.com/docs/en/maximo-manage/continuous-delivery?topic=records-assets-overview
- Fiix API Overview: https://helpdesk.fiixsoftware.com/hc/en-us/articles/211914026-API-Overview
- MaintainX API Documentation: https://api.getmaintainx.com/v1/docs
- UpKeep Developer Documentation: https://developers.onupkeep.com/
- ISO 9001 Quality Management: https://www.iso.org/iso-9001-quality-management.html

## Batch 66 - Facilities, workplace operations, physical security, visitor management, access control, and environmental health and safety workflows

Official sources used for Microsoft Graph Places/Rooms, Google Admin resources, Envoy, Kisi, Brivo, Openpath, Verkada, Meraki sensors/cameras, SafetyCulture inspections/actions, OSHA recordkeeping/reporting, ISO 45001, ServiceNow Workplace/EHS/Security Incident, and NIST physical access and physical/environmental protection controls.

- Microsoft Graph Place Resource: https://learn.microsoft.com/en-us/graph/api/resources/place?view=graph-rest-1.0
- Microsoft Graph Room Resource: https://learn.microsoft.com/en-us/graph/api/resources/room?view=graph-rest-1.0
- Microsoft Graph Place Check-In: https://learn.microsoft.com/en-us/graph/api/place-post-checkins?view=graph-rest-1.0
- Google Admin SDK Buildings Resource: https://developers.google.com/admin-sdk/directory/reference/rest/v1/resources.buildings
- Google Admin SDK Calendar Resources: https://developers.google.com/admin-sdk/directory/reference/rest/v1/resources.calendars
- Envoy Developer Documentation: https://developers.envoy.com/
- Envoy API Reference: https://developers.envoy.com/reference
- Kisi API Documentation: https://api.kisi.io/docs
- Brivo API Documentation: https://apidocs.brivo.com/
- Openpath API Reference: https://openpath.readme.io/reference
- Verkada API Documentation: https://apidocs.verkada.com/
- Cisco Meraki API Overview: https://developer.cisco.com/meraki/api-v1/
- Cisco Meraki Sensor Readings Latest: https://developer.cisco.com/meraki/api-v1/get-device-sensor-readings-latest/
- Cisco Meraki Camera Analytics Overview: https://developer.cisco.com/meraki/api-v1/get-device-camera-analytics-overview/
- SafetyCulture API Introduction: https://developer.safetyculture.com/reference/the-safetyculture-api
- SafetyCulture Inspections API: https://developer.safetyculture.com/reference/getinspections
- SafetyCulture Actions API: https://developer.safetyculture.com/reference/getactions
- OSHA Injury and Illness Recordkeeping: https://www.osha.gov/recordkeeping
- OSHA Report a Fatality or Severe Injury: https://www.osha.gov/report
- ISO 45001 Occupational Health and Safety: https://www.iso.org/iso-45001-occupational-health-and-safety.html
- ServiceNow Workplace Service Delivery: https://www.servicenow.com/docs/bundle/yokohama-workplace-service-delivery/page/product/workplace-service-delivery/concept/workplace-service-delivery.html
- ServiceNow Environmental Health and Safety: https://www.servicenow.com/docs/bundle/yokohama-environmental-health-safety/page/product/ehs/concept/environmental-health-and-safety.html
- ServiceNow Security Incident Response: https://www.servicenow.com/docs/bundle/yokohama-security-management/page/product/secops-integration-sir/concept/security-incident-response.html
- NIST SP 800-116 PIV Card Use: https://csrc.nist.gov/publications/detail/sp/800-116/rev-1/final
- NIST SP 800-53 Physical and Environmental Protection: https://csrc.nist.gov/publications/detail/sp/800-53/rev-5/final

## Batch 67 - Education, learning operations, admissions, student support, credentialing, and academic administration workflows

Official sources used for Canvas, Moodle, Google Classroom, Microsoft Graph Education, 1EdTech OneRoster/LTI/Caliper/Open Badges, W3C Verifiable Credentials, Ed-Fi, Clever, FERPA, and ServiceNow Student Experience workflows.

- Canvas LMS Courses API: https://canvas.instructure.com/doc/api/courses.html
- Canvas LMS Assignments API: https://canvas.instructure.com/doc/api/assignments.html
- Canvas LMS Enrollments API: https://canvas.instructure.com/doc/api/enrollments.html
- Canvas LMS Submissions API: https://canvas.instructure.com/doc/api/submissions.html
- Canvas LMS Outcomes API: https://canvas.instructure.com/doc/api/outcomes.html
- Canvas LMS SIS Imports API: https://canvas.instructure.com/doc/api/sis_imports.html
- Moodle External API: https://moodledev.io/docs/apis/subsystems/external
- Moodle Enrolment API: https://moodledev.io/docs/apis/subsystems/enrol
- Moodle Gradebook API: https://moodledev.io/docs/apis/subsystems/grade
- Google Classroom Courses API: https://developers.google.com/classroom/reference/rest/v1/courses
- Google Classroom CourseWork API: https://developers.google.com/classroom/reference/rest/v1/courses.courseWork
- Google Classroom StudentSubmissions API: https://developers.google.com/classroom/reference/rest/v1/courses.courseWork.studentSubmissions
- Google Classroom Guardians API: https://developers.google.com/classroom/reference/rest/v1/userProfiles.guardians
- Microsoft Graph educationClass Resource: https://learn.microsoft.com/en-us/graph/api/resources/educationclass?view=graph-rest-1.0
- Microsoft Graph educationAssignment Resource: https://learn.microsoft.com/en-us/graph/api/resources/educationassignment?view=graph-rest-1.0
- Microsoft Graph educationSubmission Resource: https://learn.microsoft.com/en-us/graph/api/resources/educationsubmission?view=graph-rest-1.0
- Microsoft Graph educationUser Resource: https://learn.microsoft.com/en-us/graph/api/resources/educationuser?view=graph-rest-1.0
- 1EdTech OneRoster: https://www.imsglobal.org/activity/onerosterlis
- 1EdTech Learning Tools Interoperability: https://www.imsglobal.org/activity/learning-tools-interoperability
- 1EdTech Caliper Analytics: https://www.imsglobal.org/activity/caliper
- 1EdTech Open Badges 3.0: https://www.imsglobal.org/spec/ob/v3p0/
- W3C Verifiable Credentials Data Model 2.0: https://www.w3.org/TR/vc-data-model-2.0/
- Ed-Fi API Guidelines: https://docs.ed-fi.org/reference/data-exchange/api-guidelines/
- Clever API Reference: https://dev.clever.com/reference/
- FERPA Student Privacy: https://studentprivacy.ed.gov/ferpa
- ServiceNow Student Experience: https://www.servicenow.com/docs/bundle/yokohama-student-experience/page/product/student-experience/concept/student-experience.html

## Batch 68 - Public sector, benefits administration, permitting, grants, inspections, civic services, and government casework workflows

Official sources used for government identity, benefits, grants, procurement, permitting, inspections, civic services, public comments, FOIA, casework, and open-data workflows.

- Grants.gov Applicant System-to-System: https://www.grants.gov/system-to-system/applicant-system-to-system
- Grants.gov Grantor System-to-System: https://www.grants.gov/system-to-system/grantor-system-to-system
- SAM.gov Entity Management API: https://open.gsa.gov/api/entity-api/
- SAM.gov Opportunities API: https://open.gsa.gov/api/get-opportunities-public-api/
- USAspending API: https://api.usaspending.gov/docs/
- Federal Register API: https://www.federalregister.gov/developers/documentation/api/v1
- FOIA.gov API Developer Resources: https://www.foia.gov/developer/
- Login.gov Developer Guide: https://developers.login.gov/
- NIST SP 800-63A Identity Proofing: https://pages.nist.gov/800-63-4/sp800-63a.html
- U.S. Web Design System Form Component: https://designsystem.digital.gov/components/form/
- Revised 508 Standards: https://www.access-board.gov/ict/
- Open311 GeoReport v2: https://wiki.open311.org/GeoReport_v2/
- Census Data API User Guide: https://www.census.gov/data/developers/guidance/api-user-guide.html
- CKAN API Guide: https://docs.ckan.org/en/latest/api/
- ArcGIS REST API Feature Layer Query: https://developers.arcgis.com/rest/services-reference/enterprise/query-feature-service-layer-.htm
- CMS Blue Button API Developer Documentation: https://bluebutton.cms.gov/developers/
- HL7 FHIR Claim Resource: https://www.hl7.org/fhir/claim.html
- HL7 FHIR CoverageEligibilityRequest Resource: https://www.hl7.org/fhir/coverageeligibilityrequest.html
- HL7 FHIR ServiceRequest Resource: https://www.hl7.org/fhir/servicerequest.html
- Data.gov CKAN API: https://catalog.data.gov/api/3
- Regulations.gov API Documentation: https://open.gsa.gov/api/regulationsgov/
- FedRAMP Marketplace: https://marketplace.fedramp.gov/
- Section 508 Trusted Tester: https://www.section508.gov/test/trusted-tester/
- Plain Language Checklist: https://www.plainlanguage.gov/guidelines/checklist/
- Performance.gov Customer Experience: https://www.performance.gov/cx/

## Batch 69 - Nonprofit, philanthropy, fundraising, donor operations, program delivery, impact reporting, and volunteer coordination workflows

Official sources used for nonprofit status, donor CRM, gifts, payments, fundraising campaigns, service delivery, impact reporting, and volunteer workflows.

- IRS Tax Exempt Organization Search: https://www.irs.gov/charities-non-profits/tax-exempt-organization-search
- IRS Exempt Organizations Business Master File Extract: https://www.irs.gov/charities-non-profits/exempt-organizations-business-master-file-extract-eo-bmf
- IRS Form 990 Series Downloads: https://www.irs.gov/charities-non-profits/form-990-series-downloads
- Candid Premier API: https://developer.candid.org/docs/premier-api
- Blackbaud SKY API Constituent: https://developer.blackbaud.com/skyapi/apis/constituent
- Blackbaud SKY API Gift: https://developer.blackbaud.com/skyapi/apis/gift
- Blackbaud SKY API Event: https://developer.blackbaud.com/skyapi/apis/event
- Salesforce Nonprofit Cloud Documentation: https://help.salesforce.com/s/articleView?id=ind.nonprofit_cloud.htm&type=5
- Salesforce Nonprofit Success Pack Documentation: https://developer.salesforce.org/docs/atlas.en-us.npsp.meta/npsp/
- Stripe API Documentation: https://docs.stripe.com/api
- PayPal REST API Documentation: https://developer.paypal.com/api/rest/
- Classy API Documentation: https://developers.classy.org/
- Givebutter API Documentation: https://docs.givebutter.com/
- GlobalGiving API: https://www.globalgiving.org/api/
- Open Referral Human Services Data Specification: https://docs.openreferral.org/en/latest/hsds/
- IATI Standard: https://iatistandard.org/en/iati-standard/
- VolunteerMatch API: https://www.volunteermatch.org/api/
- Mailchimp Marketing API: https://mailchimp.com/developer/marketing/api/
- Twilio Messaging API: https://www.twilio.com/docs/messaging/api
- Google Ad Grants Help: https://support.google.com/grants/
- OFAC Sanctions Lists: https://ofac.treasury.gov/sanctions-list-service
- Creative Commons Licenses: https://creativecommons.org/share-your-work/cclicenses/
- IFRS Sustainability Disclosure Standards: https://www.ifrs.org/issued-standards/ifrs-sustainability-standards-navigator/
- GRI Standards: https://www.globalreporting.org/standards/
- 360Giving Data Standard: https://standard.threesixtygiving.org/en/latest/

## Batch 70 - Media, entertainment, creator economy, publishing operations, rights management, audience analytics, and community moderation workflows

Official sources used for creator payouts/memberships, platform publishing, RSS/WebSub syndication, provenance, media rights, analytics, community moderation, and event listings.

- YouTube Data API Videos: https://developers.google.com/youtube/v3/docs/videos
- YouTube Data API CommentThreads: https://developers.google.com/youtube/v3/docs/commentThreads
- YouTube Analytics API: https://developers.google.com/youtube/analytics
- Google Analytics Data API: https://developers.google.com/analytics/devguides/reporting/data/v1
- TikTok Content Posting API: https://developers.tiktok.com/doc/content-posting-api-get-started/
- Twitch API Reference: https://dev.twitch.tv/docs/api/reference/
- Patreon API Documentation: https://docs.patreon.com/
- Stripe Connect Documentation: https://docs.stripe.com/connect
- RSS 2.0 Specification: https://www.rssboard.org/rss-specification
- WebSub Recommendation: https://www.w3.org/TR/websub/
- Schema.org MediaObject: https://schema.org/MediaObject
- C2PA Technical Specification: https://spec.c2pa.org/specifications/specifications/2.1/specs/C2PA_Specification.html
- IPTC Photo Metadata Standard: https://iptc.org/standards/photo-metadata/
- ISRC Standard: https://isrc.ifpi.org/isrc-standard
- DDEX Electronic Release Notification: https://kb.ddex.net/implementing-each-standard/best-practices-for-all-ddex-standards/electronic-release-notification-message-suite-standard-ern
- U.S. Copyright Office DMCA Section 512: https://www.copyright.gov/512/
- U.S. Copyright Office DMCA Designated Agent Directory: https://www.copyright.gov/dmca-directory/
- Discord Auto Moderation Resource: https://discord.com/developers/docs/resources/auto-moderation
- Reddit API Documentation: https://www.reddit.com/dev/api/
- Mastodon Reports API: https://docs.joinmastodon.org/methods/reports/
- ActivityPub Recommendation: https://www.w3.org/TR/activitypub/
- Ticketmaster Discovery API: https://developer.ticketmaster.com/products-and-docs/apis/discovery-api/v2/
- Meta Graph API: https://developers.facebook.com/docs/graph-api/
- Instagram Insights API: https://developers.facebook.com/docs/instagram-platform/instagram-api-with-instagram-login/insights
- IAB Podcast Measurement Guidelines: https://iabtechlab.com/standards/podcast-measurement-guidelines/
- FTC Endorsements, Influencers, and Reviews: https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews

## Batch 71 - Real estate, property management, construction operations, facilities maintenance, tenant services, and asset lifecycle workflows

Official sources used for listings, leases, tenant services, construction project controls, BIM handover, facilities, building controls, energy, IAQ, and asset lifecycle workflows.

- RESO Data Dictionary: https://www.reso.org/data-dictionary/
- RESO Web API: https://www.reso.org/web-api/
- OSCRE Industry Data Model Standards: https://www.oscre.org/standards/
- HUD Fair Housing Act Overview: https://www.hud.gov/program_offices/fair_housing_equal_opp/fair_housing_act_overview
- HUD NSPIRE Standards: https://www.hud.gov/program_offices/public_indian_housing/reac/nspire/standards
- FTC Using Consumer Reports: What Landlords Need to Know: https://www.ftc.gov/business-guidance/resources/using-consumer-reports-what-landlords-need-know
- CFPB Consumer Reporting Companies: https://www.consumerfinance.gov/consumer-tools/credit-reports-and-scores/consumer-reporting-companies/
- Procore REST API Overview: https://developers.procore.com/documentation/rest-api-overview
- Autodesk Construction Cloud API: https://aps.autodesk.com/developer/overview/construction-cloud-api
- buildingSMART IFC: https://technical.buildingsmart.org/standards/ifc/
- buildingSMART BCF: https://technical.buildingsmart.org/standards/bcf/
- NIBS COBie: https://www.nibs.org/projects/cobie
- ENERGY STAR Portfolio Manager Web Services: https://portfoliomanager.energystar.gov/webservices/home
- Project Haystack Documentation: https://project-haystack.org/doc/docHaystack/Overview
- Brick Schema: https://docs.brickschema.org/
- OpenADR Specifications: https://www.openadr.org/specification
- OSHA Recordkeeping Forms: https://www.osha.gov/recordkeeping/forms
- EPA Indoor Air Quality: https://www.epa.gov/indoor-air-quality-iaq
- ISO 55001 Asset Management: https://www.iso.org/standard/55089.html
- IFMA Facility Management Body of Knowledge: https://www.ifma.org/resources/fm-bok/
- CISA Security of Soft Targets and Crowded Places: https://www.cisa.gov/topics/physical-security/security-soft-targets-and-crowded-places
- ENERGY STAR Buildings and Plants: https://www.energystar.gov/buildings
- NIST Cyber-Physical Systems: https://www.nist.gov/cps
- International Code Council Codes: https://www.iccsafe.org/products-and-services/i-codes/2018-i-codes/ibc/
- GS1 EPCIS Standard: https://www.gs1.org/standards/epcis

## Batch 72 - Transportation, mobility, transit operations, fleet services, parking, tolling, route planning, and micromobility workflows

Official sources used for GTFS/GTFS Realtime/Flex, GBFS, MDS, CDS, WZDx, DATEX II, route planning, VIN/recalls, ELDs, alternative-fuel and EV charging, accessibility, parking, SmartWay, GeoJSON, OpenLR, and MaaS workflows.

- GTFS Schedule Reference: https://gtfs.org/schedule/reference/
- GTFS Realtime Reference: https://gtfs.org/documentation/realtime/reference/
- GTFS Flex / Booking Rules Fields: https://gtfs.org/schedule/reference/#booking_rulestxt
- General Bikeshare Feed Specification: https://github.com/MobilityData/gbfs/blob/master/gbfs.md
- Mobility Data Specification: https://github.com/openmobilityfoundation/mobility-data-specification
- Curb Data Specification: https://github.com/openmobilityfoundation/curb-data-specification
- Work Zone Data Exchange: https://github.com/usdot-jpo-ode/wzdx
- DATEX II: https://datex2.eu/
- Google Maps Routes API: https://developers.google.com/maps/documentation/routes
- OSRM API Documentation: https://project-osrm.org/docs/v5.24.0/api/
- OpenStreetMap Overpass API: https://wiki.openstreetmap.org/wiki/Overpass_API
- National Transit Database: https://www.transit.dot.gov/ntd
- NHTSA vPIC API: https://vpic.nhtsa.dot.gov/api/
- NHTSA Datasets and APIs: https://www.nhtsa.gov/nhtsa-datasets-and-apis
- FMCSA Electronic Logging Devices: https://www.fmcsa.dot.gov/hours-service/elds/electronic-logging-devices
- NREL Alternative Fuel Stations API: https://developer.nrel.gov/docs/transportation/alt-fuel-stations-v1/
- Open Charge Point Protocol: https://openchargealliance.org/protocols/open-charge-point-protocol/
- Open Charge Point Interface: https://evroaming.org/ocpi/
- ADA Transportation: https://www.ada.gov/topics/transportation/
- FHWA Operations: https://ops.fhwa.dot.gov/
- EPA SmartWay: https://www.epa.gov/smartway
- OpenLR: https://www.openlr-association.com/
- Alliance for Parking Data Standards: https://www.allianceforparkingdatastandards.org/
- RFC 7946 GeoJSON: https://www.rfc-editor.org/rfc/rfc7946
- TOMP-API: https://github.com/TOMP-WG/TOMP-API

## Batch 73 - Banking, lending, credit, treasury, payments risk, consumer finance, and financial operations workflows

Official sources used for BSA/AML, sanctions, beneficial ownership, bank institution lookup, deposit insurance, ACH, FedNow, Fedwire, FX rates, ISO 20022, open-banking security, PCI scope, card disputes, ECOA, HMDA, TILA, RESPA, FCRA, consumer reporting, consumer complaints, funds availability, and bank statement reconciliation workflows.

- FFIEC BSA/AML Examination Manual: https://bsaaml.ffiec.gov/
- OFAC Sanctions List Service: https://ofac.treasury.gov/sanctions-list-service
- FinCEN Beneficial Ownership Information: https://www.fincen.gov/boi
- FDIC BankFind Suite API: https://banks.data.fdic.gov/docs/
- FDIC Deposit Insurance: https://www.fdic.gov/resources/deposit-insurance/
- Nacha Operating Rules: https://www.nacha.org/rules
- Federal Reserve FedACH Services: https://www.frbservices.org/financial-services/ach
- Federal Reserve FedNow Service: https://www.frbservices.org/financial-services/fednow
- Federal Reserve Fedwire Funds Service: https://www.frbservices.org/financial-services/wires
- Federal Reserve Foreign Exchange Rates: https://www.frbservices.org/resources/financial-services/foreign-exchange-rates
- ISO 20022: https://www.iso20022.org/
- OpenID Financial-grade API: https://openid.net/wg/fapi/
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/
- Stripe Disputes Documentation: https://docs.stripe.com/disputes
- CFPB Regulation B: https://www.consumerfinance.gov/rules-policy/regulations/1002/
- CFPB Regulation C: https://www.consumerfinance.gov/rules-policy/regulations/1003/
- CFPB Regulation Z: https://www.consumerfinance.gov/rules-policy/regulations/1026/
- CFPB Regulation X: https://www.consumerfinance.gov/rules-policy/regulations/1024/
- CFPB Regulation V: https://www.consumerfinance.gov/rules-policy/regulations/1022/
- CFPB Consumer Reporting Companies: https://www.consumerfinance.gov/consumer-tools/credit-reports-and-scores/consumer-reporting-companies/
- CFPB Consumer Complaint Database: https://www.consumerfinance.gov/data-research/consumer-complaints/
- FTC Fair Credit Reporting Act: https://www.ftc.gov/legal-library/browse/statutes/fair-credit-reporting-act
- Federal Reserve Regulation CC: https://www.federalreserve.gov/supervisionreg/reglisting.htm
- CFPB HMDA Data: https://www.consumerfinance.gov/data-research/hmda/
- BAI Cash Management Balance Reporting: https://www.bai.org/bai-file-format/

## Batch 74 - Tax, payroll compliance, statutory reporting, equity compensation, close management, and audit workflows

Official sources used for employment taxes, payroll deposits, W-2/W-3, 1099, TIN matching, backup withholding, VAT/MTD, exemption certificates, FLSA, overtime, garnishment, I-9/E-Verify, EDGAR, XBRL/iXBRL, ESEF, IFRS taxonomy, equity information returns, Rule 701, SOX 404, PCAOB auditing standards, and GAO Yellow Book evidence workflows.

- IRS Publication 15 Employer's Tax Guide: https://www.irs.gov/publications/p15
- IRS Form 941: https://www.irs.gov/forms-pubs/about-form-941
- IRS Tax Calendar: https://www.irs.gov/businesses/small-businesses-self-employed/tax-calendar
- Electronic Federal Tax Payment System: https://www.eftps.gov/eftps/
- SSA Business Services Online: https://www.ssa.gov/employer/
- IRS Form 1099-NEC: https://www.irs.gov/forms-pubs/about-form-1099-nec
- IRS TIN Matching: https://www.irs.gov/tax-professionals/taxpayer-identification-number-tin-matching
- IRS Backup Withholding: https://www.irs.gov/businesses/small-businesses-self-employed/backup-withholding
- HMRC Making Tax Digital for VAT: https://www.gov.uk/guidance/use-software-to-submit-your-vat-returns
- Streamlined Sales Tax Exemption Certificate: https://www.streamlinedsalestax.org/for-businesses/exemption-certificate
- DOL Fair Labor Standards Act: https://www.dol.gov/agencies/whd/flsa
- DOL Overtime: https://www.dol.gov/agencies/whd/overtime
- DOL Wage Garnishment Fact Sheet: https://www.dol.gov/agencies/whd/fact-sheets/30-cppa
- USCIS Form I-9: https://www.uscis.gov/i-9
- E-Verify Employer Resources: https://www.e-verify.gov/employers
- SEC EDGAR Filer Manual: https://www.sec.gov/info/edgar/edmanuals.htm
- SEC EDGAR APIs: https://www.sec.gov/search-filings/edgar-application-programming-interfaces
- SEC Management's Reports on Internal Control Over Financial Reporting: https://www.sec.gov/rules/final/33-8238.htm
- IFRS Accounting Taxonomy: https://www.ifrs.org/issued-standards/ifrs-taxonomy/
- European Single Electronic Format: https://www.esma.europa.eu/issuer-disclosure/european-single-electronic-format
- IRS Form 3921: https://www.irs.gov/forms-pubs/about-form-3921
- IRS Form 3922: https://www.irs.gov/forms-pubs/about-form-3922
- 17 CFR 230.701: https://www.ecfr.gov/current/title-17/chapter-II/part-230/section-230.701
- PCAOB Standards: https://pcaobus.org/oversight/standards
- GAO Yellow Book: https://www.gao.gov/yellowbook

## Batch 75 - Insurance claims, underwriting, actuarial, benefits administration, reinsurance, risk pooling, and broker operations workflows

Official sources used for ACORD insurance data exchange, NAIC solvency/market conduct/fraud/ORSA, producer licensing, SERFF filings, FHIR claims/EOB/coverage, CMS HIPAA simplification and appeals, ERISA/COBRA, marketplace appeals, catastrophe events, IFRS 17, IAIS supervision, Medicare Secondary Payer, X12 transactions, and state-based licensing workflows.

- ACORD Standards: https://www.acord.org/standards
- NAIC Risk-Based Capital: https://content.naic.org/cipr-topics/risk-based-capital
- NAIC Market Conduct Annual Statement: https://content.naic.org/industry/market-conduct-annual-statement
- NAIC Insurance Fraud: https://content.naic.org/insurance-topics/insurance-fraud
- NAIC Own Risk and Solvency Assessment: https://content.naic.org/cipr-topics/own-risk-and-solvency-assessment-orsa
- NIPR Licensing Center: https://nipr.com/licensing-center
- SERFF Filing Access: https://www.serff.com/
- HL7 FHIR Claim: https://hl7.org/fhir/claim.html
- HL7 FHIR ExplanationOfBenefit: https://hl7.org/fhir/explanationofbenefit.html
- HL7 FHIR Coverage: https://hl7.org/fhir/coverage.html
- CMS Administrative Simplification: https://www.cms.gov/priorities/key-initiatives/burden-reduction/administrative-simplification
- CMS Appeals and Grievances: https://www.cms.gov/medicare/appeals-grievances
- CMS HCPCS: https://www.cms.gov/medicare/coding-billing/healthcare-common-procedure-system
- DOL ERISA: https://www.dol.gov/general/topic/health-plans/erisa
- DOL COBRA: https://www.dol.gov/general/topic/health-plans/cobra
- HealthCare.gov Appeals: https://www.healthcare.gov/marketplace-appeals/
- FEMA National Flood Insurance Program: https://www.fema.gov/flood-insurance
- OpenFEMA Disaster Declarations Summaries: https://www.fema.gov/openfema-data-page/disaster-declarations-summaries-v2
- USGS Earthquake API: https://earthquake.usgs.gov/fdsnws/event/1/
- NOAA Storm Events Database: https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=gov.noaa.ncdc:C00773
- IFRS 17 Insurance Contracts: https://www.ifrs.org/issued-standards/list-of-standards/ifrs-17-insurance-contracts/
- IAIS Insurance Core Principles: https://www.iaisweb.org/activities-topics/standard-setting/insurance-core-principles/
- CMS Medicare Secondary Payer: https://www.cms.gov/medicare/coordination-benefits-recovery/overview/medicare-secondary-payer
- X12 Health Care Claim and Payment Standards: https://x12.org/products
- State Based Systems: https://www.statebasedsystems.com/

## Batch 76 - Environmental, climate risk, carbon accounting, sustainability reporting, water, waste, and ESG operations workflows

Official sources used for GHG Protocol corporate/scope accounting, EPA GHGRP/FLIGHT/eGRID/WARM/TRI/RCRAInfo/ECHO/Envirofacts/EJScreen, USGS and Water Quality Portal water data, EPA SDWIS, ENERGY STAR Portfolio Manager, IFRS S1/S2, GRI, EFRAG ESRS, TCFD, SBTi, PCAF, FEMA NRI, and NOAA climate evidence workflows.

- GHG Protocol Corporate Standard: https://ghgprotocol.org/corporate-standard
- GHG Protocol Scope 2 Guidance: https://ghgprotocol.org/scope-2-guidance
- GHG Protocol Scope 3 Standard: https://ghgprotocol.org/standards/scope-3-standard
- EPA Greenhouse Gas Reporting Program: https://www.epa.gov/ghgreporting
- EPA FLIGHT GHGRP Facility Data: https://ghgdata.epa.gov/ghgp/main.do
- EPA eGRID: https://www.epa.gov/egrid
- EPA Waste Reduction Model: https://www.epa.gov/warm
- EPA Toxics Release Inventory: https://www.epa.gov/toxics-release-inventory-tri-program
- EPA RCRAInfo: https://www.epa.gov/enviro/rcrainfo
- EPA Enforcement and Compliance History Online: https://echo.epa.gov/
- EPA Envirofacts: https://www.epa.gov/enviro
- USGS Water Data: https://waterdata.usgs.gov/
- Water Quality Portal: https://www.waterqualitydata.us/
- EPA SDWIS Federal Reporting: https://www.epa.gov/ground-water-and-drinking-water/safe-drinking-water-information-system-sdwis-federal-reporting
- ENERGY STAR Portfolio Manager: https://portfoliomanager.energystar.gov/pm/
- IFRS S1 General Requirements: https://www.ifrs.org/issued-standards/ifrs-sustainability-standards-navigator/ifrs-s1-general-requirements/
- IFRS S2 Climate-related Disclosures: https://www.ifrs.org/issued-standards/ifrs-sustainability-standards-navigator/ifrs-s2-climate-related-disclosures/
- GRI Standards: https://www.globalreporting.org/standards/
- EFRAG ESRS: https://www.efrag.org/en/sustainability-reporting/esrs
- TCFD Recommendations: https://www.fsb-tcfd.org/recommendations/
- SBTi Standards: https://sciencebasedtargets.org/standards
- PCAF Global GHG Accounting and Reporting Standard: https://carbonaccountingfinancials.com/standard
- FEMA National Risk Index: https://hazards.fema.gov/nri/
- NOAA Climate Data Online: https://www.ncei.noaa.gov/cdo-web/
- EPA EJScreen: https://www.epa.gov/ejscreen

## Batch 77 - Food safety, agriculture compliance, farm operations, traceability, animal health, nutrition, and supply-chain quality workflows

Official sources used for FDA FSMA preventive controls, traceability, produce safety, RFR, recalls, prior notice, facility registration, labeling/allergens, USDA FoodData Central, FSIS HACCP/recalls/labeling, USDA Organic, GAP/GHP, Market News, PACA, APHIS animal disease traceability/veterinary services/export, FNS school nutrition standards, EPA pesticide worker protection, CDC foodborne outbreaks, GS1 EPCIS, and Codex food hygiene workflows.

- FDA FSMA Preventive Controls for Human Food: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-preventive-controls-human-food
- FDA FSMA Food Traceability Rule: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-requirements-additional-traceability-records-certain-foods
- FDA FSMA Produce Safety Rule: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
- FDA Reportable Food Registry: https://www.fda.gov/food/compliance-enforcement-food/reportable-food-registry-industry
- FDA Recalls, Market Withdrawals, and Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Prior Notice of Imported Foods: https://www.fda.gov/food/importing-food-products-united-states/prior-notice-imported-foods
- FDA Food Facility Registration: https://www.fda.gov/food/registration-food-facilities-and-other-submissions/registration-food-facilities-and-other-submissions
- FDA Food Labeling and Nutrition: https://www.fda.gov/food/food-labeling-nutrition
- FDA Food Allergies: https://www.fda.gov/food/food-labeling-nutrition/food-allergies
- USDA FoodData Central API: https://fdc.nal.usda.gov/
- USDA FSIS HACCP: https://www.fsis.usda.gov/inspection/compliance-guidance/haccp
- USDA FSIS Recalls and Public Health Alerts: https://www.fsis.usda.gov/recalls
- USDA FSIS Labeling: https://www.fsis.usda.gov/inspection/compliance-guidance/labeling
- USDA National Organic Program: https://www.ams.usda.gov/about-ams/programs-offices/national-organic-program
- USDA AMS GAP/GHP Audits: https://www.ams.usda.gov/services/auditing/gap-ghp
- USDA AMS Market News: https://www.ams.usda.gov/market-news
- USDA PACA: https://www.ams.usda.gov/services/paca
- USDA APHIS Animal Disease Traceability: https://www.aphis.usda.gov/livestock-poultry-disease/traceability
- USDA APHIS Veterinary Services: https://www.aphis.usda.gov/about/agency/veterinary-services
- USDA APHIS Animal and Animal Product Export: https://www.aphis.usda.gov/animal-product-export
- USDA FNS School Nutrition Standards: https://www.fns.usda.gov/cn/school-nutrition-standards
- EPA Agricultural Worker Protection Standard: https://www.epa.gov/pesticide-worker-safety/agricultural-worker-protection-standard-wps
- CDC Foodborne Outbreaks: https://www.cdc.gov/foodborne-outbreaks/index.html
- GS1 EPCIS Standard: https://ref.gs1.org/standards/epcis/
- Codex Food Hygiene Texts: https://www.fao.org/fao-who-codexalimentarius/codex-texts/guidelines/en/

## Batch 78 - Restaurant, grocery retail, foodservice, kitchen production, menu allergen, and cold-chain fulfillment workflows

Official sources used for FDA Food Code, retail food protection, employee health/personal hygiene, sesame/allergen facts, food labeling, recalls, FSMA traceability/preventive controls, FSIS danger zone/refrigeration/safe handling/HACCP/recalls, FoodSafety.gov internal temperatures/cold storage/four steps/power outage/FoodKeeper, CDC food safety/restaurant food safety/outbreaks, GS1 EPCIS, and USDA FoodData Central workflows.

- FDA Food Code 2022: https://www.fda.gov/food/fda-food-code/food-code-2022
- FDA Retail Food Protection: https://www.fda.gov/food/retail-food-protection
- FDA Voluntary National Retail Food Regulatory Program Standards: https://www.fda.gov/food/voluntary-national-retail-food-regulatory-program-standards
- FDA Employee Health and Personal Hygiene Handbook: https://www.fda.gov/food/retail-food-protection/employee-health-and-personal-hygiene-handbook
- FDA Food Code Sesame Major Food Allergen Factsheet: https://www.fda.gov/food/fda-food-code/addition-2022-food-code-sesame-added-major-food-allergen-factsheet
- FDA Food Allergies: https://www.fda.gov/food/food-labeling-nutrition/food-allergies
- FDA Food Labeling and Nutrition: https://www.fda.gov/food/food-labeling-nutrition
- FDA Recalls, Market Withdrawals, and Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA FSMA Food Traceability Rule: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-requirements-additional-traceability-records-certain-foods
- FDA FSMA Preventive Controls for Human Food: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-preventive-controls-human-food
- USDA FSIS Danger Zone: https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/danger-zone-40f-140f
- USDA FSIS Refrigeration and Food Safety: https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/refrigeration-and-food-safety
- USDA FSIS Safe Food Handling and Preparation: https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation
- USDA FSIS HACCP: https://www.fsis.usda.gov/inspection/compliance-guidance/haccp
- USDA FSIS Recalls and Public Health Alerts: https://www.fsis.usda.gov/recalls
- FoodSafety.gov Safe Minimum Internal Temperatures: https://www.foodsafety.gov/food-safety-charts/safe-minimum-internal-temperatures
- FoodSafety.gov Cold Food Storage Chart: https://www.foodsafety.gov/food-safety-charts/cold-food-storage-charts
- FoodSafety.gov Four Steps to Food Safety: https://www.foodsafety.gov/keep-food-safe/4-steps-to-food-safety
- FoodSafety.gov Food Safety During Power Outage: https://www.foodsafety.gov/food-safety-charts/food-safety-during-power-outage
- FoodSafety.gov FoodKeeper App: https://www.foodsafety.gov/keep-food-safe/foodkeeper-app
- CDC Food Safety: https://www.cdc.gov/food-safety/index.html
- CDC Restaurant Food Safety: https://www.cdc.gov/restaurant-food-safety/index.html
- CDC Foodborne Outbreaks: https://www.cdc.gov/foodborne-outbreaks/index.html
- GS1 EPCIS Standard: https://ref.gs1.org/standards/epcis/
- USDA FoodData Central API: https://fdc.nal.usda.gov/

## Batch 79 - Hospitality operations, hotel facilities, guest experience, event venues, spa/wellness, and travel service workflows

Official and primary sources used for ADA accessible design/service animals, USFA fire-safe lodging, Ready.gov business preparedness, FTC fee disclosure, PCI DSS, OSHA slips/recordkeeping, EPA bed bugs/IAQ, CDC Legionella/MAHC/hot tub/traveler health/VSP, State Department travel advisories, DOT airline refunds/customer-service dashboard, TSA travel, OpenTravel specifications, NIST privacy, ENERGY STAR Portfolio Manager, NFPA 101, and CPSC public playground safety workflows.

- ADA 2010 Standards for Accessible Design: https://www.ada.gov/law-and-regs/design-standards/2010-stds/
- ADA Service Animals: https://www.ada.gov/resources/service-animals-2010-requirements/
- USFA Fire-Safe Hotels and Motels: https://apps.usfa.fema.gov/hotel/
- Ready.gov Business: https://www.ready.gov/business
- FTC Rule on Unfair or Deceptive Fees: https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees
- FTC Economic Analysis of Hotel Resort Fees: https://www.ftc.gov/reports/economic-analysis-hotel-resort-fees
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/
- OSHA Slips, Trips, and Falls: https://www.osha.gov/slips-trips-falls
- OSHA Recordkeeping: https://www.osha.gov/recordkeeping
- EPA Bed Bugs: https://www.epa.gov/bedbugs
- EPA Indoor Air Quality: https://www.epa.gov/indoor-air-quality-iaq
- CDC Legionella Building Water Systems: https://www.cdc.gov/legionella/php/building-water-system/index.html
- CDC Model Aquatic Health Code: https://www.cdc.gov/healthy-swimming/php/mahc/index.html
- CDC Hot Tub User Information: https://www.cdc.gov/healthy-swimming/safety/hot-tub-user-information.html
- CDC Travelers' Health Destinations: https://wwwnc.cdc.gov/travel/destinations/list
- U.S. State Department Travel Advisories: https://travel.state.gov/content/travel/en/traveladvisories/traveladvisories.html/
- DOT Airline Refunds: https://www.transportation.gov/airconsumer/refunds
- DOT Airline Customer Service Dashboard: https://www.transportation.gov/airconsumer/airline-customer-service-dashboard
- TSA Travel: https://www.tsa.gov/travel
- OpenTravel Specifications: https://opentravel.org/
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- ENERGY STAR Portfolio Manager: https://portfoliomanager.energystar.gov/pm/
- NFPA 101 Life Safety Code: https://www.nfpa.org/codes-and-standards/nfpa-101-standard-development/101
- CDC Vessel Sanitation Program: https://www.cdc.gov/vessel-sanitation/index.html
- CPSC Public Playground Safety: https://www.cpsc.gov/safety-education/safety-guides/playgrounds/public-playground-safety-handbook

## Batch 80 - Consumer services, field service, repair dispatch, appointments, subscriptions, warranties, and returns workflows

Official sources used for FTC negative option, mail-order, warranty, Magnuson-Moss, repair restriction, ROSCA, cooling-off, online advertising, and refund contexts; CPSC recalls/SaferProducts/business education; NHTSA recalls; EPA Section 608; OSHA LOTO/electrical/HazCom/PPE/recordkeeping; FCC unwanted calls/texts; CFPB complaints; USPS returns; NIST Privacy Framework; and PCI DSS workflows.

- FTC Negative Option Rule: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- FTC Mail, Internet, or Telephone Order Merchandise Rule: https://www.ftc.gov/legal-library/browse/rules/mail-internet-or-telephone-order-merchandise-rule
- FTC Businessperson's Guide to Federal Warranty Law: https://www.ftc.gov/business-guidance/resources/businesspersons-guide-federal-warranty-law
- Magnuson-Moss Warranty Act: https://www.ftc.gov/legal-library/browse/statutes/magnuson-moss-warranty-federal-trade-commission-improvements-act
- Nixing the Fix FTC Report: https://www.ftc.gov/reports/nixing-fix-ftc-report-congress-repair-restrictions
- Restore Online Shoppers' Confidence Act: https://www.ftc.gov/legal-library/browse/statutes/restore-online-shoppers-confidence-act
- FTC Cooling-Off Rule: https://www.ftc.gov/legal-library/browse/rules/cooling-period-sales-made-home-or-other-locations
- FTC Advertising and Marketing on the Internet: https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road
- FTC Refunds: https://www.ftc.gov/enforcement/refunds
- CPSC Recalls: https://www.cpsc.gov/Recalls
- SaferProducts.gov: https://www.saferproducts.gov/
- CPSC Business Education: https://www.cpsc.gov/Business--Manufacturing/Business-Education
- NHTSA Recalls: https://www.nhtsa.gov/recalls
- EPA Section 608 Technician Certification: https://www.epa.gov/section608
- EPA Section 608 Technician Certification Requirements: https://www.epa.gov/section608/section-608-technician-certification
- OSHA Control of Hazardous Energy: https://www.osha.gov/control-hazardous-energy
- OSHA Electrical: https://www.osha.gov/electrical
- OSHA Hazard Communication: https://www.osha.gov/hazcom
- OSHA Personal Protective Equipment: https://www.osha.gov/personal-protective-equipment
- OSHA Recordkeeping: https://www.osha.gov/recordkeeping
- FCC Stop Unwanted Robocalls and Texts: https://www.fcc.gov/consumers/guides/stop-unwanted-robocalls-and-texts
- CFPB Consumer Complaint Database: https://www.consumerfinance.gov/data-research/consumer-complaints/
- USPS Returns: https://www.usps.com/business/returns.htm
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/

## Batch 81 - Home services, utilities, telecom, smart-home, and residential safety workflows

Official sources used for FCC broadband labels, complaints, CPNI, cable TV, porting, and 911 contexts; FTC cooling-off, online advertising, negative option, and mail-order contexts; EPA lead RRP, mold, IAQ, and radon contexts; DOE and ENERGY STAR energy workflows; Ready.gov power-outage preparedness; USFA smoke alarms and escape plans; CPSC carbon monoxide and recalls; OSHA electrical and LOTO; NIST IoT/privacy; PCI DSS; and CFPB complaint contexts.

- FCC Broadband Consumer Labels: https://www.fcc.gov/broadbandlabels
- FCC Consumer Complaint Center: https://consumercomplaints.fcc.gov/hc/en-us
- FCC Number Porting: https://www.fcc.gov/consumers/guides/porting-keeping-your-phone-number-when-you-change-providers
- FCC Customer Proprietary Network Information: https://www.fcc.gov/general/customer-proprietary-network-information
- FCC Cable Television Consumer Guide: https://www.fcc.gov/consumers/guides/cable-television
- FCC 911 and E911 Services: https://www.fcc.gov/general/911-and-e911-services
- FTC Cooling-Off Rule: https://www.ftc.gov/legal-library/browse/rules/cooling-period-sales-made-home-or-other-locations
- FTC Advertising and Marketing on the Internet: https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road
- FTC Negative Option Rule: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- FTC Mail, Internet, or Telephone Order Merchandise Rule: https://www.ftc.gov/legal-library/browse/rules/mail-internet-or-telephone-order-merchandise-rule
- EPA Renovation, Repair and Painting Program: https://www.epa.gov/lead/renovation-repair-and-painting-program
- EPA Mold: https://www.epa.gov/mold
- EPA Indoor Air Quality: https://www.epa.gov/indoor-air-quality-iaq
- EPA Radon: https://www.epa.gov/radon
- DOE Energy Saver Home Energy Assessments: https://www.energy.gov/energysaver/home-energy-assessments
- ENERGY STAR Smart Thermostats: https://www.energystar.gov/products/smart_thermostats
- Ready.gov Power Outages: https://www.ready.gov/power-outages
- USFA Smoke Alarms: https://www.usfa.fema.gov/prevention/home-fires/prepare-for-fire/smoke-alarms/
- USFA Escape Planning: https://www.usfa.fema.gov/prevention/home-fires/prepare-for-fire/escape-planning/
- CPSC Carbon Monoxide Information Center: https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Carbon-Monoxide-Information-Center
- CPSC Recalls: https://www.cpsc.gov/Recalls
- OSHA Electrical: https://www.osha.gov/electrical
- OSHA Control of Hazardous Energy: https://www.osha.gov/control-hazardous-energy
- NIST Cybersecurity for IoT Program: https://www.nist.gov/itl/applied-cybersecurity/nist-cybersecurity-iot-program
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/
- CFPB Consumer Complaint Database: https://www.consumerfinance.gov/data-research/consumer-complaints/

## Batch 82 - Local commerce, marketplace, bookings, memberships, loyalty, and merchant operations workflows

Official sources used for Google Business Profile, Google Merchant, Google Maps Places, Yelp Fusion/review response, Schema.org commerce vocabulary, Square Bookings/Customers/Loyalty/Gift Cards/Merchants/Disputes/Catalog/Orders/Refunds, Stripe Connect/Disputes/Terminal/Subscriptions, Calendly, Eventbrite, Mailchimp, Twilio, Meta Graph, FTC advertising/endorsement/junk-fee/negative-option/mail-order, PCI DSS, and NIST Privacy Framework contexts.

- Google Business Profile APIs: https://developers.google.com/my-business
- Google Merchant API: https://developers.google.com/merchant/api
- Google Maps Places API: https://developers.google.com/maps/documentation/places/web-service
- Yelp Fusion API: https://docs.developer.yelp.com/docs/fusion-intro
- Yelp Respond to Reviews API: https://docs.developer.yelp.com/docs/respond-to-reviews-api
- Schema.org LocalBusiness: https://schema.org/LocalBusiness
- Schema.org Offer: https://schema.org/Offer
- Schema.org Review: https://schema.org/Review
- Schema.org Event: https://schema.org/Event
- Schema.org Reservation: https://schema.org/Reservation
- Schema.org MemberProgram: https://schema.org/MemberProgram
- Schema.org MerchantReturnPolicy: https://schema.org/MerchantReturnPolicy
- Square Bookings API: https://developer.squareup.com/reference/square/bookings-api
- Square Customers API: https://developer.squareup.com/reference/square/customers-api
- Square Loyalty API: https://developer.squareup.com/reference/square/loyalty-api
- Square Gift Cards API: https://developer.squareup.com/reference/square/gift-cards-api
- Square Merchants API: https://developer.squareup.com/reference/square/merchants-api
- Square Disputes API: https://developer.squareup.com/reference/square/disputes-api
- Square Catalog API: https://developer.squareup.com/reference/square/catalog-api
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Refunds API: https://developer.squareup.com/reference/square/refunds-api
- Stripe Connect Documentation: https://docs.stripe.com/connect
- Stripe Disputes: https://docs.stripe.com/disputes
- Stripe Terminal: https://docs.stripe.com/terminal
- Stripe Subscriptions: https://docs.stripe.com/billing/subscriptions/overview
- Calendly Developer API: https://developer.calendly.com/
- Eventbrite API: https://www.eventbrite.com/platform/api
- Mailchimp Marketing API List Members: https://mailchimp.com/developer/marketing/api/list-members/
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- Meta Graph API: https://developers.facebook.com/docs/graph-api/
- FTC Advertising and Marketing on the Internet: https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road
- FTC Endorsement Guides: https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking
- FTC Junk Fees Rule: https://www.ftc.gov/legal-library/browse/rules/junk-fees-rule
- FTC Negative Option Rule: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- FTC Mail, Internet, or Telephone Order Merchandise Rule: https://www.ftc.gov/legal-library/browse/rules/mail-internet-or-telephone-order-merchandise-rule
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/
- NIST Privacy Framework: https://www.nist.gov/privacy-framework

## Batch 83 - Small business licensing, local permits, inspections, tax registration, storefront compliance, and economic-development workflows

Official sources used for SBA registration, licenses/permits, tax IDs, compliance, insurance, local assistance, federal contracting, and emergency preparation; IRS EIN and business tax contexts; FinCEN BOI; USPTO trademarks; DOL workplace posters and FLSA; OSHA recordkeeping and slips/trips/falls; ADA Title III and Access Board standards; ICC and NFPA code-family contexts; FDA Food Code and retail food protection; TTB regulated business startup; Ready Business; Census Business Builder/geocoding; EDA funding programs; Grants.gov search; and SAM.gov registration/entity API contexts.

- SBA Register Your Business: https://www.sba.gov/business-guide/launch-your-business/register-your-business
- SBA Apply for Licenses and Permits: https://www.sba.gov/business-guide/launch-your-business/apply-licenses-permits
- SBA Get Federal and State Tax ID Numbers: https://www.sba.gov/business-guide/launch-your-business/get-federal-state-tax-id-numbers
- SBA Stay Legally Compliant: https://www.sba.gov/business-guide/manage-your-business/stay-legally-compliant
- SBA Get Business Insurance: https://www.sba.gov/business-guide/launch-your-business/get-business-insurance
- SBA Local Assistance: https://www.sba.gov/local-assistance
- SBA Federal Contracting: https://www.sba.gov/federal-contracting
- SBA Prepare for Emergencies: https://www.sba.gov/business-guide/manage-your-business/prepare-emergencies
- IRS Employer ID Numbers: https://www.irs.gov/businesses/small-businesses-self-employed/employer-id-numbers
- IRS Business Taxes: https://www.irs.gov/businesses/small-businesses-self-employed/business-taxes
- FinCEN Beneficial Ownership Information: https://www.fincen.gov/boi
- USPTO Trademark Basics: https://www.uspto.gov/trademarks/basics
- USPTO Apply Online: https://www.uspto.gov/trademarks/apply
- DOL Workplace Posters: https://www.dol.gov/general/topics/posters
- DOL Fair Labor Standards Act: https://www.dol.gov/agencies/whd/flsa
- OSHA Recordkeeping: https://www.osha.gov/recordkeeping
- OSHA Slips, Trips, and Falls: https://www.osha.gov/slips-trips-falls
- ADA Title III: https://www.ada.gov/topics/title-iii/
- U.S. Access Board ADA Standards: https://www.access-board.gov/ada/
- International Code Council I-Codes: https://www.iccsafe.org/products-and-services/i-codes/
- NFPA 101 Life Safety Code: https://www.nfpa.org/codes-and-standards/nfpa-101-standard-development/101
- FDA Food Code 2022: https://www.fda.gov/food/fda-food-code/food-code-2022
- FDA Retail Food Protection: https://www.fda.gov/food/retail-food-protection
- FDA Voluntary National Retail Food Regulatory Program Standards: https://www.fda.gov/food/voluntary-national-retail-food-regulatory-program-standards
- TTB Starting a New Business: https://www.ttb.gov/business-central/starting-a-new-business
- Ready Business: https://www.ready.gov/business
- Census Business Builder: https://www.census.gov/data/data-tools/cbb.html
- Census Geocoding Services API: https://geocoding.geo.census.gov/geocoder/Geocoding_Services_API.html
- EDA Funding Programs: https://www.eda.gov/funding/programs
- Grants.gov Search Grants: https://www.grants.gov/search-grants
- SAM.gov Entity Registration: https://sam.gov/content/entity-registration
- SAM.gov Entity Management API: https://open.gsa.gov/api/entity-api/

## Batch 84 - Professional services, agencies, consultants, proposals, retainers, and practice operations workflows

Official sources used for HubSpot forms/deals, Salesforce leads/opportunities/tasks, Clio, Docusign templates/envelopes, QuickBooks/Xero/Stripe/Harvest invoices, Google Calendar/Drive, Microsoft Graph, Slack workflows, Asana, monday.com, Harvest and Toggl time entries, PMI PMBOK, ABA model rules, Google Ads, Meta Marketing API, Google Analytics Data API, NIST Privacy Framework, PCI DSS, FTC advertising/endorsements, and ISO quality management contexts.

- HubSpot Marketing Forms API Guide: https://developers.hubspot.com/docs/api-reference/marketing-forms-v3/guide
- HubSpot CRM Deals: https://developers.hubspot.com/docs/api-reference/crm-deals-v3/guide
- Salesforce Lead Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_lead.htm
- Salesforce Opportunity Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_opportunity.htm
- Salesforce Task Object: https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_task.htm
- Clio API Reference: https://docs.developers.clio.com/api-reference/
- eSignature REST API Envelopes: https://developers.docusign.com/docs/esign-rest-api/reference/envelopes/envelopes/
- Docusign eSignature Templates: https://developers.docusign.com/docs/esign-rest-api/reference/templates/templates/
- QuickBooks Online Invoice API: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/invoice
- Xero Accounting API invoices: https://developer.xero.com/documentation/api/accounting/invoices
- Stripe Invoicing Overview: https://docs.stripe.com/invoicing/overview
- Stripe Subscriptions Overview: https://docs.stripe.com/billing/subscriptions/overview
- Google Calendar Events API: https://developers.google.com/workspace/calendar/api/v3/reference/events
- Google Drive API Files: https://developers.google.com/drive/api/reference/rest/v3/files
- Google Drive API Changes: https://developers.google.com/drive/api/reference/rest/v3/changes
- Microsoft Graph DriveItem Delta: https://learn.microsoft.com/en-us/graph/api/driveitem-delta?view=graph-rest-1.0
- Slack Workflows: https://api.slack.com/automation/workflows
- Asana Tasks API: https://developers.asana.com/reference/tasks
- Asana Projects API: https://developers.asana.com/reference/projects
- monday.com Items API: https://developer.monday.com/api-reference/reference/items
- monday.com Boards API: https://developer.monday.com/api-reference/reference/boards
- Harvest Time Entries API: https://help.getharvest.com/api-v2/timesheets-api/timesheets/time-entries/
- Harvest Invoices API: https://help.getharvest.com/api-v2/invoices-api/invoices/invoices/
- Toggl Track Time Entries API: https://developers.track.toggl.com/docs/api/time_entries
- PMI PMBOK Guide and Standards: https://www.pmi.org/pmbok-guide-standards/foundational/pmbok
- ABA Model Rule 1.6 Confidentiality of Information: https://www.americanbar.org/groups/professional_responsibility/publications/model_rules_of_professional_conduct/rule_1_6_confidentiality_of_information/
- ABA Model Rule 1.7 Conflict of Interest: Current Clients: https://www.americanbar.org/groups/professional_responsibility/publications/model_rules_of_professional_conduct/rule_1_7_conflict_of_interest_current_clients/
- Google Ads API: https://developers.google.com/google-ads/api/docs/start
- Meta Marketing API: https://developers.facebook.com/docs/marketing-apis/
- Google Analytics Data API: https://developers.google.com/analytics/devguides/reporting/data/v1
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/
- FTC Advertising and Marketing on the Internet: https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road
- FTC Endorsements, Influencers, and Reviews: https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews
- ISO 9001 Quality Management: https://www.iso.org/iso-9001-quality-management.html

## Batch 85 - Personal services, wellness, salons, fitness, coaching, classes, and appointment-based service workflows

Official sources used for Square Bookings/Customers/Loyalty/Gift Cards/Orders/Catalog, Calendly, Stripe subscriptions/invoicing/Terminal, Google Calendar/Drive, Twilio, Mailchimp, Schema.org Event/MemberProgram/Reservation, FTC advertising/endorsements/negative option/health-products guidance, FDA cosmetics and tattoo/permanent makeup guidance, CDC physical activity guidance, OSHA HazCom/PPE/recordkeeping/slips-trips-falls, ADA Title III, Access Board ADA standards, SBA licenses and permits, CPSC recalls, NIST Privacy Framework, and PCI DSS contexts.

- Square Bookings API: https://developer.squareup.com/reference/square/bookings-api
- Square Customers API: https://developer.squareup.com/reference/square/customers-api
- Square Loyalty API: https://developer.squareup.com/reference/square/loyalty-api
- Square Gift Cards API: https://developer.squareup.com/reference/square/gift-cards-api
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Catalog API: https://developer.squareup.com/reference/square/catalog-api
- Calendly Developer API: https://developer.calendly.com/
- Stripe Subscriptions Overview: https://docs.stripe.com/billing/subscriptions/overview
- Stripe Invoicing Overview: https://docs.stripe.com/invoicing/overview
- Stripe Terminal: https://docs.stripe.com/terminal
- Google Calendar Events API: https://developers.google.com/workspace/calendar/api/v3/reference/events
- Google Drive API Files: https://developers.google.com/drive/api/reference/rest/v3/files
- Google Drive API Changes: https://developers.google.com/drive/api/reference/rest/v3/changes
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- Mailchimp Marketing API List Members: https://mailchimp.com/developer/marketing/api/list-members/
- Schema.org Event: https://schema.org/Event
- Schema.org MemberProgram: https://schema.org/MemberProgram
- Schema.org Reservation: https://schema.org/Reservation
- FTC Advertising and Marketing on the Internet: https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road
- FTC Endorsements, Influencers, and Reviews: https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews
- FTC Negative Option Rule: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- FTC Health Products Compliance Guidance: https://www.ftc.gov/business-guidance/resources/health-products-compliance-guidance
- FDA Cosmetics Under U.S. Law: https://www.fda.gov/cosmetics/cosmetics-laws-regulations/cosmetics-us-law
- FDA Tattoos and Permanent Makeup Fact Sheet: https://www.fda.gov/cosmetics/cosmetic-products/tattoos-permanent-makeup-fact-sheet
- CDC Physical Activity Basics: https://www.cdc.gov/physical-activity-basics/
- OSHA Hazard Communication: https://www.osha.gov/hazcom
- OSHA Personal Protective Equipment: https://www.osha.gov/personal-protective-equipment
- OSHA Recordkeeping: https://www.osha.gov/recordkeeping
- OSHA Slips, Trips, and Falls: https://www.osha.gov/slips-trips-falls
- ADA Title III: https://www.ada.gov/topics/title-iii/
- U.S. Access Board ADA Standards: https://www.access-board.gov/ada/
- SBA Apply for Licenses and Permits: https://www.sba.gov/business-guide/launch-your-business/apply-licenses-permits
- CPSC Recalls: https://www.cpsc.gov/Recalls
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/

## Batch 86 - Childcare, camps, youth programs, tutoring, after-school, and family-service workflows

Official sources used for ChildCare.gov health/safety, licensing, ratios, and background-check contexts; ACF Office of Child Care and CCDF; Head Start active supervision; CDC early care, immunization, food safety, and aquatic safety contexts; CPSC playground and recall contexts; NHTSA child passenger safety; USDA FNS CACFP; FTC COPPA; StopBullying.gov; Child Welfare Information Gateway mandatory reporting; FERPA/student privacy; and Square, Stripe, Google Calendar, Twilio, NIST, FEMA/Ready.gov, ADA, and Access Board contexts.

- ChildCare.gov Health and Safety Requirements: https://childcare.gov/consumer-education/health-and-safety-requirements
- ChildCare.gov Child Care Licensing and Regulations: https://childcare.gov/consumer-education/child-care-licensing-and-regulations
- ChildCare.gov Ratios and Group Sizes: https://childcare.gov/consumer-education/ratios-and-group-sizes
- ChildCare.gov Background Checks: https://childcare.gov/consumer-education/background-checks
- ACF Office of Child Care: https://www.acf.hhs.gov/occ
- ACF Child Care and Development Fund: https://www.acf.hhs.gov/occ/programs/child-care-and-development-fund
- Head Start Active Supervision: https://eclkc.ohs.acf.hhs.gov/safety-practices/article/active-supervision
- CDC Early Care and Education: https://www.cdc.gov/early-care-education/
- CDC Child and Adolescent Immunization Schedule: https://www.cdc.gov/vaccines/hcp/imz-schedules/child-adolescent-age.html
- CDC Food Safety: https://www.cdc.gov/food-safety/
- CDC Model Aquatic Health Code: https://www.cdc.gov/model-aquatic-health-code/
- CPSC Public Playground Safety Handbook: https://www.cpsc.gov/s3fs-public/325.pdf
- CPSC Recalls: https://www.cpsc.gov/Recalls
- NHTSA Car Seats and Booster Seats: https://www.nhtsa.gov/vehicle-safety/car-seats-and-booster-seats
- USDA FNS Child and Adult Care Food Program: https://www.fns.usda.gov/cacfp
- FTC COPPA Rule: https://www.ftc.gov/legal-library/browse/rules/childrens-online-privacy-protection-rule-coppa
- StopBullying.gov: https://www.stopbullying.gov/
- Child Welfare Information Gateway Mandatory Reporting: https://www.childwelfare.gov/topics/systemwide/laws-policies/statutes/manda/
- Student Privacy Policy Office FERPA: https://studentprivacy.ed.gov/
- Square Bookings API: https://developer.squareup.com/reference/square/bookings-api
- Square Customers API: https://developer.squareup.com/reference/square/customers-api
- Stripe Invoicing Overview: https://docs.stripe.com/invoicing/overview
- Google Calendar Events API: https://developers.google.com/workspace/calendar/api/v3/reference/events
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- FEMA Ready Business: https://www.ready.gov/business
- Ready.gov Power Outages: https://www.ready.gov/power-outages
- ADA Title III: https://www.ada.gov/topics/title-iii/
- U.S. Access Board ADA Standards: https://www.access-board.gov/ada/

## Batch 87 - Pet services, veterinary-adjacent care, grooming, boarding, training, and animal welfare workflows

Official and primary sources used for CDC healthy pets, rabies, and pet-food safety; USDA APHIS pet travel, animal welfare, and attending-veterinarian contexts; FDA animal/veterinary, animal drugs, animal food, and pet food; AVMA pet vaccination, microchipping, travel, and welfare contexts; ADA and DOT service-animal contexts; EPA pet flea/tick pesticide safety; and Square, Stripe, Google Calendar, Twilio, NIST, OSHA, FEMA, and Ready.gov operational contexts.

- CDC Healthy Pets, Healthy People: https://www.cdc.gov/healthy-pets/
- CDC Rabies: https://www.cdc.gov/rabies/
- CDC Pet Food Safety: https://www.cdc.gov/healthy-pets/about/pet-food-safety.html
- USDA APHIS Pet Travel: https://www.aphis.usda.gov/pet-travel
- USDA APHIS Animal Welfare: https://www.aphis.usda.gov/animal-welfare
- USDA APHIS Attending Veterinarian: https://www.aphis.usda.gov/animal-welfare/attending-veterinarian
- FDA Animal and Veterinary: https://www.fda.gov/animal-veterinary
- FDA Animal Drugs: https://www.fda.gov/animal-veterinary/products/animal-drugs
- FDA Animal Food and Feeds: https://www.fda.gov/animal-veterinary/animal-food-feeds
- FDA Pet Food: https://www.fda.gov/animal-veterinary/animal-food-feeds/pet-food
- AVMA Pet Vaccinations: https://www.avma.org/resources-tools/pet-owners/petcare/vaccinations
- AVMA Microchipping Animals: https://www.avma.org/resources-tools/pet-owners/petcare/microchipping-animals
- AVMA Traveling With Your Pet FAQ: https://www.avma.org/resources-tools/pet-owners/petcare/traveling-your-pet-faq
- AVMA Animal Welfare Principles: https://www.avma.org/resources-tools/avma-policies/animal-welfare-principles
- ADA Requirements: Service Animals: https://www.ada.gov/resources/service-animals-2010-requirements/
- DOT Service Animals: https://www.transportation.gov/individuals/aviation-consumer-protection/service-animals
- EPA Protecting Pets from Fleas and Ticks: https://www.epa.gov/safepestcontrol/protecting-pets-fleas-and-ticks
- Square Bookings API: https://developer.squareup.com/reference/square/bookings-api
- Square Customers API: https://developer.squareup.com/reference/square/customers-api
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Catalog API: https://developer.squareup.com/reference/square/catalog-api
- Stripe Subscriptions Overview: https://docs.stripe.com/billing/subscriptions/overview
- Stripe Invoicing Overview: https://docs.stripe.com/invoicing/overview
- Google Calendar Events API: https://developers.google.com/workspace/calendar/api/v3/reference/events
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- OSHA Hazard Communication: https://www.osha.gov/hazcom
- OSHA Personal Protective Equipment: https://www.osha.gov/personal-protective-equipment
- OSHA Recordkeeping: https://www.osha.gov/recordkeeping
- FEMA Ready Business: https://www.ready.gov/business
- Ready.gov Power Outages: https://www.ready.gov/power-outages

## Batch 88 - Automotive services, repair shops, dealerships, fleet maintenance, inspection, and roadside workflows

Official sources used for NHTSA VIN, dataset, recall, tire, odometer, and EV safety contexts; FMCSA/eCFR inspection, repair, maintenance, DVIR, and periodic inspection contexts; EPA used oil, refrigerant, and SmartWay contexts; OSHA lockout/tagout, electrical, HazCom, PPE, and recordkeeping contexts; FTC used-car, warranty, repair restriction, advertising, and fee contexts; CFPB auto-loan, ECOA, TILA, and complaint contexts; and Square, Stripe, Twilio, Google Calendar, NIST, NREL, and Ready.gov operational contexts.

- NHTSA vPIC API: https://vpic.nhtsa.dot.gov/api/
- NHTSA Datasets and APIs: https://www.nhtsa.gov/nhtsa-datasets-and-apis
- NHTSA Recalls: https://www.nhtsa.gov/recalls
- NHTSA Tires: https://www.nhtsa.gov/equipment/tires
- NHTSA Odometer Fraud: https://www.nhtsa.gov/equipment/odometer-fraud
- NHTSA Electric and Hybrid Vehicles: https://www.nhtsa.gov/vehicle-safety/electric-and-hybrid-vehicles
- FMCSA Electronic Logging Devices: https://www.fmcsa.dot.gov/hours-service/elds/electronic-logging-devices
- 49 CFR 396.3 Inspection, Repair, and Maintenance: https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-396/section-396.3
- 49 CFR 396.11 Driver Vehicle Inspection Reports: https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-396/section-396.11
- 49 CFR 396.17 Periodic Inspection: https://www.ecfr.gov/current/title-49/subtitle-B/chapter-III/subchapter-B/part-396/section-396.17
- EPA Managing, Reusing, and Recycling Used Oil: https://www.epa.gov/hw/managing-reusing-and-recycling-used-oil
- EPA Section 608 Technician Certification: https://www.epa.gov/section608
- EPA SmartWay: https://www.epa.gov/smartway
- NREL Alternative Fuel Stations API: https://developer.nrel.gov/docs/transportation/alt-fuel-stations-v1/
- OSHA Control of Hazardous Energy: https://www.osha.gov/control-hazardous-energy
- OSHA Electrical: https://www.osha.gov/electrical
- OSHA Hazard Communication: https://www.osha.gov/hazcom
- OSHA Personal Protective Equipment: https://www.osha.gov/personal-protective-equipment
- OSHA Recordkeeping: https://www.osha.gov/recordkeeping
- FTC Dealers Guide to the Used Car Rule: https://www.ftc.gov/business-guidance/resources/dealers-guide-used-car-rule
- FTC Used Car Rule: https://www.ftc.gov/legal-library/browse/rules/used-car-rule
- FTC Businessperson's Guide to Federal Warranty Law: https://www.ftc.gov/business-guidance/resources/businesspersons-guide-federal-warranty-law
- Magnuson-Moss Warranty Act: https://www.ftc.gov/legal-library/browse/statutes/magnuson-moss-warranty-federal-trade-commission-improvements-act
- FTC Nixing the Fix Report: https://www.ftc.gov/reports/nixing-fix-ftc-report-congress-repair-restrictions
- FTC Advertising and Marketing on the Internet: https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road
- FTC Rule on Unfair or Deceptive Fees: https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees
- CFPB Auto Loans: https://www.consumerfinance.gov/consumer-tools/auto-loans/
- CFPB Regulation B ECOA: https://www.consumerfinance.gov/rules-policy/regulations/1002/
- CFPB Regulation Z TILA: https://www.consumerfinance.gov/rules-policy/regulations/1026/
- CFPB Consumer Complaint Database: https://www.consumerfinance.gov/data-research/consumer-complaints/
- Square Bookings API: https://developer.squareup.com/reference/square/bookings-api
- Square Customers API: https://developer.squareup.com/reference/square/customers-api
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Stripe Invoicing Overview: https://docs.stripe.com/invoicing/overview
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- Google Calendar Events API: https://developers.google.com/workspace/calendar/api/v3/reference/events
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Ready.gov Power Outages: https://www.ready.gov/power-outages

## Batch 89 - Parking, mobility hubs, car wash, fueling, EV charging, tolling, and curbside service workflows

Official and primary sources used for APDS parking, OMF CDS/MDS, GBFS, TOMP, OCPP, OCPI, Access Board EV charging accessibility, FHWA tolling/pricing, NREL alternative fuel stations, EPA UST/SPCC/NPDES/used-oil contexts, OSHA HazCom/PPE/electrical/slips/recordkeeping contexts, FTC fee/negative-option/advertising contexts, PCI, Stripe, Square, Google Maps, Twilio, ADA, Access Board, and NIST privacy contexts.

- Alliance for Parking Data Standards: https://www.allianceforparkingdatastandards.org/
- Open Mobility Foundation Curb Data Specification: https://www.openmobilityfoundation.org/about-cds/
- Open Mobility Foundation Mobility Data Specification: https://www.openmobilityfoundation.org/about-mds/
- General Bikeshare Feed Specification: https://gbfs.org/
- TOMP API: https://github.com/TOMP-WG/TOMP-API
- Open Charge Point Protocol: https://openchargealliance.org/protocols/open-charge-point-protocol/
- Open Charge Point Interface: https://evroaming.org/ocpi/
- Accessible Electric Vehicle Charging Stations: https://www.access-board.gov/tad/ev/
- FHWA Tolling and Pricing: https://ops.fhwa.dot.gov/tolling_pricing/
- NREL Alternative Fuel Stations API: https://developer.nrel.gov/docs/transportation/alt-fuel-stations-v1/
- EPA Underground Storage Tanks: https://www.epa.gov/ust
- EPA Spill Prevention, Control, and Countermeasure: https://www.epa.gov/oil-spills-prevention-and-preparedness-regulations/spill-prevention-control-and-countermeasure-spcc
- EPA Stormwater Discharges from Industrial Activities: https://www.epa.gov/npdes/stormwater-discharges-industrial-activities
- EPA Managing, Reusing, and Recycling Used Oil: https://www.epa.gov/hw/managing-reusing-and-recycling-used-oil
- OSHA Hazard Communication: https://www.osha.gov/hazcom
- OSHA Personal Protective Equipment: https://www.osha.gov/personal-protective-equipment
- OSHA Electrical: https://www.osha.gov/electrical
- OSHA Slips, Trips, and Falls: https://www.osha.gov/slips-trips-falls
- OSHA Recordkeeping: https://www.osha.gov/recordkeeping
- FTC Negative Option Rule: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- FTC Rule on Unfair or Deceptive Fees: https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees
- FTC Advertising and Marketing on the Internet: https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/
- Stripe Terminal: https://docs.stripe.com/terminal
- Stripe Invoicing Overview: https://docs.stripe.com/invoicing/overview
- Stripe Subscriptions Overview: https://docs.stripe.com/billing/subscriptions/overview
- Stripe Refunds API: https://docs.stripe.com/api/refunds
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Catalog API: https://developer.squareup.com/reference/square/catalog-api
- Square Customers API: https://developer.squareup.com/reference/square/customers-api
- Square Disputes API: https://developer.squareup.com/reference/square/disputes-api
- Square Loyalty API: https://developer.squareup.com/reference/square/loyalty-api
- Google Maps Places API: https://developers.google.com/maps/documentation/places/web-service
- Google Routes API: https://developers.google.com/maps/documentation/routes
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- ADA Title III: https://www.ada.gov/topics/title-iii/
- ADA Transportation: https://www.ada.gov/topics/transportation/
- U.S. Access Board ADA Standards: https://www.access-board.gov/ada/
- NIST Privacy Framework: https://www.nist.gov/privacy-framework

## Batch 90 - Laundry, dry cleaning, textile services, uniforms, lockers, and local pickup-delivery workflows

Official and primary sources used for FTC care labeling and negative-option/fee contexts; CPSC flammable fabrics; CDC laundry/bedding infection control; OSHA bloodborne pathogens, HazCom, PPE, slips/trips/falls, and recordkeeping; EPA Safer Choice and NPDES industrial stormwater; eCFR dry-cleaning perchloroethylene standards; Square, Stripe, PCI, Google Routes, Twilio, NIST, ADA, Access Board, GS1, and USPS operational contexts.

- FTC Care Labeling Rule: https://www.ftc.gov/legal-library/browse/rules/care-labeling-textile-wearing-apparel-certain-piece-goods
- FTC Negative Option Rule: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- FTC Rule on Unfair or Deceptive Fees: https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees
- CPSC Flammable Fabrics Act: https://www.cpsc.gov/Business--Manufacturing/Business-Education/Business-Guidance/Flammable-Fabrics-Act
- CDC Laundry and Bedding Infection Control: https://www.cdc.gov/infection-control/hcp/environmental-control/laundry-bedding.html
- OSHA Bloodborne Pathogens: https://www.osha.gov/bloodborne-pathogens
- OSHA Hazard Communication: https://www.osha.gov/hazcom
- OSHA Personal Protective Equipment: https://www.osha.gov/personal-protective-equipment
- OSHA Slips, Trips, and Falls: https://www.osha.gov/slips-trips-falls
- OSHA Recordkeeping: https://www.osha.gov/recordkeeping
- EPA Safer Choice: https://www.epa.gov/saferchoice
- EPA Stormwater Discharges from Industrial Activities: https://www.epa.gov/npdes/stormwater-discharges-industrial-activities
- 40 CFR Part 63 Subpart M Dry Cleaning Facilities: https://www.ecfr.gov/current/title-40/chapter-I/subchapter-C/part-63/subpart-M
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Customers API: https://developer.squareup.com/reference/square/customers-api
- Square Inventory API: https://developer.squareup.com/reference/square/inventory-api
- Square Disputes API: https://developer.squareup.com/reference/square/disputes-api
- Stripe Subscriptions Overview: https://docs.stripe.com/billing/subscriptions/overview
- Stripe Invoicing Overview: https://docs.stripe.com/invoicing/overview
- Stripe Refunds API: https://docs.stripe.com/api/refunds
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/
- Google Routes API: https://developers.google.com/maps/documentation/routes
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- ADA Title III: https://www.ada.gov/topics/title-iii/
- U.S. Access Board ADA Standards: https://www.access-board.gov/ada/
- GS1 EPCIS and CBV: https://ref.gs1.org/standards/epcis/
- GS1 Digital Link: https://ref.gs1.org/standards/digital-link/
- USPS Returns: https://www.usps.com/business/returns.htm

## Batch 91 - Personal storage, self-storage, moving services, packing, relocation, and local logistics workflows

Official and primary sources used for Self Storage Association context, FMCSA Protect Your Move, registered mover search, household-goods complaints, cargo securement, USPS change-of-address and returns, OSHA materials handling, powered industrial trucks, slips/trips/falls, HazCom, PPE, EPA used-oil, mold, and bed bug contexts, FEMA/Ready, NFPA life safety, ADA/Access Board, FTC fee/negative-option/cooling-off, CFPB complaints, Stripe, PCI, Square, Google Routes, Twilio, NIST, and GS1 contexts.

- Self Storage Association: https://www.selfstorage.org/
- FMCSA Protect Your Move: https://www.fmcsa.dot.gov/protect-your-move
- FMCSA Registered Mover Search: https://www.fmcsa.dot.gov/protect-your-move/search-mover
- FMCSA File a Household Goods Complaint: https://www.fmcsa.dot.gov/protect-your-move/file-a-complaint
- FMCSA Cargo Securement Rules: https://www.fmcsa.dot.gov/regulations/cargo-securement/cargo-securement-rules
- USPS Change of Address: https://moversguide.usps.com/
- USPS Returns: https://www.usps.com/business/returns.htm
- OSHA Materials Handling and Storage: https://www.osha.gov/materials-handling-storage
- OSHA Powered Industrial Trucks: https://www.osha.gov/powered-industrial-trucks
- OSHA Slips, Trips, and Falls: https://www.osha.gov/slips-trips-falls
- OSHA Hazard Communication: https://www.osha.gov/hazcom
- OSHA Personal Protective Equipment: https://www.osha.gov/personal-protective-equipment
- EPA Managing, Reusing, and Recycling Used Oil: https://www.epa.gov/hw/managing-reusing-and-recycling-used-oil
- EPA Mold: https://www.epa.gov/mold
- EPA Bed Bugs: https://www.epa.gov/bedbugs
- FEMA Ready Business: https://www.ready.gov/business
- Ready.gov Power Outages: https://www.ready.gov/power-outages
- NFPA 101 Life Safety Code: https://www.nfpa.org/codes-and-standards/nfpa-101-standard-development/101
- ADA Title III: https://www.ada.gov/topics/title-iii/
- U.S. Access Board ADA Standards: https://www.access-board.gov/ada/
- FTC Rule on Unfair or Deceptive Fees: https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees
- FTC Negative Option Rule: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- FTC Cooling-Off Rule: https://www.ftc.gov/legal-library/browse/rules/cooling-period-sales-made-home-or-other-locations
- CFPB Consumer Complaint Database: https://www.consumerfinance.gov/data-research/consumer-complaints/
- Stripe Subscriptions Overview: https://docs.stripe.com/billing/subscriptions/overview
- Stripe Invoicing Overview: https://docs.stripe.com/invoicing/overview
- Stripe Refunds API: https://docs.stripe.com/api/refunds
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Customers API: https://developer.squareup.com/reference/square/customers-api
- Square Inventory API: https://developer.squareup.com/reference/square/inventory-api
- Google Routes API: https://developers.google.com/maps/documentation/routes
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- GS1 EPCIS and CBV: https://ref.gs1.org/standards/epcis/
- GS1 Digital Link: https://ref.gs1.org/standards/digital-link/

## Batch 92 - Home organization, junk removal, donation pickup, recycling, resale, and circular-commerce workflows

Official and primary sources used for EPA SMM, reduce/reuse/recycle, household hazardous waste, electronics donation/recycling, used household batteries, composting, WARM, RCRAInfo, used oil, Section 608, bed bugs, IRS charitable contribution and noncash donation forms, CPSC recalls and business education, FTC advertising/repair/fee guidance, OSHA materials handling/HazCom/PPE/slip-trip-fall guidance, Square, Stripe, Twilio, Google Routes, NIST, GS1, CDC food safety, and PCI contexts.

- EPA Sustainable Materials Management: https://www.epa.gov/smm
- EPA Reduce, Reuse, Recycle: https://www.epa.gov/recycle
- EPA Household Hazardous Waste: https://www.epa.gov/hw/household-hazardous-waste-hhw
- EPA Electronics Donation and Recycling: https://www.epa.gov/recycle/electronics-donation-and-recycling
- EPA Used Household Batteries: https://www.epa.gov/recycle/used-household-batteries
- EPA Composting at Home: https://www.epa.gov/recycle/composting-home
- IRS Publication 526 Charitable Contributions: https://www.irs.gov/publications/p526
- IRS Form 8283: https://www.irs.gov/forms-pubs/about-form-8283
- EPA WARM: https://www.epa.gov/warm
- EPA RCRAInfo: https://www.epa.gov/enviro/rcrainfo
- EPA Managing, Reusing, and Recycling Used Oil: https://www.epa.gov/hw/managing-reusing-and-recycling-used-oil
- EPA Section 608: https://www.epa.gov/section608
- EPA Bed Bugs: https://www.epa.gov/bedbugs
- CPSC Recalls: https://www.cpsc.gov/Recalls
- SaferProducts.gov: https://www.saferproducts.gov/
- CPSC Business Education: https://www.cpsc.gov/Business--Manufacturing/Business-Education
- IRS Tax Exempt Organization Search: https://www.irs.gov/charities-non-profits/tax-exempt-organization-search
- FTC Advertising and Marketing on the Internet: https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road
- FTC Nixing the Fix: https://www.ftc.gov/reports/nixing-fix-ftc-report-congress-repair-restrictions
- FTC Rule on Unfair or Deceptive Fees: https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees
- OSHA Materials Handling and Storage: https://www.osha.gov/materials-handling-storage
- OSHA Hazard Communication: https://www.osha.gov/hazcom
- OSHA Personal Protective Equipment: https://www.osha.gov/personal-protective-equipment
- OSHA Slips, Trips, and Falls: https://www.osha.gov/slips-trips-falls
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Catalog API: https://developer.squareup.com/reference/square/catalog-api
- Square Disputes API: https://developer.squareup.com/reference/square/disputes-api
- Square Customers API: https://developer.squareup.com/reference/square/customers-api
- Stripe Refunds API: https://docs.stripe.com/api/refunds
- Stripe Invoicing Overview: https://docs.stripe.com/invoicing/overview
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- Google Routes API: https://developers.google.com/maps/documentation/routes
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- GS1 EPCIS and CBV: https://ref.gs1.org/standards/epcis/
- CDC Food Safety: https://www.cdc.gov/food-safety/index.html
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/

## Batch 93 - Micro-retail, kiosks, vending, pop-ups, farmers markets, and temporary commerce workflows

Official and primary sources used for USDA SNAP retailer/farmers-market authorization, USDA AMS farmers market promotion and market news, eCFR SNAP retailer rules, IRS business records and 1099-K, FDA Food Code, retail food protection, food allergens, vending labeling, produce safety, recalls, CDC food safety, FTC advertising and fee guidance, ADA/Access Board, NFPA, OSHA heat and emergency preparedness, SBA permits, Stripe, Square, Google Routes, Twilio, NIST, GS1, and PCI contexts.

- USDA FNS SNAP Retailer: https://www.fns.usda.gov/snap/retailer
- USDA FNS SNAP Farmers Markets: https://www.fns.usda.gov/snap/retailer/farmers-markets
- USDA AMS Farmers Market Promotion Program: https://www.ams.usda.gov/services/grants/fmpp
- eCFR SNAP Retailer Participation Rules: https://www.ecfr.gov/current/title-7/subtitle-B/chapter-II/subchapter-C/part-278
- IRS Publication 583: https://www.irs.gov/publications/p583
- IRS Form 1099-K: https://www.irs.gov/businesses/understanding-your-form-1099-k
- FDA Vending Machine Labeling Requirements: https://www.fda.gov/food/food-labeling-nutrition/vending-machine-labeling-requirements
- OSHA Heat: https://www.osha.gov/heat
- OSHA Emergency Preparedness and Response: https://www.osha.gov/emergency-preparedness
- SBA Apply for Licenses and Permits: https://www.sba.gov/business-guide/launch-your-business/apply-licenses-permits
- FDA Food Code 2022: https://www.fda.gov/food/fda-food-code/food-code-2022
- FDA Food Allergies: https://www.fda.gov/food/food-labeling-nutrition/food-allergies
- FDA Food Labeling and Nutrition: https://www.fda.gov/food/food-labeling-nutrition
- FDA Retail Food Protection: https://www.fda.gov/food/retail-food-protection
- FDA FSMA Produce Safety Rule: https://www.fda.gov/food/food-safety-modernization-act-fsma/fsma-final-rule-produce-safety
- FDA Recalls, Market Withdrawals, and Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- USDA AMS Market News: https://www.ams.usda.gov/market-news
- USDA National Organic Program: https://www.ams.usda.gov/about-ams/programs-offices/national-organic-program
- CDC Food Safety: https://www.cdc.gov/food-safety/index.html
- FTC Advertising and Marketing on the Internet: https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road
- FTC Rule on Unfair or Deceptive Fees: https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees
- ADA Title III: https://www.ada.gov/topics/title-iii/
- U.S. Access Board ADA Standards: https://www.access-board.gov/ada/
- NFPA 101 Life Safety Code: https://www.nfpa.org/codes-and-standards/nfpa-101-standard-development/101
- Stripe Terminal: https://docs.stripe.com/terminal
- Stripe Refunds API: https://docs.stripe.com/api/refunds
- Stripe Disputes: https://docs.stripe.com/disputes
- Stripe Connect: https://docs.stripe.com/connect
- Stripe Tax: https://docs.stripe.com/tax
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Catalog API: https://developer.squareup.com/reference/square/catalog-api
- Square Inventory API: https://developer.squareup.com/reference/square/inventory-api
- Square Disputes API: https://developer.squareup.com/reference/square/disputes-api
- Google Routes API: https://developers.google.com/maps/documentation/routes
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- GS1 EPCIS and CBV: https://ref.gs1.org/standards/epcis/
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/

## Batch 94 - Creator merch, print-on-demand, drops, limited editions, digital collectibles, and fan commerce workflows

Official and primary sources used for Copyright Office copyright and DMCA context, USPTO trademark basics and search, FTC advertising, endorsements, mail-order shipping, negative-option, consumer-review, and dark-pattern contexts, IRS digital assets, SEC digital-asset investment-contract framework context, W3C WCAG, Shopify product/order/fulfillment objects, Stripe Checkout, Payment Intents, refunds, disputes, Connect, Tax, Square orders/catalog/inventory/disputes, Twilio messaging compliance, NIST privacy, GS1 EPCIS/Digital Link, USPS returns, CPSC recalls, and PCI standards.

- U.S. Copyright Office Copyright Basics: https://www.copyright.gov/circs/circ01.pdf
- U.S. Copyright Office DMCA Designated Agent Directory: https://www.copyright.gov/dmca-directory/
- USPTO Trademark Basics: https://www.uspto.gov/trademarks/basics
- USPTO Trademark Search: https://www.uspto.gov/trademarks/search
- FTC Advertising and Marketing on the Internet: https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road
- FTC Endorsements, Influencers, and Reviews: https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews
- FTC Mail, Internet, or Telephone Order Merchandise Rule: https://www.ftc.gov/legal-library/browse/rules/mail-internet-or-telephone-order-merchandise-rule
- FTC Negative Option Rule: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- FTC Consumer Reviews and Testimonials Rule: https://www.ftc.gov/legal-library/browse/rules/trade-regulation-rule-use-consumer-reviews-testimonials
- FTC Bringing Dark Patterns to Light: https://www.ftc.gov/reports/bringing-dark-patterns-light
- IRS Digital Assets: https://www.irs.gov/businesses/small-businesses-self-employed/digital-assets
- SEC Framework for Investment Contract Analysis of Digital Assets: https://www.sec.gov/corpfin/framework-investment-contract-analysis-digital-assets
- W3C Web Content Accessibility Guidelines 2.2: https://www.w3.org/TR/WCAG22/
- Shopify Admin GraphQL Product Object: https://shopify.dev/docs/api/admin-graphql/latest/objects/Product
- Shopify Admin GraphQL FulfillmentOrder Object: https://shopify.dev/docs/api/admin-graphql/latest/objects/FulfillmentOrder
- Shopify Admin GraphQL Order Object: https://shopify.dev/docs/api/admin-graphql/latest/objects/Order
- Stripe Checkout: https://docs.stripe.com/payments/checkout
- Stripe Payment Intents API: https://docs.stripe.com/api/payment_intents
- Stripe Refunds API: https://docs.stripe.com/api/refunds
- Stripe Disputes: https://docs.stripe.com/disputes
- Stripe Connect: https://docs.stripe.com/connect
- Stripe Tax: https://docs.stripe.com/tax
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Catalog API: https://developer.squareup.com/reference/square/catalog-api
- Square Inventory API: https://developer.squareup.com/reference/square/inventory-api
- Square Disputes API: https://developer.squareup.com/reference/square/disputes-api
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- GS1 EPCIS and CBV: https://ref.gs1.org/standards/epcis/
- GS1 Digital Link: https://ref.gs1.org/standards/digital-link/
- USPS Returns: https://www.usps.com/business/returns.htm
- CPSC Recalls: https://www.cpsc.gov/Recalls
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/

## Batch 95 - Live events, ticketing, venues, fan meetups, concessions, and event operations workflows

Official and primary sources used for ADA ticket sales, service animals, Title III, Access Board standards, FEMA special events contingency planning, Ready.gov severe weather and power outages, OSHA emergency preparedness/heat/workplace violence/materials handling, NFPA life safety, SBA permits, FTC fee, mail-order, negative-option, advertising, and endorsement guidance, IRS records and 1099-K, FDA Food Code/retail food/allergens, CDC food safety, Stripe, Square, Google Routes, Twilio, NIST, GS1, and PCI contexts.

- ADA Ticket Sales: https://www.ada.gov/resources/ticket-sales/
- ADA Service Animals: https://www.ada.gov/resources/service-animals-2010-requirements/
- FEMA IS-15.b Special Events Contingency Planning: https://training.fema.gov/is/courseoverview.aspx?code=IS-15.b
- Ready.gov Severe Weather: https://www.ready.gov/severe-weather
- FTC COPPA Rule: https://www.ftc.gov/legal-library/browse/rules/childrens-online-privacy-protection-rule-coppa
- U.S. Copyright Office Copyright Basics: https://www.copyright.gov/circs/circ01.pdf
- SBA Apply for Licenses and Permits: https://www.sba.gov/business-guide/launch-your-business/apply-licenses-permits
- ADA Title III: https://www.ada.gov/topics/title-iii/
- U.S. Access Board ADA Standards: https://www.access-board.gov/ada/
- NFPA 101 Life Safety Code: https://www.nfpa.org/codes-and-standards/nfpa-101-standard-development/101
- FEMA Ready Business: https://www.ready.gov/business
- Ready.gov Power Outages: https://www.ready.gov/power-outages
- OSHA Emergency Preparedness and Response: https://www.osha.gov/emergency-preparedness
- OSHA Heat: https://www.osha.gov/heat
- OSHA Workplace Violence: https://www.osha.gov/workplace-violence
- OSHA Materials Handling and Storage: https://www.osha.gov/materials-handling-storage
- FTC Rule on Unfair or Deceptive Fees: https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees
- FTC Mail, Internet, or Telephone Order Merchandise Rule: https://www.ftc.gov/legal-library/browse/rules/mail-internet-or-telephone-order-merchandise-rule
- FTC Negative Option Rule: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- FTC Advertising and Marketing on the Internet: https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road
- FTC Endorsements, Influencers, and Reviews: https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews
- IRS Publication 583: https://www.irs.gov/publications/p583
- IRS Form 1099-K: https://www.irs.gov/businesses/understanding-your-form-1099-k
- FDA Food Code 2022: https://www.fda.gov/food/fda-food-code/food-code-2022
- FDA Retail Food Protection: https://www.fda.gov/food/retail-food-protection
- FDA Food Allergies: https://www.fda.gov/food/food-labeling-nutrition/food-allergies
- CDC Food Safety: https://www.cdc.gov/food-safety/index.html
- Stripe Checkout: https://docs.stripe.com/payments/checkout
- Stripe Payment Intents API: https://docs.stripe.com/api/payment_intents
- Stripe Refunds API: https://docs.stripe.com/api/refunds
- Stripe Disputes: https://docs.stripe.com/disputes
- Stripe Connect: https://docs.stripe.com/connect
- Stripe Tax: https://docs.stripe.com/tax
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Catalog API: https://developer.squareup.com/reference/square/catalog-api
- Square Inventory API: https://developer.squareup.com/reference/square/inventory-api
- Square Disputes API: https://developer.squareup.com/reference/square/disputes-api
- Google Routes API: https://developers.google.com/maps/documentation/routes
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- GS1 EPCIS and CBV: https://ref.gs1.org/standards/epcis/
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/

## Batch 96 - Fitness studios, gyms, memberships, classes, personal training, and wellness events workflows

Official and primary sources used for ODPHP physical activity guidelines, CDC physical activity, hygiene, and healthy swimming, FDA dietary supplements, ADA/Access Board, NFPA, OSHA slips/trips/falls, materials handling, HazCom, emergency preparedness, heat, workplace violence, Ready.gov severe weather, FTC negative-option, fee, health-products, endorsement, review, and COPPA guidance, IRS records and 1099-K, Stripe subscriptions/checkout/refunds/disputes, Square bookings/customers/orders/disputes, Twilio, NIST, PCI, and CPSC recall contexts.

- ODPHP Physical Activity Guidelines for Americans: https://odphp.health.gov/our-work/nutrition-physical-activity/physical-activity-guidelines/current-guidelines
- CDC Physical Activity: https://www.cdc.gov/physical-activity/index.html
- CDC Hygiene Basics: https://www.cdc.gov/hygiene/about/index.html
- CDC Healthy Swimming: https://www.cdc.gov/healthy-swimming/
- FDA Dietary Supplements: https://www.fda.gov/food/dietary-supplements
- ADA Title III: https://www.ada.gov/topics/title-iii/
- U.S. Access Board ADA Standards: https://www.access-board.gov/ada/
- NFPA 101 Life Safety Code: https://www.nfpa.org/codes-and-standards/nfpa-101-standard-development/101
- OSHA Slips, Trips, and Falls: https://www.osha.gov/slips-trips-falls
- OSHA Materials Handling and Storage: https://www.osha.gov/materials-handling-storage
- OSHA Hazard Communication: https://www.osha.gov/hazcom
- OSHA Emergency Preparedness and Response: https://www.osha.gov/emergency-preparedness
- OSHA Heat: https://www.osha.gov/heat
- OSHA Workplace Violence: https://www.osha.gov/workplace-violence
- Ready.gov Severe Weather: https://www.ready.gov/severe-weather
- FTC Negative Option Rule: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- FTC Rule on Unfair or Deceptive Fees: https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees
- FTC Health Products Compliance Guidance: https://www.ftc.gov/business-guidance/resources/health-products-compliance-guidance
- FTC Endorsements, Influencers, and Reviews: https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews
- FTC Consumer Reviews and Testimonials Rule: https://www.ftc.gov/legal-library/browse/rules/trade-regulation-rule-use-consumer-reviews-testimonials
- FTC COPPA Rule: https://www.ftc.gov/legal-library/browse/rules/childrens-online-privacy-protection-rule-coppa
- IRS Publication 583: https://www.irs.gov/publications/p583
- IRS Form 1099-K: https://www.irs.gov/businesses/understanding-your-form-1099-k
- Stripe Subscriptions Overview: https://docs.stripe.com/billing/subscriptions/overview
- Stripe Checkout: https://docs.stripe.com/payments/checkout
- Stripe Refunds API: https://docs.stripe.com/api/refunds
- Stripe Disputes: https://docs.stripe.com/disputes
- Square Bookings API: https://developer.squareup.com/reference/square/bookings-api
- Square Customers API: https://developer.squareup.com/reference/square/customers-api
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Disputes API: https://developer.squareup.com/reference/square/disputes-api
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/
- CPSC Recalls: https://www.cpsc.gov/Recalls

## Batch 97 - Beauty salons, spas, medspas, aesthetics, booking, retail, and treatment workflows

Official and primary sources used for FDA cosmetics, cosmetics law, tattoos/permanent makeup, dermal fillers, laser products, microneedling devices, dietary supplements, FTC health-product, endorsement, review, negative-option, and fee guidance, OSHA bloodborne pathogens, HazCom, PPE, slips/trips/falls, CDC hygiene, hand hygiene, and healthy swimming, ADA/Access Board, Square, Stripe, Twilio, NIST, PCI, and CPSC contexts.

- FDA Cosmetics: https://www.fda.gov/cosmetics
- FDA Dermal Fillers: https://www.fda.gov/medical-devices/aesthetic-cosmetic-devices/dermal-fillers-soft-tissue-fillers
- FDA Laser Products and Instruments: https://www.fda.gov/radiation-emitting-products/home-business-and-entertainment-products/laser-products-and-instruments
- FDA Microneedling Devices: https://www.fda.gov/medical-devices/aesthetic-cosmetic-devices/microneedling-devices
- CDC Hand Hygiene: https://www.cdc.gov/hand-hygiene/
- FDA Cosmetics and U.S. Law: https://www.fda.gov/cosmetics/cosmetics-laws-regulations/cosmetics-us-law
- FDA Tattoos and Permanent Makeup Fact Sheet: https://www.fda.gov/cosmetics/cosmetic-products/tattoos-permanent-makeup-fact-sheet
- FDA Dietary Supplements: https://www.fda.gov/food/dietary-supplements
- FTC Health Products Compliance Guidance: https://www.ftc.gov/business-guidance/resources/health-products-compliance-guidance
- FTC Endorsements, Influencers, and Reviews: https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews
- FTC Consumer Reviews and Testimonials Rule: https://www.ftc.gov/legal-library/browse/rules/trade-regulation-rule-use-consumer-reviews-testimonials
- FTC Negative Option Rule: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- FTC Rule on Unfair or Deceptive Fees: https://www.ftc.gov/legal-library/browse/rules/rule-unfair-or-deceptive-fees
- FTC COPPA Rule: https://www.ftc.gov/legal-library/browse/rules/childrens-online-privacy-protection-rule-coppa
- IRS Publication 583: https://www.irs.gov/publications/p583
- OSHA Bloodborne Pathogens: https://www.osha.gov/bloodborne-pathogens
- OSHA Hazard Communication: https://www.osha.gov/hazcom
- OSHA Personal Protective Equipment: https://www.osha.gov/personal-protective-equipment
- OSHA Slips, Trips, and Falls: https://www.osha.gov/slips-trips-falls
- CDC Hygiene Basics: https://www.cdc.gov/hygiene/about/index.html
- CDC Healthy Swimming: https://www.cdc.gov/healthy-swimming/
- ADA Title III: https://www.ada.gov/topics/title-iii/
- U.S. Access Board ADA Standards: https://www.access-board.gov/ada/
- Square Bookings API: https://developer.squareup.com/reference/square/bookings-api
- Square Customers API: https://developer.squareup.com/reference/square/customers-api
- Square Orders API: https://developer.squareup.com/reference/square/orders-api
- Square Catalog API: https://developer.squareup.com/reference/square/catalog-api
- Square Disputes API: https://developer.squareup.com/reference/square/disputes-api
- Stripe Subscriptions Overview: https://docs.stripe.com/billing/subscriptions/overview
- Stripe Refunds API: https://docs.stripe.com/api/refunds
- Stripe Disputes: https://docs.stripe.com/disputes
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- PCI Security Standards: https://www.pcisecuritystandards.org/standards/
- CPSC Recalls: https://www.cpsc.gov/Recalls

## Batch 98 - Home health, elder care, caregiving, care coordination, and patient-family support workflows

Official and primary sources used for Medicare home health coverage, HHS HIPAA privacy/security/right-of-access, ACL caregiver support and elder justice, CDC STEADI, older adult falls, medication safety, food safety, and hygiene, MedlinePlus home care services, OSHA home healthcare, bloodborne pathogens, and workplace violence, AHRQ care coordination and patient/family engagement, CMS advance care planning, SAMHSA/FCC 988, Twilio, Google Routes, NIST, Stripe, and Square contexts.

- Medicare Home Health Services Coverage: https://www.medicare.gov/coverage/home-health-services
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- HHS HIPAA Right of Access: https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/access/index.html
- ACL National Family Caregiver Support Program: https://acl.gov/programs/support-caregivers/national-family-caregiver-support-program
- ACL Elder Justice: https://acl.gov/programs/elder-justice
- CDC STEADI Older Adult Fall Prevention: https://www.cdc.gov/steadi/
- CDC Older Adult Falls: https://www.cdc.gov/falls/
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- MedlinePlus Home Care Services: https://medlineplus.gov/homecareservices.html
- OSHA Home Healthcare: https://www.osha.gov/home-healthcare
- OSHA Bloodborne Pathogens: https://www.osha.gov/bloodborne-pathogens
- OSHA Workplace Violence: https://www.osha.gov/workplace-violence
- AHRQ Care Coordination: https://www.ahrq.gov/ncepcr/care/coordination.html
- AHRQ Patient and Family Engagement: https://www.ahrq.gov/patient-safety/patients-families/engagingfamilies/index.html
- CMS Advance Care Planning: https://www.cms.gov/medicare/coverage/advance-care-planning
- SAMHSA 988 Suicide & Crisis Lifeline: https://www.samhsa.gov/find-help/988
- FCC 988 Suicide & Crisis Lifeline: https://www.fcc.gov/988-suicide-and-crisis-lifeline
- CDC Food Safety: https://www.cdc.gov/food-safety/index.html
- CDC Hygiene Basics: https://www.cdc.gov/hygiene/about/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- Google Routes API: https://developers.google.com/maps/documentation/routes
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Stripe Refunds API: https://docs.stripe.com/api/refunds
- Square Orders API: https://developer.squareup.com/reference/square/orders-api

## Batch 99 - Mental health, therapy, coaching, peer support, crisis routing, and behavioral-care workflows

Official and primary sources used for SAMHSA 988, National Helpline, FindTreatment.gov, co-occurring disorders, confidentiality regulations, crisis-care guidelines, HHS HIPAA behavioral-health, privacy, security, and right-of-access, Medicare outpatient mental health and telehealth, NIMH psychotherapies and suicide prevention, CDC mental health, FTC health claims, endorsements, and negative-option contexts, Twilio, NIST, Stripe, and Square contexts.

- SAMHSA 988 Suicide & Crisis Lifeline: https://www.samhsa.gov/find-help/988
- FCC 988 Suicide & Crisis Lifeline: https://www.fcc.gov/988-suicide-and-crisis-lifeline
- SAMHSA National Helpline: https://www.samhsa.gov/find-help/national-helpline
- FindTreatment.gov: https://www.findtreatment.gov/
- SAMHSA Co-Occurring Disorders: https://www.samhsa.gov/find-help/disorders
- SAMHSA Confidentiality Regulations 42 CFR Part 2: https://www.samhsa.gov/about-us/who-we-are/laws-regulations/confidentiality-regulations-faqs
- SAMHSA National Guidelines for Behavioral Health Crisis Care: https://www.samhsa.gov/resource/dbhis/national-guidelines-behavioral-health-crisis-care
- HHS HIPAA Behavioral Health Special Topic: https://www.hhs.gov/hipaa/for-professionals/special-topics/mental-health/index.html
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- HHS HIPAA Right of Access: https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/access/index.html
- Medicare Outpatient Mental Health Coverage: https://www.medicare.gov/coverage/mental-health-care-outpatient
- Medicare Telehealth Coverage: https://www.medicare.gov/coverage/telehealth
- NIMH Psychotherapies: https://www.nimh.nih.gov/health/topics/psychotherapies
- NIMH Suicide Prevention: https://www.nimh.nih.gov/health/topics/suicide-prevention
- CDC Mental Health: https://www.cdc.gov/mental-health/
- FTC Health Products Compliance Guidance: https://www.ftc.gov/business-guidance/resources/health-products-compliance-guidance
- FTC Endorsements, Influencers, and Reviews: https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews
- FTC Negative Option Rule: https://www.ftc.gov/legal-library/browse/rules/negative-option-rule
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Stripe Refunds API: https://docs.stripe.com/api/refunds
- Square Orders API: https://developer.squareup.com/reference/square/orders-api

## Batch 100 - Community social services, shelters, benefits navigation, case management, and resource referral workflows

Official and primary sources used for USA.gov benefits, food assistance, housing help, and utility assistance, Benefits.gov benefit screening, HUD CoC/HMIS/ESG, USDA SNAP/WIC/TEFAP, Medicaid, SSA SSI/disability, VA homeless veteran programs, FEMA individual assistance, IRS VITA/TCE, ACF TANF/FVPSA, SAMHSA 988, 211, HHS HIPAA privacy, NIST privacy, and Twilio messaging contexts.

- USA.gov Benefits: https://www.usa.gov/benefits
- Benefits.gov Benefit Finder: https://www.benefits.gov/benefit-finder
- USA.gov Food Assistance: https://www.usa.gov/food-help
- USA.gov Housing Help: https://www.usa.gov/housing-help
- USA.gov Help With Utility Bills: https://www.usa.gov/help-with-utility-bills
- HUD Continuum of Care Program: https://www.hud.gov/program_offices/comm_planning/coc
- HUD Homeless Management Information Systems: https://www.hud.gov/program_offices/comm_planning/hmis
- HUD Emergency Solutions Grants Program: https://www.hud.gov/program_offices/comm_planning/esg
- USDA Supplemental Nutrition Assistance Program: https://www.fns.usda.gov/snap/supplemental-nutrition-assistance-program
- USDA WIC: https://www.fns.usda.gov/wic
- USDA Emergency Food Assistance Program: https://www.fns.usda.gov/tefap/emergency-food-assistance-program
- Medicaid.gov Medicaid: https://www.medicaid.gov/medicaid/index.html
- SSA Supplemental Security Income: https://www.ssa.gov/ssi/
- SSA Disability Benefits: https://www.ssa.gov/disability/
- VA Homeless Veterans: https://www.va.gov/homeless/
- FEMA Individual Assistance: https://www.fema.gov/assistance/individual
- IRS Free Tax Return Preparation: https://www.irs.gov/individuals/free-tax-return-preparation-for-qualifying-taxpayers
- ACF Temporary Assistance for Needy Families: https://www.acf.hhs.gov/ofa/programs/temporary-assistance-needy-families-tanf
- ACF Family Violence Prevention and Services Act: https://www.acf.hhs.gov/ofvps/programs/fvpsa
- SAMHSA 988 Suicide & Crisis Lifeline: https://www.samhsa.gov/find-help/988
- 211: https://www.211.org/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 101 - Public health outreach, immunization, screening, community clinics, and prevention workflows

Official and primary sources used for CDC vaccines, immunization schedules, vaccine information statements, vaccine storage/handling, Vaccines.gov, CDC cancer screening, blood pressure, diabetes prevention, HIV/STI testing, tobacco cessation, lead prevention, falls, overdose prevention, health literacy, community health workers, HRSA health centers, sliding-fee, 340B, HHS civil rights and HIPAA privacy, NIST privacy, and Twilio messaging contexts.

- CDC Vaccines and Immunizations: https://www.cdc.gov/vaccines/
- CDC Immunization Schedules: https://www.cdc.gov/vaccines/hcp/imz-schedules/index.html
- CDC Vaccine Information Statements: https://www.cdc.gov/vaccines/hcp/current-vis/index.html
- CDC Vaccine Storage and Handling Toolkit: https://www.cdc.gov/vaccines/hcp/admin/storage/toolkit/index.html
- Vaccines.gov: https://www.vaccines.gov/
- CDC Cancer Screening: https://www.cdc.gov/cancer/screening/
- CDC High Blood Pressure: https://www.cdc.gov/high-blood-pressure/
- CDC National Diabetes Prevention Program: https://www.cdc.gov/diabetes-prevention/
- CDC HIV Testing: https://www.cdc.gov/hiv/testing/index.html
- CDC STI Testing: https://www.cdc.gov/sti/testing/index.html
- CDC Quit Smoking: https://www.cdc.gov/tobacco/campaign/tips/quit-smoking/index.html
- CDC Lead Prevention: https://www.cdc.gov/lead-prevention/
- CDC Older Adult Falls: https://www.cdc.gov/falls/
- CDC Overdose Prevention: https://www.cdc.gov/overdose-prevention/
- CDC Health Literacy: https://www.cdc.gov/health-literacy/
- CDC Community Health Workers: https://www.cdc.gov/chronic-disease/php/community-health-workers/index.html
- HRSA Find a Health Center: https://findahealthcenter.hrsa.gov/
- HRSA Health Center Program: https://bphc.hrsa.gov/about-health-centers/health-center-program
- HRSA Sliding Fee Discount Program: https://bphc.hrsa.gov/compliance/site-visits/site-visit-protocol/sliding-fee-discount-program
- HRSA 340B Drug Pricing Program: https://www.hrsa.gov/opa
- HHS Civil Rights for Individuals: https://www.hhs.gov/civil-rights/for-individuals/index.html
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 102 - Pharmacy, medication access, prescriptions, prior authorization, and adherence workflows

Official sources used for FDA drugs, Drugs@FDA, NDC, Medication Guides, shortages, disposal, MedWatch, compounding, DailyMed labels, RxNorm, MedlinePlus drug information, DEA take-back and scheduling, CDC medication safety and overdose prevention, Medicare Part D and Extra Help, Medicaid prescription drugs, HealthCare.gov prior authorization and appeals, HRSA 340B, HHS HIPAA privacy/security, NIST privacy, and Twilio messaging contexts.

- FDA Drugs: https://www.fda.gov/drugs
- Drugs@FDA: https://www.accessdata.fda.gov/scripts/cder/daf/
- FDA National Drug Code Directory: https://www.accessdata.fda.gov/scripts/cder/ndc/index.cfm
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA Drug Shortages: https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages
- FDA Disposal of Unused Medicines: https://www.fda.gov/drugs/safe-disposal-medicines/disposal-unused-medicines-what-you-should-know
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Human Drug Compounding: https://www.fda.gov/drugs/human-drug-compounding
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DEA Take Back Day: https://www.dea.gov/takebackday
- DEA Drug Scheduling: https://www.dea.gov/drug-information/drug-scheduling
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- CDC Overdose Prevention: https://www.cdc.gov/overdose-prevention/
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- Medicare Help With Drug Costs: https://www.medicare.gov/basics/costs/help/drug-costs
- Medicaid Prescription Drugs: https://www.medicaid.gov/medicaid/prescription-drugs
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal an Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- HRSA 340B Drug Pricing Program: https://www.hrsa.gov/opa
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 103 - Laboratory diagnostics, imaging, clinical orders, results, referrals, and care operations workflows

Official and primary sources used for CMS CLIA, Medicare clinical laboratory and diagnostic non-laboratory coverage, MedlinePlus lab tests, CDC lab quality, LOINC, HL7 FHIR, ONC information blocking and USCDI, FDA medical imaging and MRI safety, ACR appropriateness criteria, RadiologyInfo contrast/radiation safety, HealthCare.gov referral and prior authorization, HHS HIPAA privacy/security/right-of-access, OSHA bloodborne pathogens, NIST privacy, and Twilio messaging contexts.

- CMS Clinical Laboratory Improvement Amendments: https://www.cms.gov/medicare/quality/clinical-laboratory-improvement-amendments
- Medicare Clinical Laboratory Tests: https://www.medicare.gov/coverage/clinical-laboratory-tests
- MedlinePlus Medical Tests: https://medlineplus.gov/lab-tests/
- CDC Laboratory Quality: https://www.cdc.gov/lab-quality/
- LOINC: https://loinc.org/
- HL7 FHIR: https://hl7.org/fhir/
- ONC Information Blocking: https://healthit.gov/information-blocking/
- ONC USCDI: https://healthit.gov/test-method/united-states-core-data-for-interoperability-uscdi/
- Medicare Diagnostic Non-Laboratory Tests: https://www.medicare.gov/coverage/diagnostic-non-laboratory-tests
- FDA Medical Imaging: https://www.fda.gov/radiation-emitting-products/medical-imaging
- FDA MRI Safety: https://www.fda.gov/radiation-emitting-products/mri-magnetic-resonance-imaging/mri-safety
- ACR Appropriateness Criteria: https://www.acr.org/Clinical-Resources/ACR-Appropriateness-Criteria
- RadiologyInfo Contrast Materials: https://www.radiologyinfo.org/en/info/safety-contrast
- RadiologyInfo Radiation Dose: https://www.radiologyinfo.org/en/info/safety-xray
- HealthCare.gov Referral: https://www.healthcare.gov/glossary/referral/
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- HHS HIPAA Right of Access: https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/access/index.html
- OSHA Bloodborne Pathogens: https://www.osha.gov/bloodborne-pathogens
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 104 - Dental, oral health, orthodontics, benefits, treatment plans, and recall workflows

Official and primary sources used for CDC oral health, sealants, community water fluoridation, oral cancer, dental infection control, tobacco cessation, health literacy, NIDCR tooth decay/gum disease/finding care, FDA dental amalgam/devices, MedlinePlus orthodontia/dental health, Medicaid/Medicare/Marketplace dental coverage, OSHA dentistry and bloodborne pathogens, HHS HIPAA privacy/security, NIST privacy, and Twilio messaging compliance contexts.

- CDC Oral Health: https://www.cdc.gov/oral-health/
- CDC Dental Sealants: https://www.cdc.gov/oral-health/prevention/about-dental-sealants.html
- CDC Community Water Fluoridation: https://www.cdc.gov/fluoridation/
- CDC Oral Cancer: https://www.cdc.gov/oral-health/about/about-oral-cancer.html
- CDC Dental Infection Prevention and Control: https://www.cdc.gov/dental-infection-control/hcp/index.html
- CDC Quit Smoking: https://www.cdc.gov/tobacco/campaign/tips/quit-smoking/
- CDC Health Literacy: https://www.cdc.gov/health-literacy/
- NIDCR Tooth Decay: https://www.nidcr.nih.gov/health-info/tooth-decay
- NIDCR Gum Disease: https://www.nidcr.nih.gov/health-info/gum-disease
- NIDCR Finding Dental Care: https://www.nidcr.nih.gov/health-info/finding-dental-care
- FDA Dental Amalgam Fillings: https://www.fda.gov/medical-devices/dental-devices/dental-amalgam-fillings
- FDA Dental Devices: https://www.fda.gov/medical-devices/products-and-medical-procedures/dental-devices
- MedlinePlus Orthodontia: https://medlineplus.gov/orthodontia.html
- MedlinePlus Dental Health: https://medlineplus.gov/dentalhealth.html
- Medicaid Dental Care: https://www.medicaid.gov/medicaid/benefits/dental-care
- Medicare Dental Services: https://www.medicare.gov/coverage/dental-services
- HealthCare.gov Dental Coverage: https://www.healthcare.gov/coverage/dental-coverage/
- OSHA Dentistry: https://www.osha.gov/dentistry
- OSHA Bloodborne Pathogens: https://www.osha.gov/bloodborne-pathogens
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 105 - Vision, optometry, ophthalmology, eye exams, eyewear, benefits, and recall workflows

Official and primary sources used for CDC vision health, NEI dilated eye exams and eye conditions, FDA contact lenses, FTC eyeglass/contact lens rules, MedlinePlus eye care/diseases/injuries, Medicaid EPSDT, Medicare eye exams/glaucoma tests, HealthCare.gov and CMS essential health benefits, OSHA eye/face protection, HHS HIPAA privacy/security, NIST privacy, Twilio messaging, and HL7 FHIR contexts.

- CDC Vision Health: https://www.cdc.gov/vision-health/
- NEI Get A Dilated Eye Exam: https://www.nei.nih.gov/eye-health-information/healthy-vision/finding-eye-doctor/get-dilated-eye-exam
- NEI Diabetic Retinopathy: https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/diabetic-retinopathy
- NEI Glaucoma: https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/glaucoma
- NEI Cataracts: https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/cataracts
- NEI Age-Related Macular Degeneration: https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/age-related-macular-degeneration
- NEI Low Vision: https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/low-vision
- NEI Children's Vision: https://www.nei.nih.gov/eye-health-information/healthy-vision/childrens-vision
- FDA Contact Lenses: https://www.fda.gov/medical-devices/consumer-products/contact-lenses
- FTC Complying With The Eyeglass Rule: https://www.ftc.gov/business-guidance/resources/complying-eyeglass-rule
- FTC Contact Lens Rule: https://www.ftc.gov/business-guidance/resources/contact-lens-rule-guide-prescribers-sellers
- MedlinePlus Eye Care: https://medlineplus.gov/eyecare.html
- MedlinePlus Eye Diseases: https://medlineplus.gov/eyediseases.html
- MedlinePlus Eye Injuries: https://medlineplus.gov/eyeinjuries.html
- Medicaid EPSDT: https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html
- Medicare Eye Exams: https://www.medicare.gov/coverage/eye-exams
- Medicare Glaucoma Tests: https://www.medicare.gov/coverage/glaucoma-tests
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- OSHA Eye And Face Protection: https://www.osha.gov/eye-face-protection
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- HL7 FHIR: https://hl7.org/fhir/

## Batch 106 - Audiology, hearing aids, ENT referrals, hearing benefits, and recall workflows

Official and primary sources used for NIDCD hearing aids, assistive devices, age-related hearing loss, noise-induced hearing loss, tinnitus, ear infections, sudden deafness, cochlear implants, and balance disorders; FDA hearing aids, OTC hearing aids, and cochlear implants; CDC hearing loss in children and NIOSH noise; OSHA noise; MedlinePlus hearing disorders, hearing aids, dizziness/vertigo; Medicare hearing aids and hearing/balance exams; Medicaid EPSDT; HealthCare.gov essential health benefits; HHS HIPAA; and Twilio messaging contexts.

- NIDCD Hearing Aids: https://www.nidcd.nih.gov/health/hearing-aids
- NIDCD Assistive Devices: https://www.nidcd.nih.gov/health/assistive-devices-people-hearing-voice-speech-or-language-disorders
- NIDCD Age-Related Hearing Loss: https://www.nidcd.nih.gov/health/age-related-hearing-loss
- NIDCD Noise-Induced Hearing Loss: https://www.nidcd.nih.gov/health/noise-induced-hearing-loss
- NIDCD Tinnitus: https://www.nidcd.nih.gov/health/tinnitus
- NIDCD Ear Infections In Children: https://www.nidcd.nih.gov/health/ear-infections-children
- NIDCD Sudden Deafness: https://www.nidcd.nih.gov/health/sudden-deafness
- NIDCD Cochlear Implants: https://www.nidcd.nih.gov/health/cochlear-implants
- NIDCD Balance Disorders: https://www.nidcd.nih.gov/health/balance-disorders
- FDA Hearing Aids: https://www.fda.gov/medical-devices/consumer-products/hearing-aids
- FDA OTC Hearing Aids: https://www.fda.gov/medical-devices/consumer-products/otc-hearing-aids-what-you-should-know
- FDA Cochlear Implants: https://www.fda.gov/medical-devices/implants-and-prosthetics/cochlear-implants
- CDC Hearing Loss In Children: https://www.cdc.gov/hearing-loss-children/
- CDC NIOSH Noise And Hearing Loss Prevention: https://www.cdc.gov/niosh/noise/
- OSHA Occupational Noise Exposure: https://www.osha.gov/noise
- MedlinePlus Hearing Disorders And Deafness: https://medlineplus.gov/hearingdisordersanddeafness.html
- MedlinePlus Hearing Aids: https://medlineplus.gov/hearingaids.html
- MedlinePlus Dizziness And Vertigo: https://medlineplus.gov/dizzinessandvertigo.html
- Medicare Hearing Aids: https://www.medicare.gov/coverage/hearing-aids
- Medicare Hearing And Balance Exams: https://www.medicare.gov/coverage/hearing-balance-exams
- Medicaid EPSDT: https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 107 - Durable medical equipment, prosthetics, orthotics, mobility aids, benefits, repair, and recall workflows

Official and primary sources used for Medicare DME, wheelchairs/scooters, walkers, canes, hospital beds, CPAP, prosthetic devices, therapeutic shoes/inserts; Medicaid EPSDT; HealthCare.gov essential health benefits; FDA medical device recalls and medical devices; MedlinePlus mobility aids, assistive devices, artificial limbs, and sleep apnea; HHS HIPAA privacy/security; NIST privacy; and Twilio messaging contexts.

- Medicare Durable Medical Equipment Coverage: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- Medicare Wheelchairs And Scooters: https://www.medicare.gov/coverage/wheelchairs-scooters
- Medicare Walkers: https://www.medicare.gov/coverage/walkers
- Medicare Canes: https://www.medicare.gov/coverage/canes
- Medicare Hospital Beds: https://www.medicare.gov/coverage/hospital-beds
- Medicare CPAP Coverage: https://www.medicare.gov/coverage/continuous-positive-airway-pressure-cpap-therapy
- Medicare Prosthetic Devices: https://www.medicare.gov/coverage/prosthetic-devices
- Medicare Therapeutic Shoes And Inserts: https://www.medicare.gov/coverage/therapeutic-shoes-inserts
- Medicaid EPSDT: https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- FDA Medical Devices: https://www.fda.gov/medical-devices
- MedlinePlus Mobility Aids: https://medlineplus.gov/mobilityaids.html
- MedlinePlus Assistive Devices: https://medlineplus.gov/assistivedevices.html
- MedlinePlus Artificial Limbs: https://medlineplus.gov/artificiallimbs.html
- MedlinePlus Sleep Apnea: https://medlineplus.gov/sleepapnea.html
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 108 - Home infusion, oxygen, respiratory therapy, sleep therapy, supplies, benefits, and recall workflows

Official and primary sources used for CMS/Medicare home infusion, Medicare oxygen, CPAP, nebulizers, ventilators, DME, Medicaid EPSDT, HealthCare.gov essential health benefits, FDA home-use devices and medical-device recalls, CDC COPD/asthma, MedlinePlus oxygen therapy, sleep apnea, tracheostomy, COPD, asthma, HHS HIPAA privacy/security, NIST privacy, and Twilio messaging contexts.

- CMS Home Infusion Therapy Services: https://www.cms.gov/medicare/payment/fee-for-service-providers/home-infusion-therapy
- Medicare Home Infusion Therapy Services And Supplies: https://www.medicare.gov/coverage/home-infusion-therapy-services-supplies
- Medicare Oxygen Equipment And Supplies: https://www.medicare.gov/coverage/oxygen-equipment-accessories-supplies
- Medicare CPAP Coverage: https://www.medicare.gov/coverage/continuous-positive-airway-pressure-cpap-therapy
- Medicare Nebulizers And Nebulizer Medications: https://www.medicare.gov/coverage/nebulizers-nebulizer-medications
- Medicare Ventilators: https://www.medicare.gov/coverage/ventilators
- Medicare Durable Medical Equipment Coverage: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- Medicaid EPSDT: https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- FDA Home Use Devices: https://www.fda.gov/medical-devices/home-use-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- FDA Medical Devices: https://www.fda.gov/medical-devices
- CDC COPD: https://www.cdc.gov/copd/
- CDC Asthma: https://www.cdc.gov/asthma/
- MedlinePlus Oxygen Therapy: https://medlineplus.gov/oxygentherapy.html
- MedlinePlus Sleep Apnea: https://medlineplus.gov/sleepapnea.html
- MedlinePlus Tracheostomy: https://medlineplus.gov/tracheostomy.html
- MedlinePlus COPD: https://medlineplus.gov/copd.html
- MedlinePlus Asthma: https://medlineplus.gov/asthma.html
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 109 - Wound care, ostomy, incontinence, skin integrity, supplies, benefits, and recall workflows

Official and primary sources used for Medicare surgical dressing services, ostomy supplies, home health, commode chairs, DME, Medicaid EPSDT, HealthCare.gov essential health benefits, FDA medical device recalls/devices, MedlinePlus pressure sores, wounds, diabetic foot, ostomy, urinary incontinence, skin conditions, CDC diabetes, HHS HIPAA privacy/security, NIST privacy, and Twilio messaging contexts.

- Medicare Surgical Dressing Services: https://www.medicare.gov/coverage/surgical-dressing-services
- Medicare Ostomy Supplies: https://www.medicare.gov/coverage/ostomy-supplies
- Medicare Home Health Services: https://www.medicare.gov/coverage/home-health-services
- Medicare Commode Chairs: https://www.medicare.gov/coverage/commode-chairs
- Medicare Durable Medical Equipment Coverage: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- Medicaid EPSDT: https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- FDA Medical Devices: https://www.fda.gov/medical-devices
- MedlinePlus Pressure Sores: https://medlineplus.gov/pressuresores.html
- MedlinePlus Wounds And Injuries: https://medlineplus.gov/woundsandinjuries.html
- MedlinePlus Diabetic Foot: https://medlineplus.gov/diabeticfoot.html
- MedlinePlus Ostomy: https://medlineplus.gov/ostomy.html
- MedlinePlus Urinary Incontinence: https://medlineplus.gov/urinaryincontinence.html
- MedlinePlus Skin Conditions: https://medlineplus.gov/skinconditions.html
- CDC Diabetes: https://www.cdc.gov/diabetes/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 110 - Rehabilitation therapy, physical therapy, occupational therapy, speech therapy, benefits, authorization, and recall workflows

Official and primary sources used for Medicare PT/OT/speech-language pathology/home health/DME, Medicaid EPSDT, HealthCare.gov EHB and prior authorization, CDC STEADI, MedlinePlus falls, rehabilitation, physical therapy, speech/communication, swallowing, aphasia, voice disorders, stroke, FDA medical devices/recalls, HHS HIPAA privacy/security, NIST privacy, and Twilio messaging contexts.

- Medicare Physical Therapy Services: https://www.medicare.gov/coverage/physical-therapy-services
- Medicare Occupational Therapy Services: https://www.medicare.gov/coverage/occupational-therapy-services
- Medicare Speech-Language Pathology Services: https://www.medicare.gov/coverage/speech-language-pathology-services
- Medicare Home Health Services: https://www.medicare.gov/coverage/home-health-services
- Medicare Durable Medical Equipment Coverage: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- Medicaid EPSDT: https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CDC STEADI: https://www.cdc.gov/steadi/
- MedlinePlus Falls: https://medlineplus.gov/falls.html
- MedlinePlus Rehabilitation: https://medlineplus.gov/rehabilitation.html
- MedlinePlus Physical Therapy: https://medlineplus.gov/physicaltherapy.html
- MedlinePlus Speech And Communication Disorders: https://medlineplus.gov/speechandcommunicationdisorders.html
- MedlinePlus Swallowing Disorders: https://medlineplus.gov/swallowingdisorders.html
- MedlinePlus Aphasia: https://medlineplus.gov/aphasia.html
- MedlinePlus Voice Disorders: https://medlineplus.gov/voicedisorders.html
- MedlinePlus Stroke: https://medlineplus.gov/stroke.html
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 111 - Behavioral health medication management, psychiatry, therapy, crisis follow-up, benefits, authorization, and recall workflows

Official and primary sources used for 988/SAMHSA, NIMH medication/psychotherapy/suicide-prevention/depression/bipolar, MedlinePlus mental-health/drug-reaction/substance-use, Medicare outpatient mental-health, HHS parity help, HealthCare.gov prior authorization, Medicaid EPSDT, HHS HIPAA, NIST privacy, Twilio messaging, FDA drug safety/medication guides/device recalls, and DEA controlled-substance contexts.

- 988 Suicide & Crisis Lifeline: https://988lifeline.org/
- SAMHSA Find Help: https://www.samhsa.gov/find-help
- SAMHSA National Helpline: https://www.samhsa.gov/find-help/national-helpline
- SAMHSA 42 CFR Part 2 Confidentiality FAQs: https://www.samhsa.gov/about-us/who-we-are/laws-regulations/confidentiality-regulations-faqs
- NIMH Mental Health Medications: https://www.nimh.nih.gov/health/topics/mental-health-medications
- NIMH Psychotherapies: https://www.nimh.nih.gov/health/topics/psychotherapies
- NIMH Suicide Prevention: https://www.nimh.nih.gov/health/topics/suicide-prevention
- NIMH Depression: https://www.nimh.nih.gov/health/topics/depression
- NIMH Bipolar Disorder: https://www.nimh.nih.gov/health/topics/bipolar-disorder
- MedlinePlus Mental Health: https://medlineplus.gov/mentalhealth.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- MedlinePlus Substance Use Disorder: https://medlineplus.gov/substanceusedisorder.html
- Medicare Outpatient Mental Health Care: https://www.medicare.gov/coverage/mental-health-care-outpatient
- HHS Mental Health And Substance Use Insurance Help: https://www.hhs.gov/programs/health-insurance/mental-health-substance-use-insurance-help/index.html
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- Medicaid EPSDT: https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- FDA Drug Safety Communications: https://www.fda.gov/drugs/drug-safety-and-availability/drug-safety-communications
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- DEA Controlled Substances Act: https://www.dea.gov/drug-information/csa

## Batch 112 - Pharmacy clinical services, immunizations, medication synchronization, adherence, benefits, authorization, and recall workflows

Official and primary sources used for CDC immunization schedules, VIS, vaccine storage/handling, VFC, VAERS, FDA REMS, drug recalls, shortage, medication guide, MedWatch, DailyMed, RxNorm, MedlinePlus drug information, CDC medication safety, Medicare Part D and Extra Help, Medicaid prescription drugs, HealthCare.gov prior authorization and appeals, HHS HIPAA, NIST privacy, and Twilio messaging contexts.

- CDC Immunization Schedules: https://www.cdc.gov/vaccines/hcp/imz-schedules/index.html
- CDC Current Vaccine Information Statements: https://www.cdc.gov/vaccines/hcp/current-vis/index.html
- CDC Vaccine Storage And Handling Toolkit: https://www.cdc.gov/vaccines/hcp/admin/storage/toolkit/storage-handling-toolkit.pdf
- CDC Vaccines For Children Program: https://www.cdc.gov/vaccines-for-children/
- VAERS: https://vaers.hhs.gov/
- FDA Risk Evaluation And Mitigation Strategies: https://www.accessdata.fda.gov/scripts/cder/rems/index.cfm
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Drug Shortages: https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- Medicare Help With Drug Costs: https://www.medicare.gov/basics/costs/help/drug-costs
- Medicaid Prescription Drugs: https://www.medicaid.gov/medicaid/prescription-drugs
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 113 - Specialty pharmacy, infusion pharmacy, pharmacogenomics, home delivery, cold chain, benefits, authorization, and recall workflows

Official and primary sources used for CMS home infusion therapy, FDA precision medicine, pharmacogenomic biomarkers, DSCSA, biologics, compounding, REMS, drug shortages, MedWatch, recalls, Medication Guides, DailyMed, RxNorm, Medicare Part D and Extra Help, Medicaid prescription drugs, HealthCare.gov prior authorization and appeals, CDC vaccine storage/handling, HHS HIPAA, NIST privacy, and Twilio messaging contexts.

- CMS Home Infusion Therapy Services: https://www.cms.gov/medicare/payment/fee-for-service-providers/home-infusion-therapy
- FDA Precision Medicine: https://www.fda.gov/medical-devices/in-vitro-diagnostics/precision-medicine
- FDA Table Of Pharmacogenomic Biomarkers In Drug Labeling: https://www.fda.gov/drugs/science-and-research-drugs/table-pharmacogenomic-biomarkers-drug-labeling
- MedlinePlus Genetic Testing: https://medlineplus.gov/genetictesting.html
- FDA Drug Supply Chain Security Act: https://www.fda.gov/drugs/drug-supply-chain-security-act-dscsa/drug-supply-chain-security-act-law-and-policies
- FDA Vaccines, Blood And Biologics: https://www.fda.gov/vaccines-blood-biologics
- FDA Human Drug Compounding: https://www.fda.gov/drugs/human-drug-compounding
- FDA Risk Evaluation And Mitigation Strategies: https://www.accessdata.fda.gov/scripts/cder/rems/index.cfm
- FDA Drug Shortages: https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- Medicare Help With Drug Costs: https://www.medicare.gov/basics/costs/help/drug-costs
- Medicaid Prescription Drugs: https://www.medicaid.gov/medicaid/prescription-drugs
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- CDC Vaccine Storage And Handling Toolkit: https://www.cdc.gov/vaccines/hcp/admin/storage/toolkit/storage-handling-toolkit.pdf
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 114 - Long-term care pharmacy, hospice pharmacy, correctional pharmacy, medication administration, dispensing, benefits, authorization, and recall workflows

Official and primary sources used for CMS nursing homes, Medicare SNF and hospice care, CMS hospice, Medicaid LTSS, BOP health care, DEA controlled substances, FDA DSCSA, FDA recalls and MedWatch, DailyMed, RxNorm, CDC medication safety, Medicare Part D/Extra Help, Medicaid prescription drugs, HealthCare.gov prior authorization and appeals, HHS HIPAA, NIST privacy, and Twilio messaging contexts.

- CMS Nursing Homes: https://www.cms.gov/medicare/health-safety-standards/quality-safety-oversight-general-information/nursing-homes
- Medicare Skilled Nursing Facility Care: https://www.medicare.gov/coverage/skilled-nursing-facility-care
- Medicare Hospice Care: https://www.medicare.gov/coverage/hospice-care
- CMS Hospice: https://www.cms.gov/medicare/payment/fee-for-service-providers/hospice
- Medicaid Long-Term Services And Supports: https://www.medicaid.gov/medicaid/long-term-services-supports
- Federal Bureau Of Prisons Health Care: https://www.bop.gov/inmates/custody_and_care/health_care.jsp
- DEA Controlled Substances Act: https://www.dea.gov/drug-information/csa
- FDA Drug Supply Chain Security Act: https://www.fda.gov/drugs/drug-supply-chain-security-act-dscsa/drug-supply-chain-security-act-law-and-policies
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- Medicare Help With Drug Costs: https://www.medicare.gov/basics/costs/help/drug-costs
- Medicaid Prescription Drugs: https://www.medicaid.gov/medicaid/prescription-drugs
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 115 - Hospital pharmacy, emergency department pharmacy, perioperative pharmacy, medication reconciliation, dispensing, benefits, authorization, and recall workflows

Official and primary sources used for AHRQ medication reconciliation, CDC hospital antibiotic stewardship, sepsis, overdose prevention and medication safety, CMS EMTALA, Medicare inpatient/outpatient/surgery/ASC/Part D/Extra Help, Medicaid prescription drugs, HealthCare.gov prior authorization and appeals, FDA shortages, recalls, MedWatch, Medication Guides, DailyMed, RxNorm, DEA controlled substances, HHS HIPAA, NIST privacy, and Twilio messaging contexts.

- AHRQ Medication Reconciliation: https://psnet.ahrq.gov/primer/medication-reconciliation
- CDC Core Elements Of Hospital Antibiotic Stewardship Programs: https://www.cdc.gov/antibiotic-use/hcp/core-elements/hospital.html
- CDC Sepsis Clinical Care: https://www.cdc.gov/sepsis/hcp/clinical-care/index.html
- CDC Overdose Prevention: https://www.cdc.gov/overdose-prevention/
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- CMS Emergency Medical Treatment And Labor Act: https://www.cms.gov/medicare/regulations-guidance/legislation/emergency-medical-treatment-labor-act
- Medicare Inpatient Hospital Care: https://www.medicare.gov/coverage/inpatient-hospital-care
- Medicare Outpatient Hospital Services: https://www.medicare.gov/coverage/outpatient-hospital-services
- Medicare Surgery Coverage: https://www.medicare.gov/coverage/surgery
- Medicare Ambulatory Surgical Centers: https://www.medicare.gov/coverage/ambulatory-surgical-centers
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- Medicare Help With Drug Costs: https://www.medicare.gov/basics/costs/help/drug-costs
- Medicaid Prescription Drugs: https://www.medicaid.gov/medicaid/prescription-drugs
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- FDA Drug Shortages: https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- DEA Controlled Substances Act: https://www.dea.gov/drug-information/csa
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 116 - Ambulatory clinic pharmacy, primary care medication management, transitions of care, remote monitoring, benefits, authorization, and recall workflows

Official and primary sources used for AHRQ medication reconciliation and RED toolkit, CDC outpatient antibiotic stewardship, medication safety and immunization schedules, FDA digital health, recalls, MedWatch and Medication Guides, DailyMed, RxNorm, Medicare chronic care management, telehealth, Part D and Extra Help, Medicaid prescription drugs, HealthCare.gov prior authorization and appeals, DEA controlled substances, HHS HIPAA, NIST privacy, and Twilio messaging contexts.

- AHRQ Medication Reconciliation: https://psnet.ahrq.gov/primer/medication-reconciliation
- AHRQ Re-Engineered Discharge Toolkit: https://www.ahrq.gov/patient-safety/settings/hospital/red/toolkit/index.html
- CDC Core Elements Of Outpatient Antibiotic Stewardship: https://www.cdc.gov/antibiotic-use/hcp/core-elements/outpatient-antibiotic-stewardship.html
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- CDC Immunization Schedules: https://www.cdc.gov/vaccines/hcp/imz-schedules/index.html
- FDA Digital Health Center Of Excellence: https://www.fda.gov/medical-devices/digital-health-center-excellence
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- Medicare Chronic Care Management Services: https://www.medicare.gov/coverage/chronic-care-management-services
- Medicare Telehealth: https://www.medicare.gov/coverage/telehealth
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- Medicare Help With Drug Costs: https://www.medicare.gov/basics/costs/help/drug-costs
- Medicaid Prescription Drugs: https://www.medicaid.gov/medicaid/prescription-drugs
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- DEA Controlled Substances Act: https://www.dea.gov/drug-information/csa
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 117 - Community pharmacy, retail pharmacy, mail-order pharmacy, medication access, adherence, benefits, authorization, and recall workflows

Official and primary sources used for FDA NDC, DSCSA, drug shortages, recalls, MedWatch, Medication Guides, unused medicine disposal, DailyMed, RxNorm, MedlinePlus drug information, DEA controlled substances and take-back day, CDC outpatient antibiotic stewardship, medication safety, immunization schedules and VIS, Medicare Part D/Extra Help, Medicaid prescription drugs, HealthCare.gov prior authorization and appeals, HHS HIPAA, NIST privacy, and Twilio messaging contexts.

- FDA National Drug Code Directory: https://www.accessdata.fda.gov/scripts/cder/ndc/index.cfm
- FDA Drug Supply Chain Security Act: https://www.fda.gov/drugs/drug-supply-chain-security-act-dscsa/drug-supply-chain-security-act-law-and-policies
- FDA Drug Shortages: https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA Disposal Of Unused Medicines: https://www.fda.gov/drugs/safe-disposal-medicines/disposal-unused-medicines-what-you-should-know
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DEA Controlled Substances Act: https://www.dea.gov/drug-information/csa
- DEA Take Back Day: https://www.dea.gov/takebackday
- CDC Core Elements Of Outpatient Antibiotic Stewardship: https://www.cdc.gov/antibiotic-use/hcp/core-elements/outpatient-antibiotic-stewardship.html
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- CDC Immunization Schedules: https://www.cdc.gov/vaccines/hcp/imz-schedules/index.html
- CDC Current Vaccine Information Statements: https://www.cdc.gov/vaccines/hcp/current-vis/index.html
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- Medicare Help With Drug Costs: https://www.medicare.gov/basics/costs/help/drug-costs
- Medicaid Prescription Drugs: https://www.medicaid.gov/medicaid/prescription-drugs
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 118 - Dental pharmacy, oral surgery medications, orthodontic medication support, benefits, authorization, dispensing, adverse-event, and recall workflows

Official and primary sources used for CDC oral health and dental infection control, CDC outpatient antibiotic stewardship, FDA dental devices, dental amalgam, MedWatch, recalls, Medication Guides, DailyMed, RxNorm, MedlinePlus drug/dental/orthodontia context, DEA controlled substances, Medicaid dental care, Medicare dental services, HealthCare.gov dental coverage and prior authorization, HHS HIPAA, NIST privacy, and Twilio messaging contexts.

- CDC Oral Health: https://www.cdc.gov/oral-health/
- CDC Dental Infection Prevention and Control: https://www.cdc.gov/dental-infection-control/hcp/index.html
- CDC Core Elements Of Outpatient Antibiotic Stewardship: https://www.cdc.gov/antibiotic-use/hcp/core-elements/outpatient-antibiotic-stewardship.html
- FDA Dental Devices: https://www.fda.gov/medical-devices/products-and-medical-procedures/dental-devices
- FDA Dental Amalgam Fillings: https://www.fda.gov/medical-devices/dental-devices/dental-amalgam-fillings
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Dental Health: https://medlineplus.gov/dentalhealth.html
- MedlinePlus Orthodontia: https://medlineplus.gov/orthodontia.html
- DEA Controlled Substances Act: https://www.dea.gov/drug-information/csa
- Medicaid Dental Care: https://www.medicaid.gov/medicaid/benefits/dental-care
- Medicare Dental Services: https://www.medicare.gov/coverage/dental-services
- HealthCare.gov Dental Coverage: https://www.healthcare.gov/coverage/dental-coverage/
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 119 - Vision pharmacy, ophthalmic medications, optometry medication support, optical benefits, authorization, dispensing, adverse-event, and recall workflows

Official and primary sources used for CDC vision health, NEI eye-condition context, FDA contact lenses, FTC prescription rules, MedlinePlus eye/drug context, Medicaid EPSDT, Medicare eye exams/glaucoma tests, HealthCare.gov/CMS essential health benefits, DailyMed, RxNorm, FDA MedWatch, recalls, Medication Guides, HHS HIPAA, NIST privacy, and Twilio messaging contexts.

- CDC Vision And Eye Health: https://www.cdc.gov/vision-health/
- NEI Dilated Eye Exam: https://www.nei.nih.gov/eye-health-information/healthy-vision/finding-eye-doctor/get-dilated-eye-exam
- NEI Diabetic Retinopathy: https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/diabetic-retinopathy
- NEI Glaucoma: https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/glaucoma
- NEI Cataracts: https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/cataracts
- NEI Age-Related Macular Degeneration: https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/age-related-macular-degeneration
- NEI Low Vision: https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/low-vision
- NEI Children's Vision: https://www.nei.nih.gov/eye-health-information/healthy-vision/childrens-vision
- FDA Contact Lenses: https://www.fda.gov/medical-devices/consumer-products/contact-lenses
- FTC Eyeglass Rule: https://www.ftc.gov/business-guidance/resources/complying-eyeglass-rule
- FTC Contact Lens Rule: https://www.ftc.gov/business-guidance/resources/contact-lens-rule-guide-prescribers-sellers
- MedlinePlus Eye Care: https://medlineplus.gov/eyecare.html
- MedlinePlus Eye Diseases: https://medlineplus.gov/eyediseases.html
- MedlinePlus Eye Injuries: https://medlineplus.gov/eyeinjuries.html
- Medicaid EPSDT: https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html
- Medicare Eye Exams: https://www.medicare.gov/coverage/eye-exams
- Medicare Glaucoma Tests: https://www.medicare.gov/coverage/glaucoma-tests
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 120 - Audiology pharmacy, otic medications, ENT medication support, hearing benefits, authorization, dispensing, adverse-event, and recall workflows

Official and primary sources used for NIDCD hearing, tinnitus, ear infection, sudden deafness, cochlear implant, and balance contexts; FDA hearing aid, OTC hearing aid, cochlear implant, device recall, MedWatch, drug recall, safety alert, and Medication Guide contexts; MedlinePlus hearing/drug/vertigo contexts; DailyMed, RxNorm, CDC antibiotic stewardship, Medicare hearing aid and hearing/balance exam, Medicaid EPSDT, HealthCare.gov/CMS essential health benefits, HHS HIPAA, and Twilio messaging contexts.

- NIDCD Hearing Aids: https://www.nidcd.nih.gov/health/hearing-aids
- NIDCD Tinnitus: https://www.nidcd.nih.gov/health/tinnitus
- NIDCD Ear Infections In Children: https://www.nidcd.nih.gov/health/ear-infections-children
- NIDCD Sudden Deafness: https://www.nidcd.nih.gov/health/sudden-deafness
- NIDCD Cochlear Implants: https://www.nidcd.nih.gov/health/cochlear-implants
- NIDCD Balance Disorders: https://www.nidcd.nih.gov/health/balance-disorders
- FDA Hearing Aids: https://www.fda.gov/medical-devices/consumer-products/hearing-aids
- FDA OTC Hearing Aids: https://www.fda.gov/medical-devices/consumer-products/otc-hearing-aids-what-you-should-know
- FDA Cochlear Implants: https://www.fda.gov/medical-devices/implants-and-prosthetics/cochlear-implants
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- MedlinePlus Hearing Disorders And Deafness: https://medlineplus.gov/hearingdisordersanddeafness.html
- MedlinePlus Hearing Aids: https://medlineplus.gov/hearingaids.html
- MedlinePlus Dizziness And Vertigo: https://medlineplus.gov/dizzinessandvertigo.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- CDC Core Elements Of Outpatient Antibiotic Stewardship: https://www.cdc.gov/antibiotic-use/hcp/core-elements/outpatient-antibiotic-stewardship.html
- Medicare Hearing Aids: https://www.medicare.gov/coverage/hearing-aids
- Medicare Hearing And Balance Exams: https://www.medicare.gov/coverage/hearing-balance-exams
- Medicaid EPSDT: https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 121 - Sleep medicine pharmacy, PAP equipment medication support, respiratory sleep benefits, authorization, dispensing, adverse-event, and recall workflows

Official and primary sources used for MedlinePlus sleep apnea, oxygen therapy and drug context; DailyMed, RxNorm, FDA Medication Guides, home-use devices, medical devices, medical-device recalls, recall instructions, MedWatch, drug recalls and safety alerts; Medicare CPAP, DME, oxygen and ventilator coverage; Medicaid EPSDT, HealthCare.gov/CMS essential health benefits, HHS HIPAA, and Twilio messaging contexts.

- MedlinePlus Sleep Apnea: https://medlineplus.gov/sleepapnea.html
- MedlinePlus Oxygen Therapy: https://medlineplus.gov/oxygentherapy.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA Home Use Devices: https://www.fda.gov/medical-devices/home-use-devices
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- Medicare CPAP Coverage: https://www.medicare.gov/coverage/continuous-positive-airway-pressure-cpap-therapy
- Medicare Durable Medical Equipment Coverage: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- Medicare Oxygen Equipment And Supplies: https://www.medicare.gov/coverage/oxygen-equipment-accessories-supplies
- Medicare Ventilators: https://www.medicare.gov/coverage/ventilators
- Medicaid EPSDT: https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 122 - Renal pharmacy, dialysis medications, ESRD benefits, authorization, dispensing, adverse-event, and recall workflows

Official and primary sources used for NIDDK kidney failure, hemodialysis, peritoneal dialysis, kidney transplant, CKD anemia, and mineral-bone context; MedlinePlus dialysis, kidney failure, and drug context; DailyMed, RxNorm, FDA MedWatch, drug recalls, medical-device recalls, recall instructions, Medication Guides; Medicare dialysis services, ESRD, and kidney transplant coverage; Medicaid EPSDT, HealthCare.gov/CMS essential health benefits, HHS HIPAA, and Twilio messaging contexts.

- NIDDK Kidney Failure: https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure
- NIDDK Hemodialysis: https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/hemodialysis
- NIDDK Peritoneal Dialysis: https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/peritoneal-dialysis
- NIDDK Kidney Transplant: https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/kidney-transplant
- NIDDK Anemia In Chronic Kidney Disease: https://www.niddk.nih.gov/health-information/kidney-disease/anemia
- NIDDK Mineral And Bone Disorder In CKD: https://www.niddk.nih.gov/health-information/kidney-disease/mineral-bone-disorder
- MedlinePlus Dialysis: https://medlineplus.gov/dialysis.html
- MedlinePlus Kidney Failure: https://medlineplus.gov/kidneyfailure.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- Medicare Dialysis Services And Supplies: https://www.medicare.gov/coverage/dialysis-services-supplies
- Medicare End-Stage Renal Disease: https://www.medicare.gov/basics/end-stage-renal-disease
- Medicare Kidney Transplants: https://www.medicare.gov/coverage/kidney-transplants
- Medicaid EPSDT: https://www.medicaid.gov/medicaid/benefits/early-and-periodic-screening-diagnostic-and-treatment/index.html
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 123 - Oncology pharmacy, chemotherapy support medications, infusion benefits, authorization, dispensing, adverse-event, and recall workflows

Official and primary sources used for NCI chemotherapy, cancer treatment side effects, immunotherapy, hormone therapy, cancer drugs; NIOSH hazardous drug context; CMS/Medicare home infusion and Medicare chemotherapy coverage; FDA REMS, Medication Guides, MedWatch, drug and device recalls, recall instructions; DailyMed, RxNorm, MedlinePlus drug information, HealthCare.gov/CMS essential health benefits, HHS HIPAA, and Twilio messaging contexts.

- NCI Chemotherapy To Treat Cancer: https://www.cancer.gov/about-cancer/treatment/types/chemotherapy
- NCI Side Effects Of Cancer Treatment: https://www.cancer.gov/about-cancer/treatment/side-effects
- NCI Immunotherapy To Treat Cancer: https://www.cancer.gov/about-cancer/treatment/types/immunotherapy
- NCI Hormone Therapy To Treat Cancer: https://www.cancer.gov/about-cancer/treatment/types/hormone-therapy
- NCI Cancer Drugs: https://www.cancer.gov/about-cancer/treatment/drugs
- NIOSH Antineoplastic And Other Hazardous Drugs: https://www.cdc.gov/niosh/docs/2016-161/default.html
- CMS Home Infusion Therapy Services: https://www.cms.gov/medicare/payment/fee-for-service-providers/home-infusion-therapy
- Medicare Home Infusion Therapy Services And Supplies: https://www.medicare.gov/coverage/home-infusion-therapy-services-supplies
- Medicare Chemotherapy Coverage: https://www.medicare.gov/coverage/chemotherapy
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- FDA Risk Evaluation And Mitigation Strategies: https://www.accessdata.fda.gov/scripts/cder/rems/index.cfm
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 124 - Cardiology pharmacy, anticoagulation medications, cardiac device benefits, authorization, dispensing, adverse-event, and recall workflows

Official and primary sources used for NHLBI atrial fibrillation, heart failure, coronary heart disease, high blood pressure; MedlinePlus stroke, warfarin, and drug information; DailyMed, RxNorm, FDA Medication Guides, MedWatch, drug recalls, medical devices, home-use devices, medical-device recalls, recall instructions; Medicare cardiac rehabilitation, cardiovascular screenings and DME; HealthCare.gov/CMS essential health benefits, HHS HIPAA, and Twilio messaging contexts.

- NHLBI Atrial Fibrillation: https://www.nhlbi.nih.gov/health/atrial-fibrillation
- NHLBI Heart Failure: https://www.nhlbi.nih.gov/health/heart-failure
- NHLBI Coronary Heart Disease: https://www.nhlbi.nih.gov/health/coronary-heart-disease
- NHLBI High Blood Pressure: https://www.nhlbi.nih.gov/health/high-blood-pressure
- MedlinePlus Stroke: https://medlineplus.gov/stroke.html
- MedlinePlus Warfarin: https://medlineplus.gov/druginfo/meds/a682277.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Home Use Devices: https://www.fda.gov/medical-devices/home-use-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- Medicare Cardiac Rehabilitation Programs: https://www.medicare.gov/coverage/cardiac-rehabilitation-programs
- Medicare Cardiovascular Disease Screenings: https://www.medicare.gov/coverage/cardiovascular-disease-screenings
- Medicare Durable Medical Equipment Coverage: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- HealthCare.gov Essential Health Benefits: https://www.healthcare.gov/glossary/essential-health-benefits/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 125 - Endocrinology pharmacy, diabetes medications, CGM and pump benefits, authorization, dispensing, adverse-event, and recall workflows

Official and primary sources used for NIDDK diabetes overview, diabetes medicines, CGM and artificial pancreas contexts; CDC living-with-diabetes context; MedlinePlus insulin and metformin; DailyMed, RxNorm, FDA Medication Guides, MedWatch, drug recalls, medical devices, home-use devices, medical-device recalls, device recall instructions and unauthorized glucose wearable safety communication; Medicare CGM and DSMES coverage; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.

- NIDDK Diabetes Overview: https://www.niddk.nih.gov/health-information/diabetes/overview
- NIDDK Insulin, Medicines, And Other Diabetes Treatments: https://www.niddk.nih.gov/health-information/diabetes/overview/insulin-medicines-treatments
- NIDDK Continuous Glucose Monitoring: https://www.niddk.nih.gov/health-information/diabetes/overview/managing-diabetes/continuous-glucose-monitoring
- NIDDK Artificial Pancreas: https://www.niddk.nih.gov/health-information/diabetes/overview/managing-diabetes/artificial-pancreas
- CDC Living With Diabetes: https://www.cdc.gov/diabetes/living-with/index.html
- MedlinePlus Insulin Human Injection: https://medlineplus.gov/druginfo/meds/a682611.html
- MedlinePlus Metformin: https://medlineplus.gov/druginfo/meds/a696005.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Home Use Devices: https://www.fda.gov/medical-devices/home-use-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- FDA Safety Communication On Unauthorized Glucose Smartwatches And Rings: https://www.fda.gov/medical-devices/safety-communications/do-not-use-smartwatches-or-smart-rings-measure-blood-glucose-levels-fda-safety-communication
- Medicare Continuous Glucose Monitors: https://www.medicare.gov/coverage/continuous-glucose-monitors
- Medicare Diabetes Self-Management Training: https://www.medicare.gov/coverage/diabetes-self-management-training
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 126 - Respiratory pharmacy, asthma and COPD medications, nebulizer and oxygen benefits, authorization, dispensing, adverse-event, and recall workflows

Official and primary sources used for NHLBI asthma and COPD; CDC asthma and COPD; MedlinePlus asthma, COPD, albuterol, budesonide, oxygen therapy, and drug information; DailyMed, RxNorm, FDA Medication Guides, MedWatch, drug recalls, medical devices, home-use devices, medical-device recalls and recall instructions; Medicare nebulizer and oxygen coverage; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.

- NHLBI Asthma: https://www.nhlbi.nih.gov/health/asthma
- NHLBI COPD: https://www.nhlbi.nih.gov/health/copd
- CDC Asthma: https://www.cdc.gov/asthma/
- CDC COPD: https://www.cdc.gov/copd/
- MedlinePlus Asthma: https://medlineplus.gov/asthma.html
- MedlinePlus COPD: https://medlineplus.gov/copd.html
- MedlinePlus Albuterol Oral Inhalation: https://medlineplus.gov/druginfo/meds/a682145.html
- MedlinePlus Budesonide Oral Inhalation: https://medlineplus.gov/druginfo/meds/a608007.html
- MedlinePlus Oxygen Therapy: https://medlineplus.gov/oxygentherapy.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Home Use Devices: https://www.fda.gov/medical-devices/home-use-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- Medicare Nebulizers And Nebulizer Medications: https://www.medicare.gov/coverage/nebulizers-nebulizer-medications
- Medicare Oxygen Equipment, Accessories, And Supplies: https://www.medicare.gov/coverage/oxygen-equipment-accessories-supplies
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 127 - Gastroenterology pharmacy, GERD and IBD medications, enteral nutrition benefits, authorization, dispensing, adverse-event, and recall workflows

Official and primary sources used for NIDDK GERD, Crohn's disease, ulcerative colitis and short bowel syndrome; MedlinePlus GERD, Crohn's, ulcerative colitis, omeprazole, mesalamine, infliximab and drug information; DailyMed; RxNorm; FDA Medication Guides, MedWatch, drug recalls, medical devices, home-use devices, medical-device recalls, recall instructions and food labeling/nutrition; CMS enteral nutrition coverage context; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.

- NIDDK Acid Reflux, GER And GERD In Adults: https://www.niddk.nih.gov/health-information/digestive-diseases/acid-reflux-ger-gerd-adults
- NIDDK Crohn's Disease: https://www.niddk.nih.gov/health-information/digestive-diseases/crohns-disease
- NIDDK Ulcerative Colitis: https://www.niddk.nih.gov/health-information/digestive-diseases/ulcerative-colitis
- NIDDK Short Bowel Syndrome: https://www.niddk.nih.gov/health-information/digestive-diseases/short-bowel-syndrome
- MedlinePlus GERD: https://medlineplus.gov/gerd.html
- MedlinePlus Crohn's Disease: https://medlineplus.gov/crohnsdisease.html
- MedlinePlus Ulcerative Colitis: https://medlineplus.gov/ulcerativecolitis.html
- MedlinePlus Omeprazole: https://medlineplus.gov/druginfo/meds/a693050.html
- MedlinePlus Mesalamine: https://medlineplus.gov/druginfo/meds/a688021.html
- MedlinePlus Infliximab Injection: https://medlineplus.gov/druginfo/meds/a604023.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Home Use Devices: https://www.fda.gov/medical-devices/home-use-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- FDA Food Labeling And Nutrition: https://www.fda.gov/food/food-labeling-nutrition
- CMS Medicare Coverage Database Enteral Nutrition LCD: https://www.cms.gov/medicare-coverage-database/view/lcd.aspx?lcdid=38955
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 128 - Neurology pharmacy, seizure and migraine medications, infusion and device benefits, authorization, dispensing, adverse-event, and recall workflows

Official and primary sources used for NINDS epilepsy/seizures and migraine; CDC epilepsy; MedlinePlus epilepsy, migraine, levetiracetam, valproic acid, topiramate, sumatriptan, erenumab and drug information; DailyMed; RxNorm; FDA Medication Guides, MedWatch, drug recalls, medical devices, home-use devices, medical-device recalls and recall instructions; Medicare infusion pump coverage; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.

- NINDS Epilepsy And Seizures: https://www.ninds.nih.gov/health-information/disorders/epilepsy-and-seizures
- NINDS Migraine: https://www.ninds.nih.gov/health-information/disorders/migraine
- CDC Epilepsy: https://www.cdc.gov/epilepsy/index.html
- MedlinePlus Epilepsy: https://medlineplus.gov/epilepsy.html
- MedlinePlus Migraine: https://medlineplus.gov/migraine.html
- MedlinePlus Levetiracetam: https://medlineplus.gov/druginfo/meds/a699059.html
- MedlinePlus Valproic Acid: https://medlineplus.gov/druginfo/meds/a682412.html
- MedlinePlus Topiramate: https://medlineplus.gov/druginfo/meds/a697012.html
- MedlinePlus Sumatriptan: https://medlineplus.gov/druginfo/meds/a601116.html
- MedlinePlus Erenumab-aooe Injection: https://medlineplus.gov/druginfo/meds/a618029.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Home Use Devices: https://www.fda.gov/medical-devices/home-use-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA What To Do If Your Device Is Recalled: https://www.fda.gov/medical-devices/medical-device-recalls/what-do-if-your-medical-device-recalled
- Medicare Infusion Pumps And Supplies: https://www.medicare.gov/coverage/infusion-pumps-supplies
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 129 - Rheumatology pharmacy, autoimmune medications, infusion and injection benefits, authorization, dispensing, adverse-event, and recall workflows

Official and primary sources used for NIAMS rheumatoid arthritis, lupus, psoriatic arthritis, and ankylosing spondylitis; MedlinePlus rheumatoid arthritis, lupus, psoriatic arthritis, ankylosing spondylitis, methotrexate, hydroxychloroquine, adalimumab, etanercept, infliximab and drug information; DailyMed; RxNorm; FDA Medication Guides, MedWatch, drug recalls, medical devices and medical-device recalls; Medicare infusion pump coverage; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.

- NIAMS Rheumatoid Arthritis: https://www.niams.nih.gov/health-topics/rheumatoid-arthritis
- NIAMS Lupus: https://www.niams.nih.gov/health-topics/lupus
- NIAMS Psoriatic Arthritis: https://www.niams.nih.gov/health-topics/psoriatic-arthritis
- NIAMS Ankylosing Spondylitis: https://www.niams.nih.gov/health-topics/ankylosing-spondylitis
- MedlinePlus Rheumatoid Arthritis: https://medlineplus.gov/rheumatoidarthritis.html
- MedlinePlus Lupus: https://medlineplus.gov/lupus.html
- MedlinePlus Psoriatic Arthritis: https://medlineplus.gov/psoriaticarthritis.html
- MedlinePlus Ankylosing Spondylitis: https://medlineplus.gov/ankylosingspondylitis.html
- MedlinePlus Methotrexate: https://medlineplus.gov/druginfo/meds/a682019.html
- MedlinePlus Hydroxychloroquine: https://medlineplus.gov/druginfo/meds/a601240.html
- MedlinePlus Adalimumab Injection: https://medlineplus.gov/druginfo/meds/a603010.html
- MedlinePlus Etanercept Injection: https://medlineplus.gov/druginfo/meds/a602013.html
- MedlinePlus Infliximab Injection: https://medlineplus.gov/druginfo/meds/a604023.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- Medicare Infusion Pumps And Supplies: https://www.medicare.gov/coverage/infusion-pumps-supplies
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 130 - Dermatology pharmacy, psoriasis and acne medications, biologic and light-therapy benefits, authorization, dispensing, adverse-event, and recall workflows

Official and primary sources used for NIAMS psoriasis and acne; MedlinePlus psoriasis, acne, isotretinoin, tretinoin, clindamycin/benzoyl peroxide, calcipotriene, adalimumab, secukinumab, ustekinumab and drug information; DailyMed; RxNorm; FDA REMS, Medication Guides, MedWatch, drug recalls, medical devices, home-use devices and medical-device recalls; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.

- NIAMS Psoriasis: https://www.niams.nih.gov/health-topics/psoriasis
- NIAMS Acne: https://www.niams.nih.gov/health-topics/acne
- MedlinePlus Psoriasis: https://medlineplus.gov/psoriasis.html
- MedlinePlus Acne: https://medlineplus.gov/acne.html
- MedlinePlus Isotretinoin: https://medlineplus.gov/druginfo/meds/a681043.html
- MedlinePlus Tretinoin Topical: https://medlineplus.gov/druginfo/meds/a682437.html
- MedlinePlus Clindamycin And Benzoyl Peroxide Topical: https://medlineplus.gov/druginfo/meds/a603021.html
- MedlinePlus Calcipotriene Topical: https://medlineplus.gov/druginfo/meds/a608018.html
- MedlinePlus Adalimumab Injection: https://medlineplus.gov/druginfo/meds/a603010.html
- MedlinePlus Secukinumab Injection: https://medlineplus.gov/druginfo/meds/a615011.html
- MedlinePlus Ustekinumab Injection: https://medlineplus.gov/druginfo/meds/a611013.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Risk Evaluation And Mitigation Strategies: https://www.accessdata.fda.gov/scripts/cder/rems/index.cfm
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Home Use Devices: https://www.fda.gov/medical-devices/home-use-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 131 - Ophthalmology pharmacy, glaucoma and retinal medications, injection and device benefits, authorization, dispensing, adverse-event, and recall workflows

Official and primary sources used for NEI glaucoma, age-related macular degeneration, diabetic retinopathy and dilated eye exams; CDC vision health; MedlinePlus glaucoma, macular degeneration, diabetic eye problems, latanoprost, timolol, ranibizumab, aflibercept and drug information; DailyMed; RxNorm; FDA Medication Guides, MedWatch, drug recalls, medical devices, home-use devices and medical-device recalls; Medicare glaucoma tests and eye exams; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.

- NEI Glaucoma: https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/glaucoma
- NEI Age-Related Macular Degeneration: https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/age-related-macular-degeneration
- NEI Diabetic Retinopathy: https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/diabetic-retinopathy
- NEI Dilated Eye Exam: https://www.nei.nih.gov/learn-about-eye-health/eye-health-data-and-statistics/dilated-eye-exams
- CDC Vision Health Initiative: https://www.cdc.gov/vision-health/
- MedlinePlus Glaucoma: https://medlineplus.gov/glaucoma.html
- MedlinePlus Macular Degeneration: https://medlineplus.gov/maculardegeneration.html
- MedlinePlus Diabetic Eye Problems: https://medlineplus.gov/diabeticeyeproblems.html
- MedlinePlus Latanoprost Ophthalmic: https://medlineplus.gov/druginfo/meds/a697003.html
- MedlinePlus Timolol Ophthalmic: https://medlineplus.gov/druginfo/meds/a682043.html
- MedlinePlus Ranibizumab Injection: https://medlineplus.gov/druginfo/meds/a607044.html
- MedlinePlus Aflibercept Injection: https://medlineplus.gov/druginfo/meds/a612004.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Home Use Devices: https://www.fda.gov/medical-devices/home-use-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- Medicare Glaucoma Tests: https://www.medicare.gov/coverage/glaucoma-tests
- Medicare Eye Exams: https://www.medicare.gov/coverage/eye-exams
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 132 - Urology pharmacy, BPH and overactive bladder medications, catheter and device benefits, authorization, dispensing, adverse-event, and recall workflows

Official and primary sources used for NIDDK BPH, bladder-control problems and urinary retention; MedlinePlus urinary incontinence, urinary catheters, tamsulosin, finasteride, oxybutynin, mirabegron and drug information; DailyMed; RxNorm; FDA Medication Guides, MedWatch, drug recalls, medical devices, home-use devices and medical-device recalls; Medicare DME; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.

- NIDDK Benign Prostatic Hyperplasia: https://www.niddk.nih.gov/health-information/urologic-diseases/prostate-problems/enlarged-prostate-benign-prostatic-hyperplasia
- NIDDK Bladder Control Problems: https://www.niddk.nih.gov/health-information/urologic-diseases/bladder-control-problems
- NIDDK Urinary Retention: https://www.niddk.nih.gov/health-information/urologic-diseases/urinary-retention
- MedlinePlus Urinary Incontinence: https://medlineplus.gov/urinaryincontinence.html
- MedlinePlus Urinary Catheters: https://medlineplus.gov/ency/article/003981.htm
- MedlinePlus Tamsulosin: https://medlineplus.gov/druginfo/meds/a698012.html
- MedlinePlus Finasteride: https://medlineplus.gov/druginfo/meds/a698016.html
- MedlinePlus Oxybutynin: https://medlineplus.gov/druginfo/meds/a682141.html
- MedlinePlus Mirabegron: https://medlineplus.gov/druginfo/meds/a612038.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Home Use Devices: https://www.fda.gov/medical-devices/home-use-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- Medicare Durable Medical Equipment Coverage: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 133 - Menopause and reproductive endocrinology pharmacy, hormone medications, fertility and device benefits, authorization, dispensing, adverse-event, and recall workflows

Official and primary sources used for OWH menopause treatment; MedlinePlus menopause, infertility, estrogens, progesterone, clomiphene, letrozole and drug information; NICHD infertility and ART; CDC ART; FDA menopause medicines, fezolinetant liver warning, birth control, Medication Guides, MedWatch, drug recalls, medical devices, home-use devices and medical-device recalls; DailyMed; RxNorm; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.

- Women's Health Menopause Treatment: https://www.womenshealth.gov/menopause/menopause-treatment
- MedlinePlus Menopause: https://medlineplus.gov/menopause.html
- MedlinePlus Infertility: https://medlineplus.gov/infertility.html
- NICHD Infertility: https://www.nichd.nih.gov/health/topics/infertility
- NICHD Assisted Reproductive Technology: https://www.nichd.nih.gov/health/topics/infertility/conditioninfo/treatments/art
- CDC Assisted Reproductive Technology: https://www.cdc.gov/art/
- FDA Menopause Medicines To Help You: https://www.fda.gov/consumers/free-publications-women/menopause-medicines-help-you
- FDA Fezolinetant Liver Injury Warning: https://www.fda.gov/drugs/drug-safety-and-availability/fda-adds-warning-about-rare-occurrence-serious-liver-injury-use-veozah-fezolinetant-hot-flashes
- FDA Birth Control: https://www.fda.gov/consumers/free-publications-women/birth-control
- MedlinePlus Estrogens: https://medlineplus.gov/druginfo/meds/a682922.html
- MedlinePlus Progesterone: https://medlineplus.gov/druginfo/meds/a604017.html
- MedlinePlus Clomiphene: https://medlineplus.gov/druginfo/meds/a682704.html
- MedlinePlus Letrozole: https://medlineplus.gov/druginfo/meds/a698004.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Home Use Devices: https://www.fda.gov/medical-devices/home-use-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 134 - Transplant pharmacy, immunosuppressants, specialty benefits, authorization, dispensing, adverse-event, infection-risk, and recall workflows

Official and primary sources used for NIDDK and MedlinePlus kidney transplant context; Medicare kidney transplant coverage; HRSA/OrganDonor.gov and OPTN transplant context; MedlinePlus tacrolimus, cyclosporine, mycophenolate, sirolimus, everolimus, prednisone and drug information; DailyMed; RxNorm; FDA Medication Guides, MedWatch, recalls, shortages and medical devices; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.

- NIDDK Kidney Transplant: https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/kidney-transplant
- Medicare Kidney Transplants: https://www.medicare.gov/coverage/kidney-transplants
- OrganDonor.gov Transplant Process: https://www.organdonor.gov/learn/process/transplant-process
- OPTN: https://optn.transplant.hrsa.gov/
- MedlinePlus Kidney Transplant: https://medlineplus.gov/kidneytransplantation.html
- MedlinePlus Tacrolimus: https://medlineplus.gov/druginfo/meds/a601117.html
- MedlinePlus Cyclosporine: https://medlineplus.gov/druginfo/meds/a601207.html
- MedlinePlus Mycophenolate: https://medlineplus.gov/druginfo/meds/a601081.html
- MedlinePlus Sirolimus: https://medlineplus.gov/druginfo/meds/a602026.html
- MedlinePlus Everolimus: https://medlineplus.gov/druginfo/meds/a609032.html
- MedlinePlus Prednisone: https://medlineplus.gov/druginfo/meds/a601102.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Drug Shortages: https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 135 - Rare disease specialty pharmacy, orphan drugs, genetic testing benefits, authorization, dispensing, adverse-event, access support, and recall workflows

Official and primary sources used for NIH/GARD rare disease context; FDA rare disease medical products, orphan products, orphan drug designations/approvals and expanded access; MedlinePlus genetic testing and drug information; NCBI GTR; ClinicalTrials.gov; FDA pharmacogenomic biomarkers, Medication Guides, MedWatch, recalls, shortages and medical devices; DailyMed; RxNorm; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.

- NIH Genetic And Rare Diseases Information Center: https://rarediseases.info.nih.gov/
- FDA Developing Products For Rare Diseases And Conditions: https://www.fda.gov/industry/developing-products-rare-diseases-conditions
- FDA Office Of Orphan Products Development: https://www.fda.gov/about-fda/office-clinical-policy-and-programs/office-orphan-products-development
- FDA Orphan Drug Designations And Approvals: https://www.accessdata.fda.gov/scripts/opdlisting/oopd/
- FDA Expanded Access: https://www.fda.gov/news-events/public-health-focus/expanded-access
- MedlinePlus Genetic Testing: https://medlineplus.gov/genetictesting.html
- NCBI Genetic Testing Registry: https://www.ncbi.nlm.nih.gov/gtr/
- ClinicalTrials.gov Data API: https://clinicaltrials.gov/data-api/about-api
- ClinicalTrials.gov Search: https://clinicaltrials.gov/
- FDA Pharmacogenomic Biomarkers In Drug Labeling: https://www.fda.gov/drugs/science-and-research-drugs/table-pharmacogenomic-biomarkers-drug-labeling
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Drug Shortages: https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 136 - Pediatric specialty pharmacy, weight-based dosing, specialty benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows

Official and primary sources used for MedlinePlus medicines and children, asthma, cystic fibrosis, growth disorders and drug information; FDA pediatric/maternal development, Medication Guides, MedWatch, recalls, shortages and medical devices; CDC child/adolescent immunization schedules, VIS, vaccine storage/handling, VFC, diabetes and type 1 diabetes; NHLBI asthma and cystic fibrosis; NCI childhood cancers; DailyMed; RxNorm; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.

- MedlinePlus Medicines And Children: https://medlineplus.gov/medicinesandchildren.html
- FDA Pediatric And Maternal Health Product Development: https://www.fda.gov/drugs/development-resources/pediatric-and-maternal-health-product-development
- CDC Child And Adolescent Immunization Schedule: https://www.cdc.gov/vaccines/hcp/imz-schedules/child-adolescent-age.html
- CDC Current Vaccine Information Statements: https://www.cdc.gov/vaccines/hcp/current-vis/index.html
- CDC Vaccine Storage And Handling Toolkit: https://www.cdc.gov/vaccines/hcp/admin/storage/toolkit/storage-handling-toolkit.pdf
- CDC Vaccines For Children Program: https://www.cdc.gov/vaccines-for-children/
- NHLBI Asthma: https://www.nhlbi.nih.gov/health/asthma
- MedlinePlus Asthma: https://medlineplus.gov/asthma.html
- NHLBI Cystic Fibrosis: https://www.nhlbi.nih.gov/health/cystic-fibrosis
- MedlinePlus Cystic Fibrosis: https://medlineplus.gov/cysticfibrosis.html
- CDC Type 1 Diabetes: https://www.cdc.gov/diabetes/about/about-type-1-diabetes.html
- CDC Diabetes: https://www.cdc.gov/diabetes/
- MedlinePlus Growth Disorders: https://medlineplus.gov/growthdisorders.html
- NCI Childhood Cancers: https://www.cancer.gov/types/childhood-cancers
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Drug Shortages: https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 137 - Geriatric pharmacy, polypharmacy, deprescribing, fall-risk, benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows

Official and primary sources used for NIA safe medicines while aging; MedlinePlus older adult health, falls and drug information; CDC STEADI and older adult falls; ACL family caregiver support; Medicare Part D, Extra Help, chronic care, home health and DME; DailyMed; RxNorm; FDA Medication Guides, MedWatch, recalls, shortages and medical devices; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.

- NIA Taking Medicines Safely As You Age: https://www.nia.nih.gov/health/medicines-and-medication-management/taking-medicines-safely-you-age
- MedlinePlus Older Adult Health: https://medlineplus.gov/olderadulthealth.html
- MedlinePlus Falls: https://medlineplus.gov/falls.html
- CDC STEADI: https://www.cdc.gov/steadi/
- CDC Older Adult Fall Prevention: https://www.cdc.gov/falls/
- ACL National Family Caregiver Support Program: https://acl.gov/programs/support-caregivers/national-family-caregiver-support-program
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- Medicare Help With Drug Costs: https://www.medicare.gov/basics/costs/help/drug-costs
- Medicare Chronic Care Management: https://www.medicare.gov/coverage/chronic-care-management-services
- Medicare Home Health Services: https://www.medicare.gov/coverage/home-health-services
- Medicare Durable Medical Equipment Coverage: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Drug Shortages: https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 138 - Palliative care pharmacy, hospice medications, symptom control, benefits, authorization, dispensing, adverse-event, caregiver messaging, and recall workflows

Official and primary sources used for MedlinePlus palliative care, hospice care, pain, constipation, nausea/vomiting, delirium and drug information; NCI palliative care; NIA end-of-life care; Medicare and CMS hospice coverage; FDA opioid medications, naloxone, Medication Guides, MedWatch, recalls, shortages and medical devices; DailyMed; RxNorm; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.

- MedlinePlus Palliative Care: https://medlineplus.gov/palliativecare.html
- MedlinePlus Hospice Care: https://medlineplus.gov/hospicecare.html
- NCI Palliative Care In Cancer: https://www.cancer.gov/about-cancer/advanced-cancer/care-choices/palliative-care-fact-sheet
- NIA Providing Care And Comfort At The End Of Life: https://www.nia.nih.gov/health/end-life/providing-care-and-comfort-end-life
- Medicare Hospice Care: https://www.medicare.gov/coverage/hospice-care
- CMS Hospice: https://www.cms.gov/medicare/coverage/hospice
- MedlinePlus Pain: https://medlineplus.gov/pain.html
- MedlinePlus Constipation: https://medlineplus.gov/constipation.html
- MedlinePlus Nausea And Vomiting: https://medlineplus.gov/nauseaandvomiting.html
- MedlinePlus Delirium: https://medlineplus.gov/delirium.html
- FDA Opioid Medications: https://www.fda.gov/drugs/information-drug-class/opioid-medications
- FDA Naloxone: https://www.fda.gov/drugs/postmarket-drug-safety-information-patients-and-providers/naloxone-drugfacts
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Drug Shortages: https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 139 - Behavioral health pharmacy, psychiatric medications, substance-use treatment medications, benefits, authorization, dispensing, adverse-event, crisis messaging, and recall workflows

Official and primary sources used for NIMH mental-health medications, depression and suicide prevention; MedlinePlus mental health, substance-use disorder, clozapine, lithium, buprenorphine, methadone, naltrexone and drug information; SAMHSA substance-use treatment options, 988 and crisis-care guidelines; FDA opioid medications, naloxone, Medication Guides, MedWatch, recalls and medical devices; DEA controlled-substances context; HHS behavioral-health HIPAA and insurance help; Medicare mental-health and Part D coverage; DailyMed; RxNorm; HealthCare.gov/CMS benefit context; HHS HIPAA; and Twilio messaging contexts.

- NIMH Mental Health Medications: https://www.nimh.nih.gov/health/topics/mental-health-medications
- NIMH Depression: https://www.nimh.nih.gov/health/topics/depression
- NIMH Suicide Prevention: https://www.nimh.nih.gov/health/topics/suicide-prevention
- MedlinePlus Mental Health: https://medlineplus.gov/mentalhealth.html
- MedlinePlus Substance Use Disorder: https://medlineplus.gov/substanceusedisorder.html
- MedlinePlus Clozapine: https://medlineplus.gov/druginfo/meds/a691001.html
- MedlinePlus Lithium: https://medlineplus.gov/druginfo/meds/a681039.html
- MedlinePlus Buprenorphine: https://medlineplus.gov/druginfo/meds/a605002.html
- MedlinePlus Methadone: https://medlineplus.gov/druginfo/meds/a682134.html
- MedlinePlus Naltrexone: https://medlineplus.gov/druginfo/meds/a685041.html
- SAMHSA Treatment Options For Substance Use Disorders: https://www.samhsa.gov/substance-use/treatment/options
- SAMHSA 988 Suicide And Crisis Lifeline: https://www.samhsa.gov/mental-health/988
- SAMHSA National Guidelines For Behavioral Health Crisis Care: https://www.samhsa.gov/mental-health/national-guidelines-crisis-care
- FDA Opioid Medications: https://www.fda.gov/drugs/information-drug-class/opioid-medications
- FDA Naloxone: https://www.fda.gov/drugs/postmarket-drug-safety-information-patients-and-providers/naloxone-drugfacts
- DEA Controlled Substances: https://www.dea.gov/drug-information/csa
- HHS HIPAA Behavioral Health: https://www.hhs.gov/hipaa/for-professionals/special-topics/mental-health/index.html
- HHS Mental Health And Substance Use Insurance Help: https://www.hhs.gov/programs/health-insurance/mental-health-substance-use-insurance-help/index.html
- Medicare Outpatient Mental Health Coverage: https://www.medicare.gov/coverage/mental-health-care-outpatient
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- CMS Essential Health Benefits: https://www.cms.gov/marketplace/resources/data/essential-health-benefits
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 140 - Emergency department pharmacy, urgent medications, transitions of care, benefits, authorization, dispensing, adverse-event, follow-up messaging, and recall workflows

Official and primary sources used for CMS EMTALA; Medicare emergency department services and Part D; AHRQ medication reconciliation and RED discharge toolkit; CDC sepsis, hospital antibiotic stewardship and overdose prevention; HRSA Poison Help; FDA opioid medications, naloxone, disposal, Medication Guides, MedWatch, recalls and medical devices; MedlinePlus warfarin, apixaban, pain, asthma, albuterol, COPD and drug information; DailyMed; RxNorm; HealthCare.gov prior authorization; HHS HIPAA; and Twilio messaging contexts.

- CMS Emergency Medical Treatment And Labor Act: https://www.cms.gov/medicare/regulations-guidance/legislation/emergency-medical-treatment-labor-act
- Medicare Emergency Department Services: https://www.medicare.gov/coverage/emergency-department-services
- AHRQ Medication Reconciliation: https://psnet.ahrq.gov/primer/medication-reconciliation
- AHRQ Re-Engineered Discharge Toolkit: https://www.ahrq.gov/patient-safety/settings/hospital/red/toolkit/index.html
- CDC Sepsis Clinical Care: https://www.cdc.gov/sepsis/hcp/clinical-care/index.html
- CDC Core Elements Of Hospital Antibiotic Stewardship Programs: https://www.cdc.gov/antibiotic-use/hcp/core-elements/hospital.html
- CDC Overdose Prevention: https://www.cdc.gov/overdose-prevention/
- Poison Help: https://poisonhelp.hrsa.gov/
- FDA Opioid Medications: https://www.fda.gov/drugs/information-drug-class/opioid-medications
- FDA Naloxone: https://www.fda.gov/drugs/postmarket-drug-safety-information-patients-and-providers/naloxone-drugfacts
- FDA Disposal Of Unused Medicines: https://www.fda.gov/drugs/safe-disposal-medicines/disposal-unused-medicines-what-you-should-know
- MedlinePlus Warfarin: https://medlineplus.gov/druginfo/meds/a682277.html
- MedlinePlus Apixaban: https://medlineplus.gov/druginfo/meds/a613032.html
- MedlinePlus Pain: https://medlineplus.gov/pain.html
- MedlinePlus Asthma: https://medlineplus.gov/asthma.html
- MedlinePlus Albuterol Inhalation: https://medlineplus.gov/druginfo/meds/a682145.html
- MedlinePlus COPD: https://medlineplus.gov/copd.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 141 - Hospital inpatient pharmacy, medication administration records, sterile compounding, formulary, transitions, benefits, authorization, adverse-event, patient messaging, and recall workflows

Official and primary sources used for Medicare inpatient hospital care and Part D; AHRQ medication reconciliation, care coordination and RED discharge toolkit; Joint Commission National Patient Safety Goals; ISMP/ECRI acute-care high-alert medications; USP chapters 797 and 800; FDA compounding, drug shortages, DSCSA, NDC Directory, Medication Guides, MedWatch, recalls and medical devices; current NIOSH hazardous-drug list; CDC hospital antibiotic stewardship; DailyMed; RxNorm; MedlinePlus drug information; HealthCare.gov prior authorization; HHS HIPAA; and Twilio messaging contexts.

- Medicare Inpatient Hospital Care: https://www.medicare.gov/coverage/inpatient-hospital-care
- AHRQ Medication Reconciliation: https://psnet.ahrq.gov/primer/medication-reconciliation
- AHRQ Care Coordination: https://www.ahrq.gov/ncepcr/care/coordination.html
- AHRQ Re-Engineered Discharge Toolkit: https://www.ahrq.gov/patient-safety/settings/hospital/red/toolkit/index.html
- The Joint Commission National Patient Safety Goals: https://www.jointcommission.org/standards/national-patient-safety-goals/
- ISMP High-Alert Medications In Acute Care Settings: https://home.ecri.org/blogs/ismp-resources/high-alert-medications-in-acute-care-settings
- USP General Chapter 797: https://www.usp.org/compounding/general-chapter-797
- USP General Chapter 800: https://www.usp.org/compounding/general-chapter-800
- FDA Human Drug Compounding: https://www.fda.gov/drugs/human-drug-compounding
- NIOSH 2024 List Of Hazardous Drugs In Healthcare Settings: https://www.cdc.gov/niosh/docs/2025-103/default.html
- CDC Core Elements Of Hospital Antibiotic Stewardship Programs: https://www.cdc.gov/antibiotic-use/hcp/core-elements/hospital.html
- FDA Drug Shortages: https://www.fda.gov/drugs/drug-safety-and-availability/drug-shortages
- FDA Drug Supply Chain Security Act: https://www.fda.gov/drugs/drug-supply-chain-security-act-dscsa/drug-supply-chain-security-act-law-and-policies
- FDA National Drug Code Directory: https://www.accessdata.fda.gov/scripts/cder/ndc/index.cfm
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 142 - Ambulatory surgery center pharmacy, perioperative medications, sterile supplies, anesthesia handoffs, benefits, authorization, adverse-event, patient messaging, and recall workflows

Official and primary sources used for Medicare ambulatory surgical center and surgery coverage, CMS ASC payment, AHRQ medication reconciliation and RED discharge toolkit, Joint Commission National Patient Safety Goals, CDC injection safety and hand hygiene, USP chapters 797 and 800, FDA compounding, current NIOSH hazardous-drug list, MedlinePlus anesthesia/pain/drug information, FDA opioid/naloxone/disposal/Medication Guides/MedWatch/recalls/devices, DailyMed, RxNorm, Medicare Part D, HealthCare.gov prior authorization, HHS HIPAA, and Twilio messaging contexts.

- Medicare Ambulatory Surgical Centers: https://www.medicare.gov/coverage/ambulatory-surgical-centers
- Medicare Surgery Coverage: https://www.medicare.gov/coverage/surgery
- CMS Ambulatory Surgical Center Payment: https://www.cms.gov/medicare/payment/prospective-payment-systems/ambulatory-surgical-center-asc
- AHRQ Medication Reconciliation: https://psnet.ahrq.gov/primer/medication-reconciliation
- AHRQ Re-Engineered Discharge Toolkit: https://www.ahrq.gov/patient-safety/settings/hospital/red/toolkit/index.html
- The Joint Commission National Patient Safety Goals: https://www.jointcommission.org/standards/national-patient-safety-goals/
- CDC Clinical Safety: Injection Safety: https://www.cdc.gov/injection-safety/hcp/clinical-safety/index.html
- CDC Hand Hygiene: https://www.cdc.gov/hand-hygiene/
- USP General Chapter 797: https://www.usp.org/compounding/general-chapter-797
- USP General Chapter 800: https://www.usp.org/compounding/general-chapter-800
- FDA Human Drug Compounding: https://www.fda.gov/drugs/human-drug-compounding
- NIOSH 2024 List Of Hazardous Drugs In Healthcare Settings: https://www.cdc.gov/niosh/docs/2025-103/default.html
- MedlinePlus Anesthesia: https://medlineplus.gov/anesthesia.html
- MedlinePlus Pain: https://medlineplus.gov/pain.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- FDA Opioid Medications: https://www.fda.gov/drugs/information-drug-class/opioid-medications
- FDA Naloxone: https://www.fda.gov/drugs/postmarket-drug-safety-information-patients-and-providers/naloxone-drugfacts
- FDA Disposal Of Unused Medicines: https://www.fda.gov/drugs/safe-disposal-medicines/disposal-unused-medicines-what-you-should-know
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 143 - Radiology and interventional imaging pharmacy, contrast medications, sedation handoffs, device supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows

Official and primary sources used for ACR contrast guidance, RadiologyInfo contrast/radiation safety, FDA medical imaging/MRI/device/recall/MedWatch contexts, Medicare diagnostic and outpatient coverage, HealthCare.gov prior authorization, NIDDK/MedlinePlus kidney failure context, MedlinePlus anesthesia/drug reactions/drug information, DailyMed, RxNorm, HHS HIPAA, and Twilio messaging contexts.

- ACR Manual On Contrast Media: https://www.acr.org/Clinical-Resources/Contrast-Manual
- RadiologyInfo Contrast Materials: https://www.radiologyinfo.org/en/info/safety-contrast
- RadiologyInfo Radiation Dose: https://www.radiologyinfo.org/en/info/safety-xray
- FDA Medical Imaging: https://www.fda.gov/radiation-emitting-products/medical-imaging
- FDA MRI Safety: https://www.fda.gov/radiation-emitting-products/mri-magnetic-resonance-imaging/mri-safety
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- Medicare Diagnostic Non-Laboratory Tests: https://www.medicare.gov/coverage/diagnostic-non-laboratory-tests
- Medicare Clinical Laboratory Tests: https://www.medicare.gov/coverage/clinical-laboratory-tests
- Medicare Outpatient Hospital Services: https://www.medicare.gov/coverage/outpatient-hospital-services
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- MedlinePlus Kidney Failure: https://medlineplus.gov/kidneyfailure.html
- NIDDK Kidney Failure: https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure
- MedlinePlus Anesthesia: https://medlineplus.gov/anesthesia.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 144 - Dialysis center pharmacy, renal medications, vascular access supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows

Official and primary sources used for Medicare dialysis services/supplies, ESRD and Part D; CMS ESRD conditions-for-coverage; CDC dialysis safety; NIDDK hemodialysis, peritoneal dialysis, anemia in CKD, mineral/bone disorder and kidney failure; MedlinePlus dialysis, kidney failure, lab tests and drug information; DailyMed; RxNorm; FDA Medication Guides, MedWatch, recalls and medical devices; HealthCare.gov prior authorization; HHS HIPAA; and Twilio messaging contexts.

- Medicare Dialysis Services And Supplies: https://www.medicare.gov/coverage/dialysis-services-supplies
- Medicare End-Stage Renal Disease: https://www.medicare.gov/basics/end-stage-renal-disease
- CMS ESRD Conditions For Coverage: https://www.cms.gov/medicare/provider-enrollment-and-certification/certificationandcomplianc/esrd
- CDC Dialysis Safety: https://www.cdc.gov/dialysis-safety/
- NIDDK Hemodialysis: https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/hemodialysis
- NIDDK Peritoneal Dialysis: https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure/peritoneal-dialysis
- NIDDK Anemia In Chronic Kidney Disease: https://www.niddk.nih.gov/health-information/kidney-disease/anemia
- NIDDK Mineral And Bone Disorder In Chronic Kidney Disease: https://www.niddk.nih.gov/health-information/kidney-disease/mineral-bone-disorder
- NIDDK Kidney Failure: https://www.niddk.nih.gov/health-information/kidney-disease/kidney-failure
- MedlinePlus Dialysis: https://medlineplus.gov/dialysis.html
- MedlinePlus Kidney Failure: https://medlineplus.gov/kidneyfailure.html
- MedlinePlus Lab Tests: https://medlineplus.gov/lab-tests/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 145 - Infusion center pharmacy, biologics, chemotherapy support medications, infusion pumps, benefits, authorization, adverse-event, patient messaging, and recall workflows

Official and primary sources used for NCI chemotherapy, immunotherapy, cancer drugs and treatment side effects; FDA biosimilars, Drugs@FDA, REMS, device, MedWatch and recall contexts; Medicare chemotherapy, infusion pump, home infusion and Part D coverage; CMS home infusion; USP 797/800; current NIOSH hazardous-drug list; DailyMed; RxNorm; MedlinePlus drug information; HealthCare.gov prior authorization; HHS HIPAA; and Twilio messaging contexts.

- NCI Chemotherapy: https://www.cancer.gov/about-cancer/treatment/types/chemotherapy
- NCI Immunotherapy: https://www.cancer.gov/about-cancer/treatment/types/immunotherapy
- NCI Cancer Drugs: https://www.cancer.gov/about-cancer/treatment/drugs
- NCI Cancer Treatment Side Effects: https://www.cancer.gov/about-cancer/treatment/side-effects
- FDA Biosimilars: https://www.fda.gov/drugs/biosimilars
- Drugs@FDA: https://www.accessdata.fda.gov/scripts/cder/daf/
- FDA Risk Evaluation And Mitigation Strategies: https://www.accessdata.fda.gov/scripts/cder/rems/index.cfm
- Medicare Chemotherapy Coverage: https://www.medicare.gov/coverage/chemotherapy
- Medicare Infusion Pumps And Supplies: https://www.medicare.gov/coverage/infusion-pumps-supplies
- Medicare Home Infusion Therapy Services And Supplies: https://www.medicare.gov/coverage/home-infusion-therapy-services-supplies
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- CMS Home Infusion Therapy Services: https://www.cms.gov/medicare/payment/fee-for-service-providers/home-infusion-therapy
- AHRQ Medication Reconciliation: https://psnet.ahrq.gov/primer/medication-reconciliation
- USP General Chapter 797: https://www.usp.org/compounding/general-chapter-797
- USP General Chapter 800: https://www.usp.org/compounding/general-chapter-800
- NIOSH 2024 List Of Hazardous Drugs In Healthcare Settings: https://www.cdc.gov/niosh/docs/2025-103/default.html
- CDC Clinical Safety: Injection Safety: https://www.cdc.gov/injection-safety/hcp/clinical-safety/index.html
- FDA Human Drug Compounding: https://www.fda.gov/drugs/human-drug-compounding
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- FDA Medication Guides: https://www.fda.gov/drugs/drug-safety-and-availability/medication-guides
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 146 - Home infusion pharmacy, parenteral nutrition, line care supplies, benefits, authorization, adverse-event, patient messaging, and recall workflows

Official and primary sources used for Medicare home infusion, infusion pumps, durable medical equipment, home health services; CMS home infusion and coverage database contexts; USP 797/800; FDA compounding, medication errors, MedWatch, devices and recalls; DailyMed; RxNorm; MedlinePlus drug information/reactions; CDC injection safety and NIOSH hazardous-drug context; AHRQ medication reconciliation; HealthCare.gov prior authorization; HHS HIPAA; and Twilio messaging contexts.

- Medicare Home Infusion Therapy Services And Supplies: https://www.medicare.gov/coverage/home-infusion-therapy-services-supplies
- CMS Home Infusion Therapy Services: https://www.cms.gov/medicare/payment/fee-for-service-providers/home-infusion-therapy
- Medicare Infusion Pumps And Supplies: https://www.medicare.gov/coverage/infusion-pumps-supplies
- Medicare Durable Medical Equipment Coverage: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- CMS Medicare Coverage Database: https://www.cms.gov/medicare-coverage-database/
- Medicare Home Health Services: https://www.medicare.gov/coverage/home-health-services
- USP General Chapter 797: https://www.usp.org/compounding/general-chapter-797
- USP General Chapter 800: https://www.usp.org/compounding/general-chapter-800
- FDA Human Drug Compounding: https://www.fda.gov/drugs/human-drug-compounding
- FDA Medication Errors Related To CDER-Regulated Drug Products: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- CDC Clinical Safety: Injection Safety: https://www.cdc.gov/injection-safety/hcp/clinical-safety/index.html
- NIOSH 2024 List Of Hazardous Drugs In Healthcare Settings: https://www.cdc.gov/niosh/docs/2025-103/default.html
- AHRQ Medication Reconciliation: https://psnet.ahrq.gov/primer/medication-reconciliation
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 147 - Long-term care pharmacy, skilled nursing medication management, transitions of care, benefits, authorization, adverse-event, patient messaging, and recall workflows

Official and primary sources used for CMS nursing homes, SNF PPS, MDS technical information, Medicare skilled nursing facility care and Care Compare nursing home resources, Medicare Part D, AHRQ medication reconciliation, CDC medication safety, FDA drug safety, medication errors, MedWatch and recalls, DailyMed, RxNorm, MedlinePlus, HealthCare.gov prior authorization and appeals, HHS HIPAA, and Twilio messaging contexts.

- CMS Nursing Homes: https://www.cms.gov/medicare/health-safety-standards/quality-safety-oversight-general-information/nursing-homes
- Medicare Skilled Nursing Facility Care: https://www.medicare.gov/coverage/skilled-nursing-facility-care
- CMS Skilled Nursing Facility PPS: https://www.cms.gov/medicare/payment/prospective-payment-systems/skilled-nursing-facility-snf
- CMS Minimum Data Set Technical Information: https://www.cms.gov/medicare/quality/nursing-home-improvement/minimum-data-set-technical-information
- Medicare Care Compare Nursing Home Resources: https://www.medicare.gov/care-compare/resources/nursing-home/overall-star-rating
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- AHRQ Medication Reconciliation: https://psnet.ahrq.gov/primer/medication-reconciliation
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- FDA Drug Safety And Availability: https://www.fda.gov/drugs/drug-safety-and-availability
- FDA Medication Errors Related To CDER-Regulated Drug Products: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 148 - Hospice pharmacy, palliative medication management, comfort-kit operations, benefits, authorization, adverse-event, patient messaging, and recall workflows

Official and primary sources used for Medicare hospice care and Part D, CMS hospice oversight and quality reporting, NCI palliative and end-of-life care, AHRQ medication reconciliation, CDC medication safety, FDA drug safety, medication errors, MedWatch and recalls, DailyMed, RxNorm, MedlinePlus, HealthCare.gov prior authorization and appeals, HHS HIPAA, and Twilio messaging contexts.

- Medicare Hospice Care: https://www.medicare.gov/coverage/hospice-care
- CMS Hospices: https://www.cms.gov/medicare/health-safety-standards/quality-safety-oversight-general-information/hospices
- CMS Hospice Quality Reporting Program: https://www.cms.gov/medicare/quality/hospice
- Medicare Drug Coverage Part D: https://www.medicare.gov/drug-coverage-part-d
- NCI Palliative Care In Cancer: https://www.cancer.gov/about-cancer/advanced-cancer/care-choices/palliative-care-fact-sheet
- NCI End-Of-Life Care: https://www.cancer.gov/about-cancer/advanced-cancer/caregivers/planning/end-of-life-pdq
- AHRQ Medication Reconciliation: https://psnet.ahrq.gov/primer/medication-reconciliation
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- FDA Drug Safety And Availability: https://www.fda.gov/drugs/drug-safety-and-availability
- FDA Medication Errors Related To CDER-Regulated Drug Products: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 149 - Home health medication management, nursing visits, durable medical equipment, benefits, authorization, adverse-event, patient messaging, and recall workflows

Official and primary sources used for Medicare home health services, durable medical equipment, home infusion and infusion pumps; CMS home health agencies, quality reporting, home health PPS and Medicare Coverage Database; AHRQ medication reconciliation; CDC medication and injection safety; FDA medication errors, MedWatch, medical devices and recalls; DailyMed; RxNorm; MedlinePlus; HealthCare.gov prior authorization; HHS HIPAA; and Twilio messaging contexts.

- Medicare Home Health Services: https://www.medicare.gov/coverage/home-health-services
- CMS Home Health Agencies: https://www.cms.gov/medicare/health-safety-standards/quality-safety-oversight-general-information/home-health-agencies
- CMS Home Health Quality Reporting Program: https://www.cms.gov/medicare/quality/home-health
- CMS Home Health PPS: https://www.cms.gov/medicare/payment/prospective-payment-systems/home-health
- Medicare Durable Medical Equipment Coverage: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- CMS Medicare Coverage Database: https://www.cms.gov/medicare-coverage-database/
- Medicare Home Infusion Therapy Services And Supplies: https://www.medicare.gov/coverage/home-infusion-therapy-services-supplies
- Medicare Infusion Pumps And Supplies: https://www.medicare.gov/coverage/infusion-pumps-supplies
- AHRQ Medication Reconciliation: https://psnet.ahrq.gov/primer/medication-reconciliation
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- CDC Clinical Safety: Injection Safety: https://www.cdc.gov/injection-safety/hcp/clinical-safety/index.html
- FDA Medication Errors Related To CDER-Regulated Drug Products: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 150 - Remote patient monitoring medication management, connected devices, benefits, authorization, adverse-event, patient messaging, and recall workflows

Official and primary sources used for Medicare telehealth, chronic care management and DME; CMS Medicare Coverage Database; FDA digital health, medical devices, MAUDE, device advice, device recalls, MedWatch, medication errors, drug recalls and safety alerts; HealthIT.gov privacy/security/HIPAA; HHS HIPAA; NIST Privacy Framework; DailyMed; RxNorm; MedlinePlus; CDC medication safety; HealthCare.gov prior authorization; and Twilio messaging contexts.

- Medicare Telehealth: https://www.medicare.gov/coverage/telehealth
- Medicare Chronic Care Management Services: https://www.medicare.gov/coverage/chronic-care-management-services
- Medicare Durable Medical Equipment Coverage: https://www.medicare.gov/coverage/durable-medical-equipment-dme-coverage
- CMS Medicare Coverage Database: https://www.cms.gov/medicare-coverage-database/
- FDA Digital Health Center Of Excellence: https://www.fda.gov/medical-devices/digital-health-center-excellence
- FDA Medical Devices: https://www.fda.gov/medical-devices
- FDA MAUDE Adverse Event Report Database: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfmaude/search.cfm
- FDA Device Advice: https://www.fda.gov/medical-devices/device-advice-comprehensive-regulatory-assistance
- FDA Medical Device Recalls: https://www.fda.gov/medical-devices/medical-device-recalls
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Medication Errors Related To CDER-Regulated Drug Products: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- HealthIT.gov Privacy, Security, And HIPAA: https://www.healthit.gov/topic/privacy-security-and-hipaa
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- NIST Privacy Framework: https://www.nist.gov/privacy-framework
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 151 - Telehealth medication management, virtual visits, e-prescribing, benefits, authorization, adverse-event, patient messaging, and recall workflows

Official and primary sources used for Medicare telehealth and chronic care management; HHS telehealth and telehealth policy; HealthIT.gov interoperability, certification, privacy, security, and HIPAA; HHS HIPAA; Federal Register/DEA EPCS rule context; FDA medication errors, MedWatch, drug recalls, and safety alerts; DailyMed; RxNorm; MedLinePlus; CDC medication safety; HealthCare.gov prior authorization and appeals; Twilio messaging; and NIST privacy context.

- Medicare Telehealth: https://www.medicare.gov/coverage/telehealth
- HHS Telehealth: https://telehealth.hhs.gov/
- HHS Telehealth Policy: https://telehealth.hhs.gov/providers/telehealth-policy
- HealthIT.gov Interoperability: https://www.healthit.gov/topic/interoperability
- Health IT Certification Program: https://www.healthit.gov/topic/certification-ehrs/certification-health-it
- HealthIT.gov Privacy, Security, And HIPAA: https://www.healthit.gov/topic/privacy-security-and-hipaa
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Federal Register DEA Electronic Prescriptions For Controlled Substances: https://www.federalregister.gov/documents/2010/03/31/2010-6687/electronic-prescriptions-for-controlled-substances
- FDA Medication Errors Related To CDER-Regulated Drug Products: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- Medicare Chronic Care Management Services: https://www.medicare.gov/coverage/chronic-care-management-services
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
- NIST Privacy Framework: https://www.nist.gov/privacy-framework

## Batch 152 - Retail clinic and urgent care medication management

Official and primary sources used for Medicare urgently needed care and FQHC coverage; CMS place-of-service codes; CDC outpatient antibiotic prescribing, sepsis, respiratory viruses, vaccine information statements, and medication safety; VAERS; FDA medication errors, MedWatch, recalls and safety alerts; DailyMed; RxNorm; MedLinePlus; HealthCare.gov prior authorization and appeals; HHS HIPAA; and Twilio messaging contexts.

- Medicare Urgently Needed Care: https://www.medicare.gov/coverage/urgently-needed-care
- Medicare Federally Qualified Health Center Services: https://www.medicare.gov/coverage/federally-qualified-health-center-services
- CMS Place Of Service Code Sets: https://www.cms.gov/medicare/coding-billing/place-of-service-codes/code-sets
- CDC Outpatient Antibiotic Prescribing And Use: https://www.cdc.gov/antibiotic-use/hcp/clinical-care/index.html
- CDC Sepsis: https://www.cdc.gov/sepsis/
- CDC Respiratory Viruses: https://www.cdc.gov/respiratory-viruses/
- CDC Current Vaccine Information Statements: https://www.cdc.gov/vaccines/hcp/current-vis/index.html
- VAERS: https://vaers.hhs.gov/
- FDA Medication Errors Related To CDER-Regulated Drug Products: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 153 - Occupational health clinic workplace injury and testing

Official and primary sources used for OSHA recordkeeping, bloodborne pathogens, hazard communication, respiratory protection, occupational noise, and heat exposure; CDC/NIOSH and hierarchy of controls; DOT drug and alcohol testing; SAMHSA drug-free workplace; EEOC employee medical examinations; DOL OWCP; CDC respiratory viruses and vaccine information statements; VAERS; FDA medication errors, MedWatch, recalls and safety alerts; DailyMed; RxNorm; MedlinePlus; HHS HIPAA; and Twilio messaging contexts.

- OSHA Recordkeeping: https://www.osha.gov/recordkeeping
- OSHA Bloodborne Pathogens: https://www.osha.gov/bloodborne-pathogens
- OSHA Hazard Communication: https://www.osha.gov/hazcom
- OSHA Respiratory Protection: https://www.osha.gov/respiratory-protection
- OSHA Occupational Noise Exposure: https://www.osha.gov/noise
- OSHA Occupational Heat Exposure: https://www.osha.gov/heat-exposure
- CDC NIOSH: https://www.cdc.gov/niosh/
- CDC NIOSH Hierarchy Of Controls: https://www.cdc.gov/niosh/topics/hierarchy/default.html
- DOT Office Of Drug And Alcohol Policy And Compliance: https://www.transportation.gov/odapc
- SAMHSA Drug-Free Workplace Programs: https://www.samhsa.gov/substance-use/drug-free-workplace
- EEOC Disability-Related Inquiries And Medical Examinations Of Employees: https://www.eeoc.gov/laws/guidance/enforcement-guidance-disability-related-inquiries-and-medical-examinations-employees
- DOL Office Of Workers' Compensation Programs: https://www.dol.gov/agencies/owcp
- CDC Respiratory Viruses: https://www.cdc.gov/respiratory-viruses/
- CDC Current Vaccine Information Statements: https://www.cdc.gov/vaccines/hcp/current-vis/index.html
- VAERS: https://vaers.hhs.gov/
- FDA Medication Errors Related To CDER-Regulated Drug Products: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 154 - School health clinic student injury immunization testing and family messaging

Official and primary sources used for CDC Healthy Schools, CDC HEADS UP, CMS Medicaid school-based services guidance, FERPA, HHS HIPAA, CDC immunization schedules, VIS, VFC, respiratory viruses and medication safety, VAERS, FDA medication errors, MedWatch, drug recalls and safety alerts, DailyMed, RxNorm, MedlinePlus, and Twilio messaging contexts.

- CDC Healthy Schools: https://www.cdc.gov/healthy-schools/about/index.html
- CDC HEADS UP: https://www.cdc.gov/heads-up/
- CMS Medicaid School-Based Services Guidance: https://www.medicaid.gov/federal-policy-guidance/downloads/smd23006.pdf
- FERPA: https://studentprivacy.ed.gov/ferpa
- Eligible Student Guide To FERPA: https://studentprivacy.ed.gov/resources/eligible-student-guide-family-educational-rights-and-privacy-act-ferpa
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- CDC Immunization Schedules: https://www.cdc.gov/vaccines/hcp/imz-schedules/index.html
- CDC Current Vaccine Information Statements: https://www.cdc.gov/vaccines/hcp/current-vis/index.html
- CDC Vaccines For Children Program: https://www.cdc.gov/vaccines-for-children/
- CDC Respiratory Viruses: https://www.cdc.gov/respiratory-viruses/
- CDC Medication Safety Program: https://www.cdc.gov/medication-safety/
- VAERS: https://vaers.hhs.gov/
- FDA Medication Errors Related To CDER-Regulated Drug Products: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 155 - College campus health clinic student injury immunization testing and messaging

Official and primary sources used for CDC STI clinical guidance, contraception, meningococcal vaccines and risk factors, HEADS UP, immunization schedules, VIS, and respiratory viruses; Department of Education campus security and FERPA; HHS HIPAA; SAMHSA 988 and Find Help; VAERS; FDA medication errors, MedWatch, drug recalls and safety alerts; DailyMed; RxNorm; MedlinePlus; HealthCare.gov authorization and appeals; and Twilio messaging contexts.

- CDC STI Clinical Guidance: https://www.cdc.gov/sti/hcp/clinical-guidance/index.html
- CDC Contraception: https://www.cdc.gov/contraception/
- CDC Meningococcal Vaccines: https://www.cdc.gov/meningococcal/vaccines/index.html
- CDC Meningococcal Risk Factors: https://www.cdc.gov/meningococcal/about/risk-factors.html
- Department Of Education Campus Security: https://www.ed.gov/teaching-and-administration/safe-learning-environments/school-safety-and-security/campus-security
- FERPA: https://studentprivacy.ed.gov/ferpa
- Eligible Student Guide To FERPA: https://studentprivacy.ed.gov/resources/eligible-student-guide-family-educational-rights-and-privacy-act-ferpa
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- SAMHSA 988: https://www.samhsa.gov/mental-health/988
- SAMHSA Find Help: https://www.samhsa.gov/find-help
- CDC HEADS UP: https://www.cdc.gov/heads-up/
- CDC Immunization Schedules: https://www.cdc.gov/vaccines/hcp/imz-schedules/index.html
- CDC Current Vaccine Information Statements: https://www.cdc.gov/vaccines/hcp/current-vis/index.html
- CDC Respiratory Viruses: https://www.cdc.gov/respiratory-viruses/
- VAERS: https://vaers.hhs.gov/
- FDA Medication Errors Related To CDER-Regulated Drug Products: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 156 - Correctional health medication intake injury testing and reentry

Official and primary sources used for BOP medical care, mental health, substance abuse treatment, and reentry; CDC correctional health and respiratory viruses; PREA Resource Center; HealthCare.gov incarcerated people, special enrollment, prior authorization and appeals; SAMHSA treatment, 988 and Find Help; HHS HIPAA; FDA medication errors, MedWatch, drug recalls and safety alerts; DailyMed; RxNorm; MedlinePlus; and Twilio messaging contexts.

- BOP Medical Care: https://www.bop.gov/inmates/custody_and_care/medical_care.jsp
- BOP Mental Health: https://www.bop.gov/inmates/custody_and_care/mental_health.jsp
- BOP Substance Abuse Treatment: https://www.bop.gov/inmates/custody_and_care/substance_abuse_treatment.jsp
- BOP Reentry: https://www.bop.gov/inmates/custody_and_care/reentry.jsp
- CDC Correctional Health: https://www.cdc.gov/correctional-health/about/index.html
- National PREA Resource Center: https://www.prearesourcecenter.org
- HealthCare.gov Coverage For Incarcerated People: https://www.healthcare.gov/incarcerated-people/
- HealthCare.gov Special Enrollment Period: https://www.healthcare.gov/coverage-outside-open-enrollment/special-enrollment-period/
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- SAMHSA Substance Use Treatment Options: https://www.samhsa.gov/substance-use/treatment/options
- SAMHSA 988: https://www.samhsa.gov/mental-health/988
- SAMHSA Find Help: https://www.samhsa.gov/find-help
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- FDA Medication Errors Related To CDER-Regulated Drug Products: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- CDC Respiratory Viruses: https://www.cdc.gov/respiratory-viruses/
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 157 - Community reentry health medication continuity benefits housing transportation and recall

Official and primary sources used for BOP reentry; HealthCare.gov incarcerated people, special enrollment, prior authorization and appeals; CMS Medicaid reentry guidance PDFs; HUD Housing Choice Voucher and Continuum of Care; SAMHSA treatment, 988 and Find Help; HHS HIPAA; FDA medication errors, MedWatch, drug recalls and safety alerts; DailyMed; RxNorm; MedlinePlus; and Twilio messaging contexts.

- BOP Reentry: https://www.bop.gov/inmates/custody_and_care/reentry.jsp
- HealthCare.gov Coverage For Incarcerated People: https://www.healthcare.gov/incarcerated-people/
- HealthCare.gov Special Enrollment Period: https://www.healthcare.gov/coverage-outside-open-enrollment/special-enrollment-period/
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- CMS Medicaid Reentry SMD 23-003: https://www.medicaid.gov/federal-policy-guidance/downloads/smd23003.pdf
- CMS Medicaid Reentry SMD 23-004: https://www.medicaid.gov/federal-policy-guidance/downloads/smd23004.pdf
- HUD Housing Choice Voucher Program: https://www.hud.gov/topics/housing_choice_voucher_program_section_8
- HUD Continuum Of Care Program: https://www.hud.gov/program_offices/comm_planning/coc
- SAMHSA Substance Use Treatment Options: https://www.samhsa.gov/substance-use/treatment/options
- SAMHSA 988: https://www.samhsa.gov/mental-health/988
- SAMHSA Find Help: https://www.samhsa.gov/find-help
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- FDA Medication Errors Related To CDER-Regulated Drug Products: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance

## Batch 158 - Homeless shelter health medication continuity benefits housing transportation and recall

Official and primary sources used for HUD CoC and HCV; HRSA Find a Health Center; SAMHSA homelessness programs, PATH, Find Help, 988 and treatment options; CMS NEMT; HealthCare.gov special enrollment, prior authorization and appeals; HHS HIPAA; FDA medication errors, MedWatch, drug recalls and safety alerts; DailyMed; RxNorm; MedlinePlus; and Twilio messaging contexts.

- HUD Continuum Of Care Program: https://www.hud.gov/program_offices/comm_planning/coc
- HUD Housing Choice Voucher Program: https://www.hud.gov/topics/housing_choice_voucher_program_section_8
- HRSA Find A Health Center: https://findahealthcenter.hrsa.gov/
- SAMHSA Homelessness Programs And Resources: https://www.samhsa.gov/communities/homelessness-programs-resources
- SAMHSA PATH Program: https://www.samhsa.gov/communities/homelessness-programs-resources/grants/path
- SAMHSA Find Help: https://www.samhsa.gov/find-help
- SAMHSA 988: https://www.samhsa.gov/mental-health/988
- SAMHSA Substance Use Treatment Options: https://www.samhsa.gov/substance-use/treatment/options
- CMS Non-Emergency Medical Transportation: https://www.cms.gov/medicare/medicaid-coordination/states/non-emergency-medical-transportation
- HealthCare.gov Special Enrollment Period: https://www.healthcare.gov/coverage-outside-open-enrollment/special-enrollment-period/
- HealthCare.gov Prior Authorization: https://www.healthcare.gov/glossary/prior-authorization/
- HealthCare.gov Appeal An Insurance Company Decision: https://www.healthcare.gov/appeal-insurance-company-decision/
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- FDA Medication Errors Related To CDER-Regulated Drug Products: https://www.fda.gov/drugs/drug-safety-and-availability/medication-errors-related-cder-regulated-drug-products
- FDA MedWatch: https://www.fda.gov/safety/medwatch-fda-safety-information-and-adverse-event-reporting-program
- FDA Drug Recalls: https://www.fda.gov/drugs/drug-safety-and-availability/drug-recalls
- FDA Recalls, Market Withdrawals, And Safety Alerts: https://www.fda.gov/safety/recalls-market-withdrawals-safety-alerts
- DailyMed: https://dailymed.nlm.nih.gov/dailymed/
- RxNorm: https://www.nlm.nih.gov/research/umls/rxnorm/
- MedlinePlus Drug Information: https://medlineplus.gov/druginformation.html
- MedlinePlus Drug Reactions: https://medlineplus.gov/drugreactions.html
- Twilio Messaging Compliance: https://www.twilio.com/docs/messaging/compliance
