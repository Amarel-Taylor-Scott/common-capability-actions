# Workflow Patterns

Recurring durable workflow shapes now span infrastructure workflows and public
business-automation templates.

- event route to queue/function/workflow
- retry with bounded backoff
- DLQ and replay
- human approval pause/resume
- scheduled refresh plus report generation
- document intake, dispatch, extraction, and review
- long-running multi-step task with receipts
- lead capture, enrichment, and CRM update
- support-channel intake to ticket systems
- invoice extraction, approval, reminder, and escalation
- failed-payment recovery
- document upload to RAG index and query surface
- sales outreach drafting with approval before send
- spreadsheet record transformation
- social content generation and publishing
- external API retry/backoff with alerting

## Batch 3 Business Automation Slice

New actions added: 20.

The strongest new Teleon candidates are:

| Action | Score | Why it matters |
| --- | ---: | --- |
| `workflow.api_retry_backoff_alert` | 49 | General-purpose reliability wrapper for brittle external APIs. |
| `workflow.invoice_lifecycle_reminders` | 48 | High-frequency finance workflow with scheduling, escalation, and receipts. |
| `workflow.payment_failure_recovery` | 48 | Revenue-impacting workflow with clear state transitions and audit needs. |
| `workflow.support_ticket_from_slack` | 47 | Common support bridge from chat intake to ticket systems. |
| `workflow.invoice_extract_approval` | 47 | Strong fit for document extraction plus human approval gates. |
| `workflow.spreadsheet_record_transform` | 47 | Local/demo-friendly data transform action that appears across teams. |
| `workflow.template_source_registry` | 46 | Catalog-management primitive for continuously mining template ecosystems. |
| `workflow.lead_capture_to_crm` | 45 | Common GTM workflow with dedupe and CRM write requirements. |

## Runtime Mapping

Most public workflow templates collapse into the same Teleon runtime choices:

- `durable_workflow` for multi-step business state machines.
- `queue_worker` for enrichment, classification, extraction, and notification.
- `cron_worker` for reminders, refreshes, daily analytics, and escalations.
- `cloud_function` for webhooks and short stateless transforms.
- `k8s_job` or `cloud_run_job` for batch transforms and large document runs.
- `human_review` for outreach sends, invoice approval, refunds, and social posts.

## Source Families

Primary sources used for this batch:

- n8n workflow-template documentation and public template pages.
- Zapier public template catalog and representative lead templates.
- Existing durable-workflow sources from Dapr for runtime framing.

Specific templates covered lead enrichment, support ticket creation, invoice
processing, invoice reminders, payment-failure recovery, document RAG, sales
outreach, social publishing, spreadsheet transforms, and API retry/backoff.

## Teleon Takeaway

Public workflow-template catalogs are a useful discovery surface for
CapabilityTask candidates, but the template itself is not the product. The
Teleon value is the stable contract: typed input/output, runtime policy,
idempotency, retry/DLQ strategy, receipts, human approval boundaries, and an
evidence path for promotion.
