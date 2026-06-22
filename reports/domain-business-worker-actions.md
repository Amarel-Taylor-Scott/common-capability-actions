# Domain Business Worker Actions

Batch completed: `2026-06-09T16:19:43Z`

This batch expands the catalog from generic worker/runtime patterns into
domain-specific business actions for finance/accounting, legal operations,
healthcare administration, logistics/trade, customer support, and GTM systems.

The core finding is that domain workers should be standardized as receipt-backed
CapabilityActions before any agent is allowed to mutate financial records,
healthcare scopes, legal workflows, support tickets, CRM objects, or customs
artifacts.

## Sources Searched

- Stripe webhooks, billing webhook guidance, and dispute docs.
- QuickBooks Online webhooks and invoice API docs.
- Xero webhooks and invoice API docs.
- Plaid Transactions, `/transactions/sync`, and webhook docs.
- Docusign Connect and envelope API docs.
- Clio API reference for practice-management records.
- SEC EDGAR API docs for public filing monitoring.
- OFAC Sanctions List Service docs.
- HL7 FHIR Appointment, Slot, Schedule, Claim, and ExplanationOfBenefit docs.
- CMS Blue Button and SMART App Launch scope docs.
- Zendesk webhooks and ticket API docs.
- Intercom conversation and webhook docs.
- HubSpot CRM Associations v4 and contacts docs.
- Salesforce Lead object and REST upsert docs.
- EasyPost tracker docs and Shippo tracking webhook docs.
- USITC HTS information and HTS REST endpoint.
- CBP ACE and CATAIR entry-summary guidance.

## New Actions Added

| Action | Score | Category | Runtime | Why |
| --- | --- | --- | --- | --- |
| `finance.invoice_event_reconcile` | 50 | finance_accounting | cloud_function | Normalize invoice lifecycle events from billing and accounting systems into a receipt-backed payment state. |
| `finance.payment_failure_dunning_state` | 48 | finance_accounting | durable_workflow | Classify failed payment and invoice events into retry, customer-notification, pause, or human-review dunning states. |
| `finance.transaction_delta_sync` | 49 | finance_accounting | cron_worker | Ingest financial transaction additions, modifications, and removals using cursor-based deltas and webhook triggers. |
| `finance.dispute_evidence_pack` | 47 | finance_accounting | durable_workflow | Collect charge, invoice, fulfillment, communication, and policy evidence into a reviewable dispute-response packet. |
| `legal.esignature_envelope_status_sync` | 48 | legal_ops | cloud_function | Normalize eSignature envelope webhook events into signer, status, deadline, and evidence receipts. |
| `legal.matter_record_webhook_sync` | 44 | legal_ops | cloud_function | Sync legal matter, contact, document, or task changes from practice-management systems into source-backed work queues. |
| `legal.public_filing_monitor` | 48 | legal_ops | cron_worker | Monitor official filing APIs for new submissions, facts, or frames and emit citation-ready filing receipts. |
| `compliance.sanctions_source_refresh_match` | 50 | security_compliance | cron_worker | Refresh official sanctions-list data and run auditable candidate matching with review queues for possible hits. |
| `healthcare.fhir_appointment_slot_check` | 46 | healthcare_admin | cloud_function | Check FHIR schedule, slot, and appointment resources for availability state and booking evidence. |
| `healthcare.eob_claim_ingest_normalize` | 47 | healthcare_admin | queue_worker | Normalize claim and ExplanationOfBenefit data into patient/accounting/admin review packets with source handles. |
| `healthcare.smart_fhir_scope_gate` | 49 | security_compliance | local_function | Validate requested SMART-on-FHIR scopes against purpose, actor, patient/context, and least-privilege policy. |
| `logistics.tracking_status_webhook_normalize` | 49 | logistics_trade_customs | cloud_function | Normalize carrier/package tracking updates from shipping APIs into stable shipment status events. |
| `logistics.delivery_exception_alert` | 46 | notification_alerting | queue_worker | Detect stalled, failed, returned, delayed, or exception shipment statuses and route notifications or review tasks. |
| `trade.hts_code_source_refresh` | 48 | logistics_trade_customs | cron_worker | Refresh official Harmonized Tariff Schedule data and emit source-versioned HTS lookup receipts. |
| `trade.ace_entry_summary_status_pack` | 43 | logistics_trade_customs | local_job | Package ACE/CATAIR entry-summary status evidence into reviewable customs operations receipts. |
| `support.ticket_webhook_triage_route` | 48 | customer_support | cloud_function | Normalize ticket events and route them to queues, assignees, priority lanes, or automation candidates with receipts. |
| `support.conversation_status_sync` | 46 | customer_support | cloud_function | Sync conversation open, assigned, replied, closed, and satisfaction states into compact agent context. |
| `support.sla_escalation_evidence_pack` | 44 | customer_support | cron_worker | Build escalation packets from ticket timestamps, priority, customer tier, policy, and response history. |
| `gtm.crm_association_reconcile` | 49 | sales_marketing_ops | queue_worker | Reconcile contacts, companies, deals, tickets, and custom-object relationships using CRM association APIs. |
| `gtm.lead_duplicate_preflight` | 47 | sales_marketing_ops | local_function | Check candidate leads against CRM records, external IDs, email domains, and duplicate policy before creation or outreach. |

## Top Teleon Candidates

- `compliance.sanctions_source_refresh_match`
- `finance.invoice_event_reconcile`
- `finance.transaction_delta_sync`
- `healthcare.smart_fhir_scope_gate`
- `logistics.tracking_status_webhook_normalize`
- `gtm.crm_association_reconcile`
- `legal.public_filing_monitor`
- `trade.hts_code_source_refresh`
- `support.ticket_webhook_triage_route`

## Runtime Decomposition

- `cloud_function`: webhook intake, source callbacks, lightweight policy gates.
- `queue_worker`: idempotent reconciliation, batch status mapping, duplicate suppression.
- `cron_worker`: official source refresh, public filing monitor, HTS refresh.
- `durable_workflow`: dispute packets, dunning state, SLA escalation, approval waits.
- `human_review`: financial mutation, PHI movement, legal action, sanctions ambiguity, customs filing.

## Quarantine Items Added

- automatic collections, refunds, payment retries, or subscription changes without approval
- PHI or claims data movement without authorization, consent, or BAA review
- sanctions match auto-clear or auto-block without human review
- legal advice, filing, or signature routing without attorney or customer approval
- tariff classification or customs filing without broker or human review

## Honest Gaps

- No provider API was called.
- No API key, secret, paid API, cloud resource, container, or untrusted code was used.
- The entries are source-backed capability candidates, not live connectors.
- Healthcare, legal, financial, and trade actions require explicit review gates before production execution.

Next research slice: DevOps, security, and compliance worker actions across CI/CD, incident response, vulnerability management, audit evidence, and cloud posture.
