#!/usr/bin/env python3
"""Append Batch 7 domain business worker research artifacts.

This is an append-preserving batch updater for the side-agent catalog. It does
not install packages, call APIs, run cloud resources, or execute untrusted code.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T16:19:43Z"


SOURCES = [
    {
        "source_id": "stripe.webhooks",
        "title": "Receive Stripe events in your webhook endpoint",
        "url": "https://docs.stripe.com/webhooks",
        "publisher": "Stripe",
        "source_type": "official_docs",
        "notes": "Official Stripe webhook guide for receiving event JSON payloads and returning fast 2xx responses.",
    },
    {
        "source_id": "stripe.billing.subscriptions.webhooks",
        "title": "Use webhooks with subscriptions",
        "url": "https://docs.stripe.com/billing/subscriptions/webhooks",
        "publisher": "Stripe",
        "source_type": "official_docs",
        "notes": "Official Stripe Billing webhook event guidance for subscription and invoice lifecycle handling.",
    },
    {
        "source_id": "stripe.disputes",
        "title": "Disputes",
        "url": "https://docs.stripe.com/disputes",
        "publisher": "Stripe",
        "source_type": "official_docs",
        "notes": "Official Stripe disputes guide used for evidence-pack worker candidates.",
    },
    {
        "source_id": "quickbooks.webhooks",
        "title": "QuickBooks Online Webhooks",
        "url": "https://developer.intuit.com/app/developer/qbo/docs/develop/webhooks",
        "publisher": "Intuit",
        "source_type": "official_docs",
        "notes": "Official QuickBooks Online webhook docs for entity change callbacks.",
    },
    {
        "source_id": "quickbooks.invoice",
        "title": "QuickBooks Online Invoice API",
        "url": "https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/invoice",
        "publisher": "Intuit",
        "source_type": "official_docs",
        "notes": "Official QuickBooks invoice entity API reference.",
    },
    {
        "source_id": "xero.webhooks",
        "title": "Xero API webhooks",
        "url": "https://developer.xero.com/documentation/guides/webhooks/overview",
        "publisher": "Xero",
        "source_type": "official_docs",
        "notes": "Official Xero webhook overview for accounting event integration.",
    },
    {
        "source_id": "xero.invoices",
        "title": "Xero Accounting API invoices",
        "url": "https://developer.xero.com/documentation/api/accounting/invoices",
        "publisher": "Xero",
        "source_type": "official_docs",
        "notes": "Official Xero invoice API reference.",
    },
    {
        "source_id": "plaid.transactions",
        "title": "Plaid Transactions API",
        "url": "https://plaid.com/docs/api/products/transactions/",
        "publisher": "Plaid",
        "source_type": "official_docs",
        "notes": "Official Transactions API docs, including /transactions/sync and transaction webhooks.",
    },
    {
        "source_id": "plaid.webhooks",
        "title": "Plaid webhooks",
        "url": "https://plaid.com/docs/api/webhooks/",
        "publisher": "Plaid",
        "source_type": "official_docs",
        "notes": "Official Plaid webhook API reference.",
    },
    {
        "source_id": "docusign.connect",
        "title": "Docusign Connect webhooks",
        "url": "https://developers.docusign.com/platform/webhooks/connect/",
        "publisher": "Docusign",
        "source_type": "official_docs",
        "notes": "Official Docusign Connect webhook documentation.",
    },
    {
        "source_id": "docusign.envelopes",
        "title": "eSignature REST API Envelopes",
        "url": "https://developers.docusign.com/docs/esign-rest-api/reference/envelopes/envelopes/",
        "publisher": "Docusign",
        "source_type": "official_docs",
        "notes": "Official Docusign envelope status and envelope API reference.",
    },
    {
        "source_id": "clio.api",
        "title": "Clio API Reference",
        "url": "https://docs.developers.clio.com/api-reference/",
        "publisher": "Clio",
        "source_type": "official_docs",
        "notes": "Official Clio API reference for legal practice-management entities and webhooks.",
    },
    {
        "source_id": "sec.edgar.apis",
        "title": "EDGAR Application Programming Interfaces",
        "url": "https://www.sec.gov/search-filings/edgar-application-programming-interfaces",
        "publisher": "U.S. Securities and Exchange Commission",
        "source_type": "official_docs",
        "notes": "Official SEC EDGAR API index for submissions, company facts, frames, and XBRL data.",
    },
    {
        "source_id": "ofac.sanctions.list.service",
        "title": "Sanctions List Service",
        "url": "https://ofac.treasury.gov/sanctions-list-service",
        "publisher": "Office of Foreign Assets Control",
        "source_type": "official_docs",
        "notes": "Official OFAC Sanctions List Service used for sanctions refresh and match workflows.",
    },
    {
        "source_id": "hl7.fhir.appointment",
        "title": "FHIR Appointment Resource",
        "url": "https://hl7.org/fhir/R4/appointment.html",
        "publisher": "HL7",
        "source_type": "official_docs",
        "notes": "Official HL7 FHIR R4 Appointment resource.",
    },
    {
        "source_id": "hl7.fhir.slot",
        "title": "FHIR Slot Resource",
        "url": "https://hl7.org/fhir/R4/slot.html",
        "publisher": "HL7",
        "source_type": "official_docs",
        "notes": "Official HL7 FHIR R4 Slot resource.",
    },
    {
        "source_id": "hl7.fhir.schedule",
        "title": "FHIR Schedule Resource",
        "url": "https://hl7.org/fhir/R4/schedule.html",
        "publisher": "HL7",
        "source_type": "official_docs",
        "notes": "Official HL7 FHIR R4 Schedule resource.",
    },
    {
        "source_id": "hl7.fhir.claim",
        "title": "FHIR Claim Resource",
        "url": "https://hl7.org/fhir/R4/claim.html",
        "publisher": "HL7",
        "source_type": "official_docs",
        "notes": "Official HL7 FHIR R4 Claim resource.",
    },
    {
        "source_id": "hl7.fhir.explanationofbenefit",
        "title": "FHIR ExplanationOfBenefit Resource",
        "url": "https://hl7.org/fhir/R4/explanationofbenefit.html",
        "publisher": "HL7",
        "source_type": "official_docs",
        "notes": "Official HL7 FHIR R4 ExplanationOfBenefit resource.",
    },
    {
        "source_id": "cms.bluebutton.developers",
        "title": "CMS Blue Button 2.0 API Developers",
        "url": "https://bluebutton.cms.gov/developers/",
        "publisher": "Centers for Medicare & Medicaid Services",
        "source_type": "official_docs",
        "notes": "Official CMS Blue Button developer documentation for claims-related FHIR data.",
    },
    {
        "source_id": "smart.fhir.scopes",
        "title": "SMART App Launch scopes and launch context",
        "url": "https://build.fhir.org/ig/HL7/smart-app-launch/scopes-and-launch-context.html",
        "publisher": "HL7",
        "source_type": "official_docs",
        "notes": "Official SMART App Launch guidance for scopes and launch context.",
    },
    {
        "source_id": "zendesk.webhooks",
        "title": "Zendesk webhooks",
        "url": "https://developer.zendesk.com/documentation/webhooks/",
        "publisher": "Zendesk",
        "source_type": "official_docs",
        "notes": "Official Zendesk webhook documentation.",
    },
    {
        "source_id": "zendesk.tickets",
        "title": "Zendesk Tickets API",
        "url": "https://developer.zendesk.com/api-reference/ticketing/tickets/tickets/",
        "publisher": "Zendesk",
        "source_type": "official_docs",
        "notes": "Official Zendesk ticket API reference.",
    },
    {
        "source_id": "intercom.conversations",
        "title": "Intercom Conversations API",
        "url": "https://developers.intercom.com/docs/references/rest-api/api.intercom.io/conversations/conversation/",
        "publisher": "Intercom",
        "source_type": "official_docs",
        "notes": "Official Intercom conversation API reference.",
    },
    {
        "source_id": "intercom.webhooks",
        "title": "Intercom webhooks",
        "url": "https://developers.intercom.com/docs/references/rest-api/webhooks/webhook-models/",
        "publisher": "Intercom",
        "source_type": "official_docs",
        "notes": "Official Intercom webhook model reference.",
    },
    {
        "source_id": "hubspot.associations.v4",
        "title": "HubSpot CRM Associations v4",
        "url": "https://developers.hubspot.com/docs/guides/api/crm/associations/associations-v4",
        "publisher": "HubSpot",
        "source_type": "official_docs",
        "notes": "Official HubSpot Associations v4 guide for CRM relationship management.",
    },
    {
        "source_id": "hubspot.contacts.v3",
        "title": "HubSpot CRM Contacts API",
        "url": "https://developers.hubspot.com/docs/api-reference/crm-contacts-v3/guide",
        "publisher": "HubSpot",
        "source_type": "official_docs",
        "notes": "Official HubSpot contacts API guide.",
    },
    {
        "source_id": "salesforce.lead.object",
        "title": "Salesforce Lead object",
        "url": "https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_lead.htm",
        "publisher": "Salesforce",
        "source_type": "official_docs",
        "notes": "Official Salesforce Lead object reference.",
    },
    {
        "source_id": "salesforce.sobject.upsert",
        "title": "Salesforce REST API upsert",
        "url": "https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/resources_sobject_upsert.htm",
        "publisher": "Salesforce",
        "source_type": "official_docs",
        "notes": "Official Salesforce REST upsert guidance for duplicate-preflight style workers.",
    },
    {
        "source_id": "easypost.trackers",
        "title": "EasyPost Tracker API",
        "url": "https://docs.easypost.com/docs/trackers",
        "publisher": "EasyPost",
        "source_type": "official_docs",
        "notes": "Official EasyPost tracker API docs for shipment tracking and webhook-like status updates.",
    },
    {
        "source_id": "shippo.tracking.webhooks",
        "title": "Shippo tracking webhooks",
        "url": "https://docs.goshippo.com/docs/tracking/webhooks",
        "publisher": "Shippo",
        "source_type": "official_docs",
        "notes": "Official Shippo webhook guide for tracking updates.",
    },
    {
        "source_id": "usitc.hts",
        "title": "Harmonized Tariff Information",
        "url": "https://www.usitc.gov/harmonized_tariff_information",
        "publisher": "United States International Trade Commission",
        "source_type": "official_docs",
        "notes": "Official USITC HTS information page.",
    },
    {
        "source_id": "usitc.hts.reststop",
        "title": "HTS REST API base",
        "url": "https://hts.usitc.gov/reststop/",
        "publisher": "United States International Trade Commission",
        "source_type": "official_docs",
        "notes": "Official HTS REST API endpoint base used for source refresh candidates.",
    },
    {
        "source_id": "cbp.ace",
        "title": "Automated Commercial Environment",
        "url": "https://www.cbp.gov/trade/automated/ace",
        "publisher": "U.S. Customs and Border Protection",
        "source_type": "official_docs",
        "notes": "Official CBP ACE information page for trade automation workflows.",
    },
    {
        "source_id": "cbp.catair.entry.summary",
        "title": "CATAIR Entry Summary Create/Update",
        "url": "https://www.cbp.gov/document/guidance/catair-entry-summary-createupdate-v91",
        "publisher": "U.S. Customs and Border Protection",
        "source_type": "official_docs",
        "notes": "Official CBP CATAIR entry summary guidance for trade filing status/evidence workers.",
    },
]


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
        "finance.invoice_event_reconcile",
        "Invoice Event Reconcile",
        "finance_accounting",
        "Normalize invoice lifecycle events from billing and accounting systems into a receipt-backed payment state.",
        ["webhook_handler", "queue_worker", "durable_workflow", "cloud_function"],
        "Agents should not re-interpret invoice status events every run; they need a stable invoice-state adapter with receipts.",
        "InvoiceEventReconcileRequest.v1",
        "InvoiceEventReconcileReceipt.v1",
        ["cloud_function", "queue_worker", "durable_workflow", "k8s_job"],
        ["HTTP API", "webhook", "queue command", "MCP tool"],
        "verify_webhook_event_then_map_invoice_status_to_internal_state",
        "queue_for_accounting_review_when_source_status_or_customer_mapping_is_ambiguous",
        ["webhook_signature_or_source_validation_present", "invoice_id_present", "normalized_status_present", "source_event_receipt_written"],
        "source_system + event_id + invoice_id",
        "ack_fast_then_retry_state_update_with_backoff",
        "dead_letter_events_missing_invoice_or_customer_mapping",
        {"secrets_required": "depends_on_source_system", "forbidden": ["mark_invoice_paid_without_source_event", "mutate_accounting_records_without_policy", "drop_original_event"]},
        ["source_system", "event_id", "invoice_id", "customer_id", "normalized_status", "received_at", "handler_version"],
        ["OpenReceiptHub", "OpenToolsHub", "OpenStateHub", "OpenReconciliationHub"],
        50,
        [
            "https://docs.stripe.com/webhooks",
            "https://developer.intuit.com/app/developer/qbo/docs/develop/webhooks",
            "https://developer.xero.com/documentation/guides/webhooks/overview",
        ],
        "High-frequency billing/accounting worker across SaaS and services businesses.",
    ),
    action(
        "finance.payment_failure_dunning_state",
        "Payment Failure Dunning State",
        "finance_accounting",
        "Classify failed payment and invoice events into retry, customer-notification, pause, or human-review dunning states.",
        ["durable_workflow", "cloud_function", "queue_worker", "crm_workflow"],
        "Agents need a governed path for payment recovery rather than improvising financial communications or account changes.",
        "PaymentFailureDunningRequest.v1",
        "PaymentFailureDunningReceipt.v1",
        ["durable_workflow", "cloud_function", "queue_worker", "human_review"],
        ["webhook", "HTTP API", "dashboard action", "MCP tool"],
        "map_official_billing_event_to_policy_allowed_dunning_state",
        "human_review_for_account_pause_refund_or_collections_handoff",
        ["failed_payment_event_present", "retry_policy_recorded", "customer_message_policy_checked", "no_unapproved_financial_mutation"],
        "source_system + invoice_id + failure_event_id + dunning_policy_version",
        "retry_notification_or_task_creation_under_policy_budget",
        "dead_letter_repeated_failures_or_missing_customer_consent",
        {"secrets_required": "depends_on_billing_system", "forbidden": ["auto_refund_without_approval", "send_collections_notice_without_policy", "change_subscription_without_boundary_approval"]},
        ["invoice_id", "customer_id", "failure_reason", "dunning_state", "policy_version", "next_action_at"],
        ["OpenReceiptHub", "OpenReviewHub", "OpenStateHub", "OpenHardeningHub"],
        48,
        [
            "https://docs.stripe.com/billing/subscriptions/webhooks",
            "https://docs.stripe.com/webhooks",
            "https://developer.xero.com/documentation/api/accounting/invoices",
        ],
        "This extends earlier payment-failure workflow candidates with source-specific billing event receipts.",
    ),
    action(
        "finance.transaction_delta_sync",
        "Transaction Delta Sync",
        "finance_accounting",
        "Ingest financial transaction additions, modifications, and removals using cursor-based deltas and webhook triggers.",
        ["cron_worker", "queue_worker", "cloud_function", "durable_workflow"],
        "Agents should receive current transaction deltas instead of polling and reconciling financial history ad hoc.",
        "TransactionDeltaSyncRequest.v1",
        "TransactionDeltaSyncReceipt.v1",
        ["cron_worker", "queue_worker", "cloud_function", "k8s_job"],
        ["HTTP API", "schedule", "webhook", "SDK"],
        "use_source_cursor_to_fetch_incremental_transaction_changes",
        "restart_cursor_window_or_queue_review_on_pagination_mutation",
        ["cursor_present", "added_modified_removed_counts_recorded", "item_or_account_scope_recorded", "sync_receipt_written"],
        "provider + item_id + account_id + cursor_window",
        "retry_from_page_window_start_when_provider_requires_restart",
        "dead_letter_cursor_conflicts_or_authorization_errors",
        {"secrets_required": True, "forbidden": ["store_raw_bank_secret_in_receipt", "merge_personal_financial_data_without_scope", "overwrite_cursor_without_receipt"]},
        ["provider", "item_id_hash", "account_scope_hash", "old_cursor_hash", "new_cursor_hash", "added_count", "modified_count", "removed_count"],
        ["OpenReceiptHub", "OpenStateHub", "OpenReconciliationHub", "OpenVerificationHub"],
        49,
        [
            "https://plaid.com/docs/api/products/transactions/",
            "https://plaid.com/docs/api/webhooks/",
        ],
        "Cursor restart and webhook handling make this a strong deterministic worker pattern.",
    ),
    action(
        "finance.dispute_evidence_pack",
        "Dispute Evidence Pack",
        "finance_accounting",
        "Collect charge, invoice, fulfillment, communication, and policy evidence into a reviewable dispute-response packet.",
        ["durable_workflow", "queue_worker", "local_job", "cloud_function"],
        "Agents can help assemble dispute evidence, but submission and financial assertions need reviewable receipts.",
        "DisputeEvidencePackRequest.v1",
        "DisputeEvidencePackReceipt.v1",
        ["durable_workflow", "queue_worker", "local_job", "human_review"],
        ["HTTP API", "dashboard action", "MCP tool", "queue command"],
        "collect_source_handles_and_required_dispute_fields_into_packet",
        "human_review_before_submission_or_financial_representation",
        ["dispute_id_present", "evidence_source_handles_present", "submission_status_not_auto_mutated", "review_required_for_external_send"],
        "provider + dispute_id + evidence_policy_version",
        "retry_missing_internal_artifacts_with_backoff",
        "dead_letter_dispute_past_due_or_missing_authorized_records",
        {"secrets_required": "depends_on_billing_and_crm_sources", "forbidden": ["submit_evidence_without_review", "invent_missing_evidence", "expose_card_or_bank_sensitive_data"]},
        ["provider", "dispute_id", "charge_id", "evidence_hash", "missing_fields", "review_status"],
        ["OpenReceiptHub", "OpenReviewHub", "OpenHardeningHub", "OpenTemplatesHub"],
        47,
        [
            "https://docs.stripe.com/disputes",
            "https://docs.stripe.com/webhooks",
        ],
        "Good high-value candidate, but review gates are mandatory.",
    ),
    action(
        "legal.esignature_envelope_status_sync",
        "eSignature Envelope Status Sync",
        "legal_ops",
        "Normalize eSignature envelope webhook events into signer, status, deadline, and evidence receipts.",
        ["webhook_handler", "queue_worker", "cloud_function", "durable_workflow"],
        "Agents need a safe contract-status signal without directly editing agreements or chasing signatures manually.",
        "ESignatureEnvelopeStatusSyncRequest.v1",
        "ESignatureEnvelopeStatusSyncReceipt.v1",
        ["cloud_function", "queue_worker", "durable_workflow", "cron_worker"],
        ["webhook", "HTTP API", "MCP tool", "dashboard action"],
        "verify_connect_event_and_map_envelope_status",
        "poll_envelope_status_or_route_to_human_when_webhook_order_is_unclear",
        ["envelope_id_present", "status_present", "recipient_statuses_recorded", "source_event_hash_present"],
        "provider + envelope_id + event_id",
        "retry_ordered_status_update_with_idempotency",
        "dead_letter_missing_envelope_or_unauthorized_workspace",
        {"secrets_required": True, "forbidden": ["alter_contract_terms", "route_signature_requests_without_policy", "send_legal_notice_without_approval"]},
        ["provider", "envelope_id", "event_id", "status", "recipient_count", "completed_at", "source_hash"],
        ["OpenReceiptHub", "OpenStateHub", "OpenReviewHub", "OpenToolsHub"],
        48,
        [
            "https://developers.docusign.com/platform/webhooks/connect/",
            "https://developers.docusign.com/docs/esign-rest-api/reference/envelopes/envelopes/",
        ],
        "Common legal/admin worker for approvals, sales contracts, and compliance packets.",
    ),
    action(
        "legal.matter_record_webhook_sync",
        "Matter Record Webhook Sync",
        "legal_ops",
        "Sync legal matter, contact, document, or task changes from practice-management systems into source-backed work queues.",
        ["webhook_handler", "queue_worker", "cloud_function", "durable_workflow"],
        "Agents should not create or update matter context without source handles and authorization scope.",
        "MatterRecordWebhookSyncRequest.v1",
        "MatterRecordWebhookSyncReceipt.v1",
        ["cloud_function", "queue_worker", "durable_workflow", "human_review"],
        ["webhook", "HTTP API", "MCP tool", "dashboard action"],
        "verify_webhook_then_snapshot_changed_matter_record",
        "human_review_for_privileged_or_conflicting_matter_changes",
        ["matter_id_present", "source_record_snapshot_hash_present", "workspace_scope_recorded", "privilege_policy_checked"],
        "practice_system + matter_id + event_id",
        "retry_snapshot_fetch_with_scope_backoff",
        "dead_letter_missing_authorization_or_privilege_policy_conflict",
        {"secrets_required": True, "forbidden": ["provide_legal_advice", "file_or_send_legal_documents_without_review", "index_privileged_data_without_policy"]},
        ["practice_system", "matter_id_hash", "event_id", "record_hash", "scope", "review_flag_count"],
        ["OpenReceiptHub", "OpenContextHub", "OpenReviewHub", "OpenHardeningHub"],
        44,
        [
            "https://docs.developers.clio.com/api-reference/",
        ],
        "Useful but sensitive; privilege and authorization boundaries lower demoability.",
    ),
    action(
        "legal.public_filing_monitor",
        "Public Filing Monitor",
        "legal_ops",
        "Monitor official filing APIs for new submissions, facts, or frames and emit citation-ready filing receipts.",
        ["cron_worker", "queue_worker", "cloud_function", "local_job"],
        "Agents can track public filings with source handles instead of repeatedly searching and summarizing current SEC data.",
        "PublicFilingMonitorRequest.v1",
        "PublicFilingMonitorReceipt.v1",
        ["cron_worker", "local_function", "cloud_function", "k8s_job"],
        ["schedule", "HTTP API", "MCP tool", "CLI"],
        "poll_official_public_filing_index_and_diff_known_accessions",
        "queue_for_human_review_when_entity_identifier_or_filing_type_is_ambiguous",
        ["official_source_url_present", "entity_identifier_present", "filing_accession_or_fact_id_recorded", "diff_receipt_written"],
        "source + entity_id + filing_type + latest_accession",
        "retry_public_fetch_with_backoff_and_user_agent_policy",
        "dead_letter_unresolved_entity_identifier_or_rate_limit_failure",
        {"secrets_required": False, "forbidden": ["represent_as_legal_or_investment_advice", "hide_source_url", "scrape_private_filing_portals"]},
        ["source", "entity_id", "filing_type", "accession", "fetched_at", "content_hash"],
        ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenEnrichmentHub"],
        48,
        [
            "https://www.sec.gov/search-filings/edgar-application-programming-interfaces",
        ],
        "Strong no-secret quick demo candidate using official public APIs.",
    ),
    action(
        "compliance.sanctions_source_refresh_match",
        "Sanctions Source Refresh Match",
        "security_compliance",
        "Refresh official sanctions-list data and run auditable candidate matching with review queues for possible hits.",
        ["cron_worker", "local_job", "queue_worker", "cloud_function"],
        "Agents need an official sanctions source snapshot and match receipt before handling customers, vendors, or payments.",
        "SanctionsSourceRefreshMatchRequest.v1",
        "SanctionsSourceRefreshMatchReceipt.v1",
        ["cron_worker", "local_function", "queue_worker", "human_review"],
        ["schedule", "HTTP API", "MCP tool", "CLI"],
        "download_official_sanctions_list_snapshot_then_run_policy_threshold_match",
        "human_review_for_possible_or_conflicting_matches",
        ["official_source_hash_present", "list_version_recorded", "match_threshold_recorded", "possible_hits_routed_to_review"],
        "list_source + list_version + subject_normalized_hash + match_policy_version",
        "retry_source_refresh_with_backoff_and_keep_previous_version_available",
        "dead_letter_source_refresh_failures_or_unreviewed_possible_hits",
        {"secrets_required": False, "forbidden": ["auto_clear_or_auto_block_without_policy", "use_stale_list_without_warning", "hide_candidate_match_score"]},
        ["list_source", "list_version", "subject_hash", "match_score", "review_required", "snapshot_hash"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenHardeningHub", "OpenReviewHub"],
        50,
        [
            "https://ofac.treasury.gov/sanctions-list-service",
        ],
        "A canonical Teleon compliance task: official source, deterministic refresh, review-gated match result.",
    ),
    action(
        "healthcare.fhir_appointment_slot_check",
        "FHIR Appointment Slot Check",
        "healthcare_admin",
        "Check FHIR schedule, slot, and appointment resources for availability state and booking evidence.",
        ["api_connector", "cloud_function", "queue_worker", "durable_workflow"],
        "Agents need a scoped healthcare scheduling capability rather than free-form portal navigation with PHI exposure.",
        "FHIRAppointmentSlotCheckRequest.v1",
        "FHIRAppointmentSlotCheckReceipt.v1",
        ["cloud_function", "queue_worker", "browser_worker", "human_review"],
        ["HTTP API", "MCP tool", "dashboard action", "webhook"],
        "query_scoped_fhir_resources_and_normalize_slot_or_appointment_status",
        "human_review_or_authorized_portal_worker_when_fhir_api_is_unavailable",
        ["patient_or_actor_scope_recorded", "resource_ids_present", "availability_status_recorded", "phi_minimization_applied"],
        "fhir_base + actor_scope_hash + resource_id + requested_time_window",
        "retry_transient_fhir_errors_with_rate_limit_backoff",
        "dead_letter_missing_consent_or_scope_conflicts",
        {"secrets_required": True, "forbidden": ["move_phi_without_authorization", "book_or_cancel_without_policy", "store_phi_in_unredacted_receipts"]},
        ["fhir_base_hash", "scope_hash", "resource_type", "resource_id", "status", "time_window", "redaction_policy"],
        ["OpenReceiptHub", "OpenStateHub", "OpenHardeningHub", "OpenReviewHub"],
        46,
        [
            "https://hl7.org/fhir/R4/appointment.html",
            "https://hl7.org/fhir/R4/slot.html",
            "https://hl7.org/fhir/R4/schedule.html",
        ],
        "Healthcare admin scheduling is valuable but requires strict scope and PHI handling.",
    ),
    action(
        "healthcare.eob_claim_ingest_normalize",
        "EOB Claim Ingest Normalize",
        "healthcare_admin",
        "Normalize claim and ExplanationOfBenefit data into patient/accounting/admin review packets with source handles.",
        ["api_connector", "queue_worker", "durable_workflow", "cloud_function"],
        "Agents should consume normalized claim/EOB facts without re-parsing healthcare records or leaking PHI.",
        "EOBClaimIngestNormalizeRequest.v1",
        "EOBClaimIngestNormalizeReceipt.v1",
        ["queue_worker", "cloud_function", "local_job", "human_review"],
        ["HTTP API", "MCP tool", "queue command", "dashboard action"],
        "ingest_authorized_fhir_claim_or_eob_resource_and_emit_minimized_fields",
        "human_review_for_denials_appeals_or_conflicting_codes",
        ["authorized_scope_present", "claim_or_eob_id_present", "normalized_amounts_and_codes_recorded", "phi_redaction_policy_applied"],
        "payer_or_fhir_source + patient_scope_hash + resource_id + version",
        "retry_source_fetch_without_expanding_scope",
        "dead_letter_missing_authorization_or_conflicting_claim_versions",
        {"secrets_required": True, "forbidden": ["store_unredacted_phi_in_catalog", "submit_claim_or_appeal_without_review", "infer_medical_advice"]},
        ["source_hash", "resource_type", "resource_id", "status", "amount_hash", "code_count", "redaction_policy"],
        ["OpenContextHub", "OpenReceiptHub", "OpenReconciliationHub", "OpenReviewHub"],
        47,
        [
            "https://hl7.org/fhir/R4/claim.html",
            "https://hl7.org/fhir/R4/explanationofbenefit.html",
            "https://bluebutton.cms.gov/developers/",
        ],
        "Good admin/reconciliation candidate if implemented with consent and redaction first.",
    ),
    action(
        "healthcare.smart_fhir_scope_gate",
        "SMART FHIR Scope Gate",
        "security_compliance",
        "Validate requested SMART-on-FHIR scopes against purpose, actor, patient/context, and least-privilege policy.",
        ["local_function", "api_gateway", "cloud_function", "policy_worker"],
        "Agents need a hard boundary before healthcare tools expose patient, user, system, or launch-context scopes.",
        "SmartFHIRScopeGateRequest.v1",
        "SmartFHIRScopeGateReceipt.v1",
        ["local_function", "cloud_function", "api_connector", "human_review"],
        ["HTTP API", "MCP tool", "SDK", "dashboard action"],
        "compare_requested_scopes_to_task_purpose_and_allowed_resource_matrix",
        "deny_or_route_to_human_when_scope_exceeds_purpose",
        ["requested_scopes_recorded", "allowed_scopes_recorded", "launch_context_recorded_when_present", "decision_receipt_written"],
        "task_purpose + actor_hash + requested_scope_set_hash + policy_version",
        "no_retry_for_policy_denial_without_scope_change",
        "dead_letter_unknown_scope_or_missing_actor_context",
        {"secrets_required": False, "forbidden": ["grant_wildcard_patient_or_system_scope_without_review", "hide_scope_escalation", "ignore_launch_context"]},
        ["task_purpose", "actor_hash", "requested_scope_hash", "allowed_scope_hash", "decision", "policy_version"],
        ["OpenHardeningHub", "OpenReceiptHub", "OpenVerificationHub", "OpenReviewHub"],
        49,
        [
            "https://build.fhir.org/ig/HL7/smart-app-launch/scopes-and-launch-context.html",
            "https://bluebutton.cms.gov/developers/",
        ],
        "This is a governance primitive for any healthcare admin agent.",
    ),
    action(
        "logistics.tracking_status_webhook_normalize",
        "Tracking Status Webhook Normalize",
        "logistics_trade_customs",
        "Normalize carrier/package tracking updates from shipping APIs into stable shipment status events.",
        ["webhook_handler", "queue_worker", "cloud_function", "cron_worker"],
        "Agents should receive normalized delivery-state facts rather than scraping carrier pages or interpreting each provider shape.",
        "TrackingStatusWebhookNormalizeRequest.v1",
        "TrackingStatusWebhookNormalizeReceipt.v1",
        ["cloud_function", "queue_worker", "cron_worker", "k8s_job"],
        ["webhook", "HTTP API", "MCP tool", "queue command"],
        "verify_tracking_update_and_map_provider_status_to_internal_state",
        "poll_tracking_endpoint_when_webhook_delivery_is_missing_or_delayed",
        ["tracking_code_present", "carrier_present", "normalized_status_present", "provider_event_hash_present"],
        "provider + tracker_id + tracking_code_hash + event_id_or_timestamp",
        "retry_status_mapping_and_duplicate_suppression_with_backoff",
        "dead_letter_unknown_carrier_or_inconsistent_status_transition",
        {"secrets_required": "depends_on_shipping_provider", "forbidden": ["expose_recipient_address_in_receipt", "invent_delivery_dates", "notify_customer_without_message_policy"]},
        ["provider", "tracker_id", "tracking_code_hash", "carrier", "status", "status_detail", "event_time"],
        ["OpenStateHub", "OpenReceiptHub", "OpenToolsHub", "OpenReconciliationHub"],
        49,
        [
            "https://docs.easypost.com/docs/trackers",
            "https://docs.goshippo.com/docs/tracking/webhooks",
        ],
        "Canonical ecommerce/logistics worker with strong runtime portability.",
    ),
    action(
        "logistics.delivery_exception_alert",
        "Delivery Exception Alert",
        "notification_alerting",
        "Detect stalled, failed, returned, delayed, or exception shipment statuses and route notifications or review tasks.",
        ["queue_worker", "durable_workflow", "cloud_function", "notification_worker"],
        "Agents can act on shipment exceptions only after a normalized status and notification policy exist.",
        "DeliveryExceptionAlertRequest.v1",
        "DeliveryExceptionAlertReceipt.v1",
        ["queue_worker", "durable_workflow", "cloud_function", "human_review"],
        ["webhook", "HTTP API", "dashboard action", "MCP tool"],
        "classify_normalized_tracking_status_against_exception_policy",
        "human_review_for_refund_replacement_or_customer_credit",
        ["exception_policy_version_present", "tracking_status_present", "alert_destination_recorded", "financial_action_not_auto_taken"],
        "shipment_id + normalized_status + policy_version",
        "retry_notification_delivery_with_backoff",
        "dead_letter_repeated_notification_failures_or_missing_customer_policy",
        {"secrets_required": "depends_on_notification_channels", "forbidden": ["issue_refund_or_replacement_without_policy", "send_sensitive_address_data", "spam_customer_with_duplicate_alerts"]},
        ["shipment_id", "tracking_code_hash", "exception_type", "alert_target", "review_required", "policy_version"],
        ["OpenReviewHub", "OpenReceiptHub", "OpenStateHub", "OpenTemplatesHub"],
        46,
        [
            "https://docs.easypost.com/docs/trackers",
            "https://docs.goshippo.com/docs/tracking/webhooks",
        ],
        "Pairs naturally with tracking normalization and support-ticket workflows.",
    ),
    action(
        "trade.hts_code_source_refresh",
        "HTS Code Source Refresh",
        "logistics_trade_customs",
        "Refresh official Harmonized Tariff Schedule data and emit source-versioned HTS lookup receipts.",
        ["cron_worker", "local_job", "cloud_function", "k8s_job"],
        "Agents need current tariff source handles before suggesting classifications, customs documents, or landed-cost estimates.",
        "HTSCodeSourceRefreshRequest.v1",
        "HTSCodeSourceRefreshReceipt.v1",
        ["cron_worker", "local_function", "cloud_function", "k8s_job"],
        ["schedule", "HTTP API", "CLI", "MCP tool"],
        "snapshot_official_hts_source_and_index_lookup_terms_with_version",
        "human_review_for_classification_or_customs_decision",
        ["official_source_url_present", "hts_version_or_snapshot_hash_present", "lookup_index_written", "classification_not_auto_finalized"],
        "source_url + hts_snapshot_hash + refresh_date",
        "retry_public_source_fetch_with_backoff",
        "dead_letter_source_schema_change_or_missing_snapshot_hash",
        {"secrets_required": False, "forbidden": ["final_tariff_classification_without_broker_review", "use_unversioned_tariff_data", "hide_source_date"]},
        ["source_url", "snapshot_hash", "refresh_date", "entry_count", "schema_version", "review_policy"],
        ["OpenContextHub", "OpenVerificationHub", "OpenReceiptHub", "OpenEnrichmentHub"],
        48,
        [
            "https://www.usitc.gov/harmonized_tariff_information",
            "https://hts.usitc.gov/reststop/",
        ],
        "Excellent public-source demo candidate with strong source-governance value.",
    ),
    action(
        "trade.ace_entry_summary_status_pack",
        "ACE Entry Summary Status Pack",
        "logistics_trade_customs",
        "Package ACE/CATAIR entry-summary status evidence into reviewable customs operations receipts.",
        ["document_processor", "queue_worker", "durable_workflow", "human_review"],
        "Agents can prepare customs evidence packets, but filing, correction, and classification decisions require review.",
        "ACEEntrySummaryStatusPackRequest.v1",
        "ACEEntrySummaryStatusPackReceipt.v1",
        ["local_job", "queue_worker", "durable_workflow", "human_review"],
        ["CLI", "MCP tool", "dashboard action", "queue command"],
        "parse_official_or_authorized_entry_summary_artifacts_into_status_packet",
        "licensed_broker_or_human_review_before_filing_or_status_assertion",
        ["entry_summary_identifier_present", "official_or_authorized_source_handle_present", "status_fields_normalized", "review_required"],
        "entry_summary_id + source_hash + parser_version",
        "retry_parse_with_schema_version_selection",
        "dead_letter_missing_authorized_source_or_unrecognized_catair_version",
        {"secrets_required": "depends_on_ace_source", "forbidden": ["submit_customs_filing_without_authorization", "provide_binding_classification", "drop_catair_version"]},
        ["entry_summary_id_hash", "source_hash", "catair_version", "status", "field_count", "review_required"],
        ["OpenReceiptHub", "OpenReviewHub", "OpenVerificationHub", "OpenTemplatesHub"],
        43,
        [
            "https://www.cbp.gov/trade/automated/ace",
            "https://www.cbp.gov/document/guidance/catair-entry-summary-createupdate-v91",
        ],
        "Sensitive but strategically relevant for logistics/trade worker catalogs.",
    ),
    action(
        "support.ticket_webhook_triage_route",
        "Ticket Webhook Triage Route",
        "customer_support",
        "Normalize ticket events and route them to queues, assignees, priority lanes, or automation candidates with receipts.",
        ["webhook_handler", "queue_worker", "cloud_function", "support_workflow"],
        "Agents should triage support events from stable ticket facts instead of reading full support systems each run.",
        "TicketWebhookTriageRouteRequest.v1",
        "TicketWebhookTriageRouteReceipt.v1",
        ["cloud_function", "queue_worker", "durable_workflow", "human_review"],
        ["webhook", "HTTP API", "MCP tool", "dashboard action"],
        "verify_ticket_event_and_classify_priority_intent_and_next_queue",
        "human_review_for_refunds_legal_or_account_closure_requests",
        ["ticket_id_present", "event_type_recorded", "triage_reason_present", "route_destination_recorded"],
        "support_system + ticket_id + event_id + triage_policy_version",
        "retry_route_update_with_duplicate_suppression",
        "dead_letter_missing_ticket_or_policy_conflict",
        {"secrets_required": True, "forbidden": ["send_customer_reply_without_policy", "close_ticket_without_review_when_risky", "expose_private_ticket_data_in_receipts"]},
        ["support_system", "ticket_id", "event_id", "priority", "route", "policy_version"],
        ["OpenToolsHub", "OpenReceiptHub", "OpenStateHub", "OpenReviewHub"],
        48,
        [
            "https://developer.zendesk.com/documentation/webhooks/",
            "https://developer.zendesk.com/api-reference/ticketing/tickets/tickets/",
        ],
        "Core support-agent runtime primitive.",
    ),
    action(
        "support.conversation_status_sync",
        "Conversation Status Sync",
        "customer_support",
        "Sync conversation open, assigned, replied, closed, and satisfaction states into compact agent context.",
        ["webhook_handler", "queue_worker", "cloud_function", "crm_sync"],
        "Agents need conversation state without repeatedly pulling long customer histories.",
        "ConversationStatusSyncRequest.v1",
        "ConversationStatusSyncReceipt.v1",
        ["cloud_function", "queue_worker", "cron_worker", "durable_workflow"],
        ["webhook", "HTTP API", "MCP tool", "SDK"],
        "map_conversation_event_to_internal_status_and_context_summary",
        "poll_conversation_endpoint_when_webhook_event_sequence_is_incomplete",
        ["conversation_id_present", "status_present", "actor_scope_recorded", "summary_or_event_hash_written"],
        "support_system + conversation_id + event_id",
        "retry_status_fetch_with_backoff",
        "dead_letter_missing_conversation_or_authorization_scope",
        {"secrets_required": True, "forbidden": ["store_sensitive_customer_history_without_redaction", "send_reply_without_policy", "change_assignee_without_rule"]},
        ["support_system", "conversation_id", "event_id", "status", "assignee_hash", "source_hash"],
        ["OpenStateHub", "OpenReceiptHub", "OpenContextHub", "OpenToolsHub"],
        46,
        [
            "https://developers.intercom.com/docs/references/rest-api/api.intercom.io/conversations/conversation/",
            "https://developers.intercom.com/docs/references/rest-api/webhooks/webhook-models/",
        ],
        "Useful for support agents, customer-success workflows, and inbox summaries.",
    ),
    action(
        "support.sla_escalation_evidence_pack",
        "SLA Escalation Evidence Pack",
        "customer_support",
        "Build escalation packets from ticket timestamps, priority, customer tier, policy, and response history.",
        ["durable_workflow", "cron_worker", "queue_worker", "notification_worker"],
        "Agents need SLA evidence before escalating or notifying teams, not just a natural-language urgency guess.",
        "SLAEscalationEvidencePackRequest.v1",
        "SLAEscalationEvidencePackReceipt.v1",
        ["cron_worker", "queue_worker", "durable_workflow", "human_review"],
        ["schedule", "webhook", "MCP tool", "dashboard action"],
        "compare_ticket_timeline_to_sla_policy_and_emit_evidence_packet",
        "human_review_for_customer_credit_or_contractual_claim",
        ["ticket_timestamps_present", "sla_policy_version_present", "breach_or_warning_status_recorded", "evidence_hash_present"],
        "ticket_id + sla_policy_version + timeline_hash",
        "retry_missing_ticket_fields_with_backoff",
        "dead_letter_unknown_customer_tier_or_policy_conflict",
        {"secrets_required": True, "forbidden": ["promise_contractual_remedy_without_review", "alter_sla_policy_without_approval", "notify_external_customer_without_template_policy"]},
        ["ticket_id", "policy_version", "breach_status", "deadline", "evidence_hash", "review_required"],
        ["OpenReceiptHub", "OpenReviewHub", "OpenStateHub", "OpenVerificationHub"],
        44,
        [
            "https://developer.zendesk.com/documentation/webhooks/",
            "https://developer.zendesk.com/api-reference/ticketing/tickets/tickets/",
        ],
        "Good repeated ops worker with clear proof fields.",
    ),
    action(
        "gtm.crm_association_reconcile",
        "CRM Association Reconcile",
        "sales_marketing_ops",
        "Reconcile contacts, companies, deals, tickets, and custom-object relationships using CRM association APIs.",
        ["queue_worker", "cloud_function", "crm_workflow", "local_job"],
        "Agents waste tokens rebuilding CRM relationship graphs; this worker gives them source-backed associations and conflict receipts.",
        "CRMAssociationReconcileRequest.v1",
        "CRMAssociationReconcileReceipt.v1",
        ["queue_worker", "cloud_function", "cron_worker", "local_job"],
        ["HTTP API", "MCP tool", "SDK", "schedule"],
        "read_association_graph_and_compare_to_expected_relationship_policy",
        "human_review_for_merge_or_primary_association_changes",
        ["object_ids_present", "association_types_recorded", "conflict_count_recorded", "no_auto_merge_without_policy"],
        "crm_system + object_id_set_hash + association_policy_version",
        "retry_batch_reads_with_rate_limit_backoff",
        "dead_letter_association_limit_or_conflict_requires_review",
        {"secrets_required": True, "forbidden": ["merge_records_without_approval", "delete_associations_without_policy", "hide_primary_association_change"]},
        ["crm_system", "object_count", "association_count", "conflict_count", "policy_version", "review_required"],
        ["OpenStateHub", "OpenReceiptHub", "OpenReconciliationHub", "OpenToolsHub"],
        49,
        [
            "https://developers.hubspot.com/docs/guides/api/crm/associations/associations-v4",
            "https://developers.hubspot.com/docs/api-reference/crm-contacts-v3/guide",
        ],
        "High-frequency CRM/agent action with strong source and idempotency fields.",
    ),
    action(
        "gtm.lead_duplicate_preflight",
        "Lead Duplicate Preflight",
        "sales_marketing_ops",
        "Check candidate leads against CRM records, external IDs, email domains, and duplicate policy before creation or outreach.",
        ["local_function", "cloud_function", "queue_worker", "crm_workflow"],
        "Agents should avoid creating duplicate leads or sending duplicated outreach sequences.",
        "LeadDuplicatePreflightRequest.v1",
        "LeadDuplicatePreflightReceipt.v1",
        ["local_function", "cloud_function", "queue_worker", "human_review"],
        ["HTTP API", "MCP tool", "SDK", "dashboard action"],
        "search_crm_lead_contact_account_keys_and_apply_duplicate_policy",
        "human_review_for_uncertain_matches_or_merge_candidates",
        ["candidate_hash_present", "crm_search_keys_recorded", "duplicate_decision_present", "outreach_block_reason_recorded_when_applicable"],
        "crm_system + normalized_email_domain_company_hash + duplicate_policy_version",
        "retry_read_only_crm_search_with_backoff",
        "dead_letter_ambiguous_duplicate_or_missing_search_scope",
        {"secrets_required": True, "forbidden": ["create_lead_without_duplicate_check", "send_outreach_when_duplicate_blocked", "merge_records_without_review"]},
        ["crm_system", "candidate_hash", "match_count", "decision", "policy_version", "review_required"],
        ["OpenVerificationHub", "OpenReceiptHub", "OpenToolsHub", "OpenReviewHub"],
        47,
        [
            "https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_lead.htm",
            "https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/resources_sobject_upsert.htm",
        ],
        "Common GTM guardrail worker before lead creation, enrichment, or outreach.",
    ),
]


QUARANTINE = [
    {
        "item": "automatic collections, refunds, payment retries, or subscription changes without approval",
        "url": "https://docs.stripe.com/webhooks",
        "reason": "Financial mutations and customer communications need explicit policy, audit receipts, and review boundaries.",
        "risk": "destructive",
        "safe_alternative": "Use invoice/payment event normalization plus human-approved dunning, refund, collections, or subscription-state actions.",
    },
    {
        "item": "PHI or claims data movement without authorization, consent, or BAA review",
        "url": "https://build.fhir.org/ig/HL7/smart-app-launch/scopes-and-launch-context.html",
        "reason": "Healthcare records and claims can expose PHI and require scoped authorization and data-minimizing receipts.",
        "risk": "privacy",
        "safe_alternative": "Use SMART/FHIR scope gates, redacted receipts, authorized sources, and review before movement or indexing.",
    },
    {
        "item": "sanctions match auto-clear or auto-block without human review",
        "url": "https://ofac.treasury.gov/sanctions-list-service",
        "reason": "Sanctions data can produce ambiguous matches; automated clearance or blocking without policy can cause serious business and compliance harm.",
        "risk": "unsafe",
        "safe_alternative": "Refresh official sources, record match thresholds, and route possible hits to compliance review.",
    },
    {
        "item": "legal advice, filing, or signature routing without attorney or customer approval",
        "url": "https://developers.docusign.com/platform/webhooks/connect/",
        "reason": "Legal workflows can alter rights and obligations; status sync is safe, but legal actions need review.",
        "risk": "unsafe",
        "safe_alternative": "Generate status receipts and evidence packets while requiring human approval for advice, filings, sends, or signature routing.",
    },
    {
        "item": "tariff classification or customs filing without broker or human review",
        "url": "https://www.cbp.gov/trade/automated/ace",
        "reason": "Customs filings and classifications have legal and financial consequences and must not be treated as autonomous agent outputs.",
        "risk": "destructive",
        "safe_alternative": "Refresh official HTS/CATAIR sources and produce review packets for licensed broker or authorized human approval.",
    },
]


NEW_PATTERNS = [
    "invoice event reconcile",
    "payment failure dunning state",
    "transaction delta sync",
    "dispute evidence pack",
    "eSignature envelope status sync",
    "matter record webhook sync",
    "public filing monitor",
    "sanctions source refresh match",
    "FHIR appointment slot check",
    "EOB claim ingest normalize",
    "SMART FHIR scope gate",
    "tracking status webhook normalize",
    "delivery exception alert",
    "HTS code source refresh",
    "ACE entry summary status pack",
    "support ticket triage route",
    "conversation status sync",
    "SLA escalation evidence pack",
    "CRM association reconcile",
    "lead duplicate preflight",
]


def read_json(path: Path) -> object:
    with path.open() as fh:
        return json.load(fh)


def write_json(path: Path, data: object) -> None:
    path.write_text(json.dumps(data, indent=2) + "\n")


def read_jsonl(path: Path) -> list[dict[str, object]]:
    if not path.exists():
        return []
    entries = []
    with path.open() as fh:
        for line in fh:
            line = line.strip()
            if line:
                entries.append(json.loads(line))
    return entries


def write_jsonl(path: Path, entries: list[dict[str, object]]) -> None:
    path.write_text("".join(json.dumps(entry, separators=(",", ":")) + "\n" for entry in entries))


def update_sources() -> None:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path)
    existing = {item["source_id"] for item in data["sources"]}
    for source in SOURCES:
        if source["source_id"] not in existing:
            data["sources"].append(source)
            existing.add(source["source_id"])
    write_json(path, data)


def update_catalog() -> list[dict[str, object]]:
    path = ROOT / "catalog" / "capability-actions.jsonl"
    entries = read_jsonl(path)
    existing = {entry["action_id"] for entry in entries}
    for entry in ACTIONS:
        if entry["action_id"] not in existing:
            entries.append(entry)
            existing.add(entry["action_id"])
    write_jsonl(path, entries)

    csv_path = ROOT / "catalog" / "capability-actions.csv"
    with csv_path.open("w", newline="") as fh:
        writer = csv.DictWriter(
            fh,
            fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"],
        )
        writer.writeheader()
        for entry in entries:
            writer.writerow(
                {
                    "action_id": entry["action_id"],
                    "display_name": entry["display_name"],
                    "category": entry["category"],
                    "teleon_fit_score": entry["teleon_fit_score"],
                    "primary_runtime": entry["runtime_classes"][0] if entry.get("runtime_classes") else "",
                    "source_count": len(entry.get("source_urls", [])),
                }
            )
    return entries


def update_quarantine() -> list[dict[str, object]]:
    path = ROOT / "catalog" / "quarantine.json"
    data = read_json(path)
    existing = {item["item"] for item in data["items"]}
    for item in QUARANTINE:
        if item["item"] not in existing:
            data["items"].append(item)
            existing.add(item["item"])
    write_json(path, data)
    return data["items"]


def update_agent_patterns() -> None:
    path = ROOT / "catalog" / "agent-tool-patterns.json"
    data = read_json(path)
    patterns = data["patterns"]
    seen = set(patterns)
    for pattern in NEW_PATTERNS:
        if pattern not in seen:
            patterns.append(pattern)
            seen.add(pattern)
    write_json(path, data)


def markdown_table(entries: list[dict[str, object]]) -> str:
    lines = ["| Action | Score | Category | Runtime | Why |", "| --- | --- | --- | --- | --- |"]
    for entry in entries:
        runtime = entry["runtime_classes"][0] if entry.get("runtime_classes") else ""
        lines.append(
            f"| `{entry['action_id']}` | {entry['teleon_fit_score']} | {entry['category']} | {runtime} | {entry['one_liner']} |"
        )
    return "\n".join(lines)


def write_ranked_reports(entries: list[dict[str, object]]) -> None:
    ranked = sorted(
        entries,
        key=lambda e: (-int(e["teleon_fit_score"]), -int(e.get("scores", {}).get("demoability", 0)), str(e["action_id"])),
    )
    (ROOT / "reports" / "top-50-capability-actions.md").write_text(
        "# Top 50 Capability Actions\n\n"
        "Ranked from the full append-only catalog by `TeleonFitScore`, then demoability.\n\n"
        + markdown_table(ranked[:50])
        + "\n"
    )
    agent_candidates = [
        e
        for e in ranked
        if "MCP tool" in e.get("agent_interfaces", [])
        or "HTTP API" in e.get("agent_interfaces", [])
        or "SDK" in e.get("agent_interfaces", [])
    ]
    (ROOT / "reports" / "top-20-agent-tools.md").write_text(
        "# Top 20 Agent Tools\n\n"
        "Agent-facing candidates that should become stable tools instead of being re-solved with tokens.\n\n"
        + markdown_table(agent_candidates[:20])
        + "\n"
    )
    no_secret_candidates = [
        e
        for e in ranked
        if e.get("security_policy", {}).get("secrets_required") in (False, "false")
        and "human_review" not in e.get("runtime_classes", [])[:1]
    ]
    (ROOT / "reports" / "top-20-quick-demos.md").write_text(
        "# Top 20 Quick Demos\n\n"
        "Candidates that can plausibly be demonstrated locally with fixtures, public sources, or no production secrets.\n\n"
        + markdown_table(no_secret_candidates[:20])
        + "\n"
    )


def write_domain_report(entries: list[dict[str, object]]) -> None:
    batch_ids = {entry["action_id"] for entry in ACTIONS}
    batch = [entry for entry in entries if entry["action_id"] in batch_ids]
    report = f"""# Domain Business Worker Actions

Batch completed: `{NOW}`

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

{markdown_table(batch)}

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
"""
    (ROOT / "reports" / "domain-business-worker-actions.md").write_text(report)


def write_executive_summary(entries: list[dict[str, object]], quarantine: list[dict[str, object]], sources: list[dict[str, object]]) -> None:
    report = f"""# Executive Summary

Current status: seven bounded research batches complete.

Completed slices:

1. cloud functions and Kubernetes workers
2. MCP Registry and read-only agent-facing worker wrappers
3. n8n/Zapier workflow templates and common business automation patterns
4. schema-bound agent and tool ecosystems
5. document processing and RAG ingestion repos
6. official free/limited LLM endpoint due diligence with quarantine
7. domain-specific business worker actions for finance, legal, healthcare admin, logistics, support, and GTM operations

The catalog now contains {len(entries)} source-backed `CapabilityAction`
candidates, {len(quarantine)} quarantine exclusions, and {len(sources)} source
registry entries.

The strongest Teleon candidates now include MCP tool visibility policy, MCP
schema contract validation, MCP invocation receipts, MCP conformance smoke
tests, structured-output validation, toolset visibility filtering, skill
allowed-tool policy checks, validation retry receipts, tool approval gates,
queue message consumption, API retry/backoff alerting, invoice event
reconciliation, transaction delta sync, sanctions source refresh and match,
SMART/FHIR scope gates, public filing monitors, HTS source refresh, support
ticket triage, CRM association reconciliation, stable vector upserts, citation
source-handle checks, index access-policy filters, retrieval eval packs,
official free-tier verification, provider rate-limit profiling, free-tier
budget guards, prototype-only route gates, and free-endpoint quarantine triage.

Strategic finding:

Repeatable worker actions are a better unit of standardization than individual
provider examples. AWS Lambda, Google Cloud Functions/Cloud Run, Azure
Functions, Kubernetes Jobs/CronJobs, KEDA, Knative, Dapr, workflow engines,
MCP servers, schema-bound agent frameworks, document/RAG tooling, LLM endpoint
routers, and domain SaaS APIs all expose different runtime surfaces for the
same common action shapes: webhook intake, scheduled refresh, queue work,
source snapshot, evidence packing, policy gating, durable workflow, and
approval-gated execution.

Domain APIs add the business-risk layer. Billing systems, CRMs, support
platforms, eSignature systems, FHIR systems, shipping APIs, tariff sources,
customs sources, public filing APIs, and sanctions lists show that many
high-value agent actions are not primarily "AI tasks." They are standard worker
actions with typed contracts, idempotency, receipts, source handles, and human
approval gates around risky side effects.

No packages were installed. No containers, cloud resources, secrets, paid APIs,
or untrusted code were used. No provider API, healthcare API, financial API,
legal API, CRM API, support API, shipping API, or LLM provider API was called.
"""
    (ROOT / "reports" / "executive-summary.md").write_text(report)


def write_quarantine_report(quarantine: list[dict[str, object]]) -> None:
    report = f"""# Quarantine Report

Current quarantine items: `{len(quarantine)}`.

## Existing Exclusions

- shared-key LLM endpoints
- paywall or private scraping workers
- destructive infrastructure automation without approval
- secret-logging demos

## MCP-Specific Exclusions

- auto-install unreviewed MCP server
- unrestricted stdio MCP server with shell or filesystem access
- remote MCP server without auth or Origin validation
- MCP token passthrough or token logging
- MCP prompt or tool description injection normalized as a skill

## LLM Endpoint Exclusions

- curated free-LLM list entry without official provider verification
- shared or community LLM API key for free inference
- unlimited free LLM proxy or bypass endpoint
- paid-required endpoint mislabeled as free

## Domain-Specific Business Exclusions

- automatic collections, refunds, payment retries, or subscription changes without approval
- PHI or claims data movement without authorization, consent, or BAA review
- sanctions match auto-clear or auto-block without human review
- legal advice, filing, or signature routing without attorney or customer approval
- tariff classification or customs filing without broker or human review

The side agent should preserve unsafe discoveries in quarantine instead of
normalizing them into usable catalog entries.
"""
    (ROOT / "reports" / "quarantine-report.md").write_text(report)


def append_once(path: Path, marker: str, text: str) -> None:
    existing = path.read_text() if path.exists() else ""
    if marker not in existing:
        path.write_text(existing.rstrip() + "\n\n" + text.strip() + "\n")


def update_notes_and_log(entries: list[dict[str, object]], quarantine: list[dict[str, object]], sources: list[dict[str, object]]) -> None:
    append_once(
        ROOT / "sources" / "source-notes.md",
        "## Batch 7 - Domain business worker actions",
        """## Batch 7 - Domain business worker actions

Primary-source sweep for domain worker actions:

- Stripe, QuickBooks, Xero, and Plaid for billing/accounting event workers.
- Docusign, Clio, SEC EDGAR, and OFAC for legal/compliance evidence workers.
- HL7 FHIR, CMS Blue Button, and SMART App Launch for healthcare admin boundaries.
- Zendesk and Intercom for support ticket/conversation state workers.
- HubSpot and Salesforce for CRM/GTM relationship and duplicate-preflight workers.
- EasyPost, Shippo, USITC HTS, and CBP ACE/CATAIR for logistics and trade workers.

No live API calls were made. Sources were used as public documentation and
candidate-contract evidence only.""",
    )

    append_once(
        ROOT / ".agent" / "research-log.md",
        "## Batch 7 - Domain business worker actions",
        f"""## Batch 7 - Domain business worker actions

Completed: `{NOW}`

Research slice: domain-specific business worker actions for finance, legal,
healthcare admin, logistics, support, and GTM operations.

New actions added: 20.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/domain-business-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: 5.

Top findings:

- Finance, legal, healthcare, support, logistics, trade, and GTM workflows share
  the same runtime shapes as earlier batches: webhook intake, source refresh,
  queue reconciliation, evidence packing, durable workflow, and human review.
- The highest-risk side effects are financial mutation, PHI movement, legal
  action, sanctions decisions, customs filing, external support replies, and
  CRM merge/create decisions.
- Domain workers should become Teleon CapabilityActions with source handles,
  idempotency keys, redacted receipts, and explicit boundary approvals.

Current counts:

- CapabilityAction entries: `{len(entries)}`
- Quarantine items: `{len(quarantine)}`
- Source registry entries: `{len(sources)}`

Honest gaps:

- No provider API was called.
- No API key, secret, paid API, cloud resource, container, or untrusted code was used.
- Entries are source-backed candidate actions; live connectors and conformance
  harnesses still need separate implementation and approval.

Next research slice: DevOps, security, and compliance worker actions across
CI/CD, incident response, vulnerability management, audit evidence, and cloud
posture.""",
    )


def update_state(entries: list[dict[str, object]], quarantine: list[dict[str, object]]) -> None:
    path = ROOT / ".agent" / "research-state.json"
    state = read_json(path)
    state["current_slice"] = "domain-specific business worker actions for finance, legal, healthcare admin, logistics, support, and GTM operations"
    state["last_batch_completed_at"] = NOW
    state["catalog_entries"] = len(entries)
    state["quarantine_items"] = len(quarantine)
    state["batch_7"] = {
        "slice": "domain-specific business worker actions for finance, legal, healthcare admin, logistics, support, and GTM operations",
        "new_actions": 20,
        "new_quarantine_items": 5,
        "primary_report": "reports/domain-business-worker-actions.md",
        "source_focus": [
            "Stripe, QuickBooks, Xero, Plaid finance/accounting workflows",
            "Docusign, Clio, SEC EDGAR, OFAC legal and compliance workflows",
            "HL7 FHIR, CMS Blue Button, SMART App Launch healthcare admin workflows",
            "Zendesk and Intercom support workflows",
            "HubSpot and Salesforce GTM/CRM workflows",
            "EasyPost, Shippo, USITC HTS, CBP ACE/CATAIR logistics and trade workflows",
        ],
    }
    state["next_slice"] = "DevOps, security, and compliance worker actions across CI/CD, incident response, vulnerability management, audit evidence, and cloud posture"
    if "DevOps, security, and compliance worker actions" not in state.get("recommended_batch_order", []):
        state["recommended_batch_order"].append("DevOps, security, and compliance worker actions")
    write_json(path, state)


def update_loop_status(entries: list[dict[str, object]], quarantine: list[dict[str, object]], sources: list[dict[str, object]]) -> None:
    path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    append_once(
        path,
        "## Batch 7",
        f"""## Batch 7

Completed domain-specific business worker action research for finance,
legal/compliance, healthcare admin, logistics/trade, customer support, and GTM
operations.

Current side repo counts:

- CapabilityAction entries: `{len(entries)}`
- Quarantine items: `{len(quarantine)}`
- Source registry entries: `{len(sources)}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/domain-business-worker-actions.md
```

New high-fit domain candidates:

- `compliance.sanctions_source_refresh_match`
- `finance.invoice_event_reconcile`
- `finance.transaction_delta_sync`
- `healthcare.smart_fhir_scope_gate`
- `logistics.tracking_status_webhook_normalize`
- `gtm.crm_association_reconcile`
- `legal.public_filing_monitor`
- `trade.hts_code_source_refresh`
- `support.ticket_webhook_triage_route`

New quarantine exclusions:

- automatic collections, refunds, payment retries, or subscription changes without approval
- PHI or claims data movement without authorization, consent, or BAA review
- sanctions match auto-clear or auto-block without human review
- legal advice, filing, or signature routing without attorney or customer approval
- tariff classification or customs filing without broker or human review

Next recommended slice:

```text
DevOps, security, and compliance worker actions across CI/CD, incident response, vulnerability management, audit evidence, and cloud posture
```""",
    )


def main() -> None:
    update_sources()
    entries = update_catalog()
    quarantine = update_quarantine()
    update_agent_patterns()
    sources = read_json(ROOT / "sources" / "sources.bib.json")["sources"]
    write_ranked_reports(entries)
    write_domain_report(entries)
    write_executive_summary(entries, quarantine, sources)
    write_quarantine_report(quarantine)
    update_notes_and_log(entries, quarantine, sources)
    update_state(entries, quarantine)
    update_loop_status(entries, quarantine, sources)
    print(
        json.dumps(
            {
                "batch": 7,
                "entries": len(entries),
                "sources": len(sources),
                "quarantine": len(quarantine),
                "new_actions": len(ACTIONS),
                "new_sources": len(SOURCES),
                "new_quarantine": len(QUARANTINE),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
