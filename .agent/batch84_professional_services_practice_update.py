#!/usr/bin/env python3
"""Append Batch 84 professional-services, agency, consulting, and practice operations actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T06:12:27Z"
BATCH = 84
SLICE = "professional services, agencies, consultants, client intake, proposals, scopes, retainers, and practice operations workflows"
NEXT_SLICE = "personal services, wellness providers, salons, fitness, coaching, classes, and appointment-based local service workflows"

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

ALLOWED_CATEGORIES = {
    "data_ingestion", "document_conversion", "document_decomposition", "structured_extraction", "web_extraction",
    "browser_automation", "api_connector", "data_validation", "context_verification", "context_freshness",
    "search_retrieval", "rag_ingestion", "embeddings_indexing", "compression_context_budgeting", "code_intelligence",
    "devops_sre", "security_compliance", "finance_accounting", "hr_payroll", "customer_support",
    "sales_marketing_ops", "logistics_trade_customs", "healthcare_admin", "legal_ops", "agent_memory_state",
    "agent_sandbox_environment", "benchmark_eval_harness", "workflow_orchestration", "notification_alerting",
    "human_approval_review",
}

SOURCES = [
    ("hubspot.forms", "HubSpot Marketing Forms API Guide", "https://developers.hubspot.com/docs/api-reference/marketing-forms-v3/guide", "HubSpot", "Official HubSpot context for lead/client intake form submissions and form metadata."),
    ("hubspot.deals", "HubSpot CRM Deals", "https://developers.hubspot.com/docs/api-reference/crm-deals-v3/guide", "HubSpot", "Official HubSpot CRM context for deal/opportunity tracking and pipeline state."),
    ("salesforce.lead", "Salesforce Lead Object", "https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_lead.htm", "Salesforce", "Official Salesforce object reference context for lead intake and qualification records."),
    ("salesforce.opportunity", "Salesforce Opportunity Object", "https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_opportunity.htm", "Salesforce", "Official Salesforce object reference context for opportunities, stages, and sales/practice pipeline state."),
    ("salesforce.task", "Salesforce Task Object", "https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_task.htm", "Salesforce", "Official Salesforce object reference context for tasks, follow-ups, and activity tracking."),
    ("clio.api", "Clio API Reference", "https://docs.developers.clio.com/api-reference/", "Clio", "Official Clio API reference context for legal practice management, matters, contacts, and practice operations."),
    ("docusign.envelopes", "eSignature REST API Envelopes", "https://developers.docusign.com/docs/esign-rest-api/reference/envelopes/envelopes/", "Docusign", "Official Docusign eSignature REST context for envelope sending, signing, recipients, and status."),
    ("docusign.templates", "Docusign eSignature Templates", "https://developers.docusign.com/docs/esign-rest-api/reference/templates/templates/", "Docusign", "Official Docusign context for reusable signing templates and engagement/contract document automation."),
    ("quickbooks.invoice", "QuickBooks Online Invoice API", "https://developer.intuit.com/app/developer/qbo/docs/api/accounting/all-entities/invoice", "Intuit", "Official QuickBooks Online invoice API context for invoice objects, amounts, customers, and status."),
    ("xero.invoices", "Xero Accounting API invoices", "https://developer.xero.com/documentation/api/accounting/invoices", "Xero", "Official Xero accounting API context for invoice creation, status, contacts, line items, and payments."),
    ("stripe.invoicing", "Stripe Invoicing Overview", "https://docs.stripe.com/invoicing/overview", "Stripe", "Official Stripe context for invoices, hosted invoice pages, payment collection, and invoice lifecycle."),
    ("stripe.subscriptions", "Stripe Subscriptions Overview", "https://docs.stripe.com/billing/subscriptions/overview", "Stripe", "Official Stripe context for recurring billing, subscriptions, and retainer-like billing schedules."),
    ("google.calendar.events", "Google Calendar Events API", "https://developers.google.com/workspace/calendar/api/v3/reference/events", "Google", "Official Google Calendar API context for meetings, invitees, times, recurrence, and event state."),
    ("google.drive_files", "Google Drive API Files", "https://developers.google.com/drive/api/reference/rest/v3/files", "Google", "Official Google Drive API context for files, metadata, permissions-adjacent file operations, and document storage."),
    ("google.drive_changes", "Google Drive API Changes", "https://developers.google.com/drive/api/reference/rest/v3/changes", "Google", "Official Google Drive API context for change tracking and document update detection."),
    ("microsoft.graph_drive_delta", "Microsoft Graph DriveItem Delta", "https://learn.microsoft.com/en-us/graph/api/driveitem-delta?view=graph-rest-1.0", "Microsoft", "Official Microsoft Graph context for tracking OneDrive/SharePoint drive item changes."),
    ("slack.workflows", "Slack Workflows", "https://api.slack.com/automation/workflows", "Slack", "Official Slack developer context for workflow automation and team handoff triggers."),
    ("asana.tasks", "Asana Tasks API", "https://developers.asana.com/reference/tasks", "Asana", "Official Asana API context for tasks, assignments, completion, and work tracking."),
    ("asana.projects", "Asana Projects API", "https://developers.asana.com/reference/projects", "Asana", "Official Asana API context for project objects, membership, and portfolio/project work tracking."),
    ("monday.items", "monday.com Items API", "https://developer.monday.com/api-reference/reference/items", "monday.com", "Official monday.com API context for item records, boards, updates, and work tracking."),
    ("monday.boards", "monday.com Boards API", "https://developer.monday.com/api-reference/reference/boards", "monday.com", "Official monday.com API context for board structure, columns, and project workflow state."),
    ("harvest.time_entries", "Harvest Time Entries API", "https://help.getharvest.com/api-v2/timesheets-api/timesheets/time-entries/", "Harvest", "Official Harvest API context for time entries, clients, projects, tasks, billable state, and hours."),
    ("harvest.invoices", "Harvest Invoices API", "https://help.getharvest.com/api-v2/invoices-api/invoices/invoices/", "Harvest", "Official Harvest API context for invoices, clients, line items, and invoice status."),
    ("toggl.time_entries", "Toggl Track Time Entries API", "https://developers.track.toggl.com/docs/api/time_entries", "Toggl", "Official Toggl Track API context for time-entry tracking and billable work evidence."),
    ("pmi.pmbok", "PMI PMBOK Guide and Standards", "https://www.pmi.org/pmbok-guide-standards/foundational/pmbok", "Project Management Institute", "Official PMI context for project management body-of-knowledge and standards-oriented project practices."),
    ("aba.model_rule_1_6", "ABA Model Rule 1.6 Confidentiality of Information", "https://www.americanbar.org/groups/professional_responsibility/publications/model_rules_of_professional_conduct/rule_1_6_confidentiality_of_information/", "American Bar Association", "Official ABA model-rule context for confidentiality duties in legal practice."),
    ("aba.model_rule_1_7", "ABA Model Rule 1.7 Conflict of Interest: Current Clients", "https://www.americanbar.org/groups/professional_responsibility/publications/model_rules_of_professional_conduct/rule_1_7_conflict_of_interest_current_clients/", "American Bar Association", "Official ABA model-rule context for conflict-of-interest screening in legal practice."),
    ("google.ads_api", "Google Ads API", "https://developers.google.com/google-ads/api/docs/start", "Google", "Official Google Ads API context for campaign, budget, customer, and advertising workflow automation."),
    ("meta.marketing_api", "Meta Marketing API", "https://developers.facebook.com/docs/marketing-apis/", "Meta", "Official Meta developer context for marketing API campaign, ad account, creative, and reporting workflows."),
    ("google.analytics_data", "Google Analytics Data API", "https://developers.google.com/analytics/devguides/reporting/data/v1", "Google", "Official Google Analytics Data API context for reporting metrics and dimensions."),
    ("nist.privacy_framework", "NIST Privacy Framework", "https://www.nist.gov/privacy-framework", "NIST", "Official NIST context for privacy risk management and privacy engineering."),
    ("pci.dss_standards", "PCI Security Standards", "https://www.pcisecuritystandards.org/standards/", "PCI Security Standards Council", "Official PCI standards context for payment card data security."),
    ("ftc.advertising_marketing_internet", "FTC Advertising and Marketing on the Internet", "https://www.ftc.gov/business-guidance/resources/advertising-marketing-internet-rules-road", "U.S. Federal Trade Commission", "Official FTC business guidance for online advertising, claims, disclosures, and consumer-facing offers."),
    ("ftc.endorsements", "FTC Endorsements, Influencers, and Reviews", "https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews", "U.S. Federal Trade Commission", "Official FTC business guidance context for endorsements, reviews, testimonials, and disclosure practices."),
    ("iso.quality_management", "ISO 9001 Quality Management", "https://www.iso.org/iso-9001-quality-management.html", "ISO", "Official ISO context for quality management systems and quality process concepts."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for index in range(max(0, 50 - total)):
        values[-1 - index] = 4
    return dict(zip(SCORE_FIELDS, values))


def contract(action_id: str, suffix: str) -> str:
    return "".join(word.capitalize() for word in re.split(r"[._-]+", action_id)) + suffix + ".v1"


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def src(*ids: str) -> list[str]:
    return [URLS[source_id] for source_id in ids]


def source_entries() -> list[dict[str, object]]:
    return [
        {"source_id": sid, "title": title, "url": url, "publisher": publisher, "source_type": "official_docs", "notes": notes}
        for sid, title, url, publisher, notes in SOURCES
    ]


def make_action(spec: dict[str, object]) -> dict[str, object]:
    action_id = str(spec["id"])
    return {
        "action_id": action_id,
        "display_name": str(spec["name"]),
        "category": str(spec["cat"]),
        "one_liner": str(spec["one"]),
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "k8s_job", "durable_workflow", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["HTTP API", "MCP tool", "webhook", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_professional_services_agency_consulting_practice_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_professional_services_agency_consulting_or_practice_decision_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "client_proposal_scope_retainer_project_or_invoice_scope_recorded", "approval_privacy_billing_or_delivery_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + client_matter_deal_project_scope_retainer_invoice_or_deliverable_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_professional_services_agency_consulting_practice_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_professional_services_agency_consulting_or_practice_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "intake_propose_scope_bill_publish_or_deliver_professional_services_action_without_source_scope_terms_and_approval_receipts",
                "expose_client_confidential_payment_project_or_personal_data_without_authorized_recipient_review",
                "treat_unreviewed_professional_services_agency_consulting_or_practice_output_as_final",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "client_matter_deal_project_scope_retainer_invoice_or_deliverable_ref", "policy_version", "review_status", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "professionalservices.client_intake_qualification_packet", "name": "Client Intake Qualification Packet", "cat": "sales_marketing_ops", "score": 49, "sources": ["hubspot.forms", "salesforce.lead", "nist.privacy_framework"], "one": "Qualify new client intake with form source, identity, contact consent, need, fit criteria, sensitive-data scope, and routing decision.", "problem": "Agents need intake receipts before creating clients, matters, opportunities, or consultation follow-ups.", "receipts": ["client_ref", "intake_source", "consent_status", "qualification_status", "decision"], "forbidden": ["create_or_route_client_intake_without_identity_consent_need_fit_sensitive_data_and_source_receipts", "store_unneeded_sensitive_data", "promise_service_or_outcome_from_unreviewed_intake"]},
    {"id": "professionalservices.conflict_of_interest_precheck_packet", "name": "Conflict Of Interest Precheck Packet", "cat": "human_approval_review", "score": 50, "sources": ["aba.model_rule_1_7", "clio.api", "nist.privacy_framework"], "one": "Screen conflicts with prospective client, related parties, matter/project, adverse parties, existing records, reviewer note, and waiver/escalation status.", "problem": "Agents need conflict receipts before accepting professional work or exposing matter details.", "receipts": ["client_ref", "matter_or_project_ref", "party_list_hash", "conflict_status", "decision"], "forbidden": ["accept_or_open_matter_without_party_scope_conflict_screen_review_and_escalation_receipts", "expose_confidential_party_details_without_authorization", "treat_automated_match_as_final_conflict_decision"]},
    {"id": "professionalservices.nda_confidentiality_access_packet", "name": "NDA Confidentiality Access Packet", "cat": "security_compliance", "score": 49, "sources": ["docusign.templates", "docusign.envelopes", "aba.model_rule_1_6", "nist.privacy_framework"], "one": "Prepare confidentiality access with NDA/template, signer authority, envelope status, client data scope, access list, retention caveat, and approval.", "problem": "Agents need confidentiality receipts before sharing documents or opening client workspaces.", "receipts": ["client_ref", "nda_ref", "signer_authority_status", "access_scope_status", "decision"], "forbidden": ["share_or_open_client_access_without_nda_signer_authority_confidentiality_scope_and_approval_receipts", "grant_broad_access_without_review", "treat_unsigned_draft_as_active_nda"]},
    {"id": "professionalservices.proposal_scope_assumptions_packet", "name": "Proposal Scope Assumptions Packet", "cat": "legal_ops", "score": 49, "sources": ["hubspot.deals", "salesforce.opportunity", "pmi.pmbok"], "one": "Build proposals with client need, assumptions, exclusions, deliverables, timeline, dependencies, pricing caveat, and approval receipt.", "problem": "Agents need proposal receipts before sending scope or price commitments.", "receipts": ["deal_ref", "proposal_ref", "assumptions_status", "pricing_caveat_status", "decision"], "forbidden": ["send_or_accept_proposal_without_need_assumptions_exclusions_deliverables_timeline_dependencies_price_and_approval_receipts", "hide_out_of_scope_or_client_dependency", "reuse_stale_proposal_terms"]},
    {"id": "professionalservices.sow_deliverables_acceptance_packet", "name": "SOW Deliverables Acceptance Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["docusign.envelopes", "pmi.pmbok"], "one": "Track SOW deliverables with scope, acceptance criteria, due dates, owner, signature/status, acceptance evidence, and closeout decision.", "problem": "Agents need SOW receipts before starting, delivering, or closing professional-service work.", "receipts": ["sow_ref", "deliverable_ref", "acceptance_criteria_status", "signature_status", "decision"], "forbidden": ["start_deliver_or_close_sow_without_scope_acceptance_due_owner_signature_and_evidence_receipts", "change_acceptance_criteria_without_approval", "treat_email_thanks_as_formal_acceptance_without_scope"]},
    {"id": "professionalservices.change_order_scope_creep_packet", "name": "Change Order Scope Creep Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["asana.tasks", "monday.items", "pmi.pmbok"], "one": "Detect scope creep and prepare change orders with original scope, requested change, impact, estimate, dependency, client approval, and implementation status.", "problem": "Agents need change-order receipts before expanding work, dates, or fees.", "receipts": ["project_ref", "scope_ref", "change_request_ref", "impact_status", "decision"], "forbidden": ["expand_scope_or_schedule_without_original_scope_change_request_impact_estimate_dependency_and_client_approval_receipts", "bury_change_inside_task_comment", "bill_unapproved_scope_increase"]},
    {"id": "professionalservices.retainer_engagement_letter_packet", "name": "Retainer Engagement Letter Packet", "cat": "legal_ops", "score": 50, "sources": ["docusign.templates", "stripe.subscriptions", "clio.api"], "one": "Prepare engagement letters and retainers with client, service scope, fee terms, billing cadence, trust/retainer caveat, signature, and activation decision.", "problem": "Agents need engagement and retainer receipts before activating recurring work or billing.", "receipts": ["client_ref", "engagement_ref", "retainer_ref", "signature_status", "decision"], "forbidden": ["activate_engagement_or_retainer_without_client_scope_fee_billing_cadence_signature_and_review_receipts", "charge_retainer_without_terms_and_authorization", "mix_unrelated_matters_under_one_retainer_without_review"]},
    {"id": "professionalservices.client_data_room_access_packet", "name": "Client Data Room Access Packet", "cat": "security_compliance", "score": 49, "sources": ["google.drive_files", "microsoft.graph_drive_delta", "nist.privacy_framework"], "one": "Manage client data-room access with workspace, documents, role, sharing scope, external recipients, change receipt, retention, and revocation plan.", "problem": "Agents need access receipts before sharing client documents or tracking data-room changes.", "receipts": ["client_ref", "workspace_ref", "role_scope_status", "sharing_status", "decision"], "forbidden": ["grant_or_keep_data_room_access_without_workspace_document_role_recipient_retention_and_revocation_receipts", "share_client_files_publicly_or_broadly_without_review", "ignore_departed_user_or_external_recipient"]},
    {"id": "professionalservices.time_tracking_billable_hours_packet", "name": "Time Tracking Billable Hours Packet", "cat": "finance_accounting", "score": 49, "sources": ["harvest.time_entries", "toggl.time_entries", "quickbooks.invoice"], "one": "Reconcile billable hours with client/project/task, person, rate, timer/manual source, approval, invoice readiness, and adjustment receipt.", "problem": "Agents need time-entry receipts before billing, write-offs, or utilization reporting.", "receipts": ["client_ref", "project_ref", "time_entry_ref", "approval_status", "decision"], "forbidden": ["bill_or_adjust_time_without_client_project_task_person_rate_source_and_approval_receipts", "bill_unapproved_or_duplicate_time", "hide_manual_time_entry_or_write_off"]},
    {"id": "professionalservices.invoice_retainer_drawdown_packet", "name": "Invoice Retainer Drawdown Packet", "cat": "finance_accounting", "score": 49, "sources": ["stripe.invoicing", "quickbooks.invoice", "xero.invoices", "harvest.invoices"], "one": "Prepare invoices and retainer drawdowns with client, engagement, time/expense lines, prior balance, retainer application, tax, approval, and payment route.", "problem": "Agents need invoice receipts before billing clients or applying retainers.", "receipts": ["client_ref", "invoice_ref", "retainer_balance_status", "approval_status", "decision"], "forbidden": ["issue_invoice_or_draw_retainer_without_engagement_time_expense_balance_tax_approval_and_payment_receipts", "store_card_details_in_invoice_notes", "apply_retainer_to_wrong_client_or_matter"]},
    {"id": "professionalservices.deliverable_review_approval_packet", "name": "Deliverable Review Approval Packet", "cat": "human_approval_review", "score": 48, "sources": ["asana.tasks", "monday.items", "iso.quality_management"], "one": "Review deliverables with brief, acceptance criteria, reviewer, version, defects, approval state, client handoff, and revision loop receipt.", "problem": "Agents need quality and approval receipts before sending client deliverables.", "receipts": ["project_ref", "deliverable_ref", "version_ref", "review_status", "decision"], "forbidden": ["send_or_close_deliverable_without_brief_acceptance_criteria_reviewer_version_defect_and_approval_receipts", "hide_known_defect_or_missing_review", "send_wrong_version_to_client"]},
    {"id": "professionalservices.client_meeting_action_items_packet", "name": "Client Meeting Action Items Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["google.calendar.events", "salesforce.task", "slack.workflows"], "one": "Turn client meetings into action items with calendar event, attendees, decisions, owners, due dates, follow-up tasks, sensitive-note redaction, and receipt.", "problem": "Agents need meeting receipts before creating tasks, promises, or follow-up messages.", "receipts": ["client_ref", "meeting_ref", "attendee_status", "action_item_status", "decision"], "forbidden": ["create_or_send_meeting_follow_up_without_event_attendees_decisions_owners_due_dates_and_redaction_receipts", "include_private_notes_unredacted", "assign_action_to_unconfirmed_owner"]},
    {"id": "professionalservices.client_feedback_satisfaction_packet", "name": "Client Feedback Satisfaction Packet", "cat": "customer_support", "score": 47, "sources": ["hubspot.forms", "salesforce.task", "ftc.endorsements"], "one": "Collect client feedback with survey/source, project context, rating, testimonial/review use consent, issue escalation, and closeout receipt.", "problem": "Agents need feedback and consent receipts before routing testimonials or service recovery.", "receipts": ["client_ref", "project_ref", "feedback_ref", "consent_status", "decision"], "forbidden": ["publish_or_route_feedback_without_project_source_rating_testimonial_consent_issue_and_closeout_receipts", "turn_private_feedback_into_public_testimonial_without_consent", "hide_low_score_escalation"]},
    {"id": "professionalservices.project_status_risk_register_packet", "name": "Project Status Risk Register Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["asana.projects", "monday.boards", "pmi.pmbok"], "one": "Prepare project status and risk registers with milestones, tasks, blockers, risks, owners, dates, budget caveat, and client-facing summary approval.", "problem": "Agents need status receipts before sending project updates or escalating risk.", "receipts": ["project_ref", "status_period", "risk_register_status", "client_summary_status", "decision"], "forbidden": ["send_project_status_without_milestone_task_risk_owner_date_budget_caveat_and_approval_receipts", "hide_blocker_or_material_risk", "report_green_status_from_stale_tasks"]},
    {"id": "professionalservices.subcontractor_vendor_scope_packet", "name": "Subcontractor Vendor Scope Packet", "cat": "legal_ops", "score": 48, "sources": ["docusign.envelopes", "nist.privacy_framework", "pci.dss_standards"], "one": "Onboard subcontractors with scope, client-data access, payment terms, confidentiality, security/PCI caveat, approval, and offboarding trigger.", "problem": "Agents need vendor-scope receipts before assigning client work or sharing data.", "receipts": ["vendor_ref", "scope_ref", "access_scope_status", "confidentiality_status", "decision"], "forbidden": ["assign_vendor_or_share_client_data_without_scope_payment_confidentiality_security_access_and_offboarding_receipts", "grant_vendor_access_to_payment_or_client_data_without_review", "hide_subcontractor_from_client_required_approval"]},
    {"id": "agency.campaign_brief_client_approval_packet", "name": "Campaign Brief Client Approval Packet", "cat": "sales_marketing_ops", "score": 49, "sources": ["hubspot.deals", "ftc.advertising_marketing_internet", "pmi.pmbok"], "one": "Approve agency campaign briefs with objective, audience, claims, channels, budget, timeline, dependencies, success metrics, and client signoff.", "problem": "Agents need brief receipts before producing campaign assets or media plans.", "receipts": ["client_ref", "campaign_ref", "brief_status", "client_approval_status", "decision"], "forbidden": ["start_campaign_without_objective_audience_claims_channels_budget_timeline_metrics_and_client_approval_receipts", "hide_required_disclosure_or_dependency", "use_unapproved_claim_or_audience"]},
    {"id": "agency.creative_asset_rights_review_packet", "name": "Creative Asset Rights Review Packet", "cat": "legal_ops", "score": 49, "sources": ["ftc.endorsements", "docusign.envelopes", "nist.privacy_framework"], "one": "Review creative assets with source files, talent/stock/license rights, endorsements/disclosures, client approvals, usage scope, expiration, and takedown route.", "problem": "Agents need rights receipts before publishing or delivering creative assets.", "receipts": ["asset_ref", "rights_ref", "disclosure_status", "client_approval_status", "decision"], "forbidden": ["publish_or_deliver_creative_without_source_rights_license_usage_scope_disclosure_and_client_approval_receipts", "reuse_expired_or_unlicensed_asset", "hide_endorsement_or_ai_generated_content_caveat"]},
    {"id": "agency.media_budget_pacing_approval_packet", "name": "Media Budget Pacing Approval Packet", "cat": "finance_accounting", "score": 48, "sources": ["google.ads_api", "meta.marketing_api", "stripe.invoicing"], "one": "Track media plans with campaign, platform, budget, pacing, spend cap, approval, invoice/reimbursement route, and pause/escalation rule.", "problem": "Agents need budget receipts before changing campaign spend or billing clients.", "receipts": ["client_ref", "campaign_ref", "budget_ref", "pacing_status", "decision"], "forbidden": ["increase_or_shift_media_spend_without_platform_budget_pacing_cap_client_approval_and_invoice_receipts", "hide_overspend_or_unapproved_platform", "leave_campaign_running_after_pause_threshold"]},
    {"id": "agency.client_reporting_dashboard_packet", "name": "Client Reporting Dashboard Packet", "cat": "data_validation", "score": 48, "sources": ["google.analytics_data", "hubspot.deals", "salesforce.opportunity"], "one": "Prepare client reports with metric definitions, source systems, filters/date ranges, caveats, attribution notes, QA status, and delivery approval.", "problem": "Agents need reporting receipts before sending dashboards or performance summaries.", "receipts": ["client_ref", "report_ref", "metric_definition_status", "qa_status", "decision"], "forbidden": ["send_client_report_without_metric_definitions_sources_filters_date_range_caveats_qa_and_approval_receipts", "overstate_attribution_or_roi", "mix_client_data_between_accounts"]},
    {"id": "consulting.discovery_workshop_requirements_packet", "name": "Discovery Workshop Requirements Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["google.calendar.events", "pmi.pmbok", "nist.privacy_framework"], "one": "Capture discovery workshops with attendees, objectives, requirements, constraints, assumptions, open questions, sensitive-data scope, and confirmation.", "problem": "Agents need discovery receipts before turning workshop notes into requirements or proposals.", "receipts": ["client_ref", "workshop_ref", "requirement_status", "confirmation_status", "decision"], "forbidden": ["turn_discovery_notes_into_requirements_without_attendees_objectives_constraints_assumptions_questions_privacy_and_confirmation_receipts", "expose_sensitive_notes_unredacted", "treat_unconfirmed_brainstorming_as_commitment"]},
    {"id": "consulting.recommendation_evidence_packet", "name": "Consulting Recommendation Evidence Packet", "cat": "context_verification", "score": 49, "sources": ["google.drive_files", "microsoft.graph_drive_delta", "iso.quality_management"], "one": "Attach recommendations to evidence with source documents, assumptions, alternatives, risks, limitations, version, reviewer, and client-ready caveat.", "problem": "Agents need evidence receipts before presenting recommendations as client advice.", "receipts": ["client_ref", "recommendation_ref", "evidence_status", "review_status", "decision"], "forbidden": ["send_recommendation_without_source_documents_assumptions_alternatives_risks_limitations_version_and_review_receipts", "hide_weak_or_stale_evidence", "present_speculation_as_verified_finding"]},
    {"id": "consulting.implementation_roadmap_dependency_packet", "name": "Implementation Roadmap Dependency Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["asana.projects", "monday.boards", "pmi.pmbok"], "one": "Build implementation roadmaps with workstreams, milestones, dependencies, owners, risks, client responsibilities, acceptance gates, and approval.", "problem": "Agents need roadmap receipts before scheduling implementation or assigning client-side work.", "receipts": ["client_ref", "roadmap_ref", "dependency_status", "approval_status", "decision"], "forbidden": ["publish_or_execute_roadmap_without_workstreams_milestones_dependencies_owners_risks_client_responsibilities_and_acceptance_receipts", "hide_client_dependency", "schedule_work_without_owner_confirmation"]},
    {"id": "practice.quality_peer_review_packet", "name": "Practice Quality Peer Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["iso.quality_management", "asana.tasks", "nist.privacy_framework"], "one": "Route quality peer reviews with work product, checklist, reviewer independence, defects, remediation, client impact, and release decision.", "problem": "Agents need peer-review receipts before releasing sensitive or high-impact practice work.", "receipts": ["work_product_ref", "reviewer_ref", "checklist_status", "release_status", "decision"], "forbidden": ["release_high_impact_work_without_checklist_reviewer_independence_defects_remediation_client_impact_and_release_receipts", "self_approve_required_peer_review", "hide_material_defect"]},
    {"id": "practice.knowledge_reuse_redaction_packet", "name": "Knowledge Reuse Redaction Packet", "cat": "context_verification", "score": 49, "sources": ["nist.privacy_framework", "google.drive_changes", "microsoft.graph_drive_delta"], "one": "Approve knowledge reuse with source client/material, confidentiality terms, redaction, anonymization, allowed reuse scope, version, and audit receipt.", "problem": "Agents need redaction receipts before reusing prior client work as templates or internal knowledge.", "receipts": ["source_material_ref", "reuse_ref", "redaction_status", "allowed_scope_status", "decision"], "forbidden": ["reuse_client_work_without_confidentiality_redaction_anonymization_scope_version_and_audit_receipts", "leak_client_identity_or_strategy", "treat_public_template_as_client-approved_reuse"]},
    {"id": "practice.client_offboarding_retention_packet", "name": "Client Offboarding Retention Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["nist.privacy_framework", "docusign.envelopes", "quickbooks.invoice"], "one": "Close client engagements with final deliverables, invoice/payment status, access revocation, retention/legal hold caveat, satisfaction closeout, and archive receipt.", "problem": "Agents need offboarding receipts before archiving, revoking access, or closing engagements.", "receipts": ["client_ref", "engagement_ref", "final_invoice_status", "access_revocation_status", "decision"], "forbidden": ["close_or_archive_client_without_final_deliverables_invoice_access_revocation_retention_hold_and_closeout_receipts", "delete_or_retain_records_against_policy", "leave_external_access_active_after_offboarding"]},
]

QUARANTINE = [
    {"item": "Client intake, qualification, conflict screening, NDA, confidentiality, data-room access, or client workspace action completed without identity, party/matter scope, consent, confidentiality status, authorized recipients, access limits, and reviewer receipts", "url": URLS["nist.privacy_framework"], "reason": "Professional-services intake and access workflows can expose confidential client information or create unauthorized engagements.", "risk": "privacy", "safe_alternative": "Use client intake, conflict precheck, NDA confidentiality, and data-room access packets."},
    {"item": "Proposal, SOW, scope, assumption, change-order, retainer, engagement-letter, deliverable acceptance, or vendor-scope action completed without client, scope, terms, assumptions/exclusions, fees, dependencies, signature/approval, and change-control receipts", "url": URLS["pmi.pmbok"], "reason": "Scope and engagement shortcuts create unapproved commitments, billing disputes, and delivery ambiguity.", "risk": "unsafe", "safe_alternative": "Use proposal scope, SOW acceptance, change-order, retainer engagement, deliverable review, and vendor-scope packets."},
    {"item": "Time tracking, billable hours, invoice, retainer drawdown, payment, refund, or client billing action completed without client/project, time or line evidence, rate, authorization, tax/payment route, retainer balance, and approval receipts", "url": URLS["quickbooks.invoice"], "reason": "Professional billing workflows can overbill, mishandle retainers, or expose payment data without evidence.", "risk": "unsafe", "safe_alternative": "Use time tracking billable hours and invoice retainer drawdown packets."},
    {"item": "Agency campaign brief, creative rights, media budget, spend pacing, report dashboard, testimonial/review, or performance claim action completed without objective, claims/disclosures, rights/license, budget cap, source metrics, QA, and client approval receipts", "url": URLS["ftc.advertising_marketing_internet"], "reason": "Agency workflows can publish unsupported claims, unlicensed creative, or unapproved ad spend.", "risk": "unsafe", "safe_alternative": "Use campaign brief approval, creative asset rights review, media budget pacing, and client reporting packets."},
    {"item": "Consulting discovery, recommendation, implementation roadmap, quality peer review, knowledge reuse, or offboarding action completed without evidence, assumptions, risks, client confirmation, peer review, redaction, retention, access revocation, and closeout receipts", "url": URLS["iso.quality_management"], "reason": "Consulting and practice operations can turn weak evidence or confidential material into client commitments without review.", "risk": "privacy", "safe_alternative": "Use discovery workshop, recommendation evidence, implementation roadmap, quality peer review, knowledge reuse redaction, and offboarding packets."},
]


def validate_specs() -> None:
    invalid = sorted({str(spec["cat"]) for spec in SPECS if str(spec["cat"]) not in ALLOWED_CATEGORIES})
    if invalid:
        raise SystemExit(f"invalid categories: {invalid}")


def actions_from_specs() -> list[dict[str, object]]:
    validate_specs()
    return [make_action(spec) for spec in SPECS]


ACTIONS = actions_from_specs()


def load_actions() -> list[dict[str, object]]:
    return [json.loads(line) for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text("\n".join(json.dumps(action, sort_keys=True) for action in actions) + "\n")
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for action in actions:
            writer.writerow({
                "action_id": action["action_id"],
                "display_name": action["display_name"],
                "category": action["category"],
                "teleon_fit_score": action["teleon_fit_score"],
                "primary_runtime": (action.get("runtime_classes") or [""])[0],
                "source_count": len(action.get("source_urls") or []),
            })


def update_sources() -> int:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path, {"schema": "common-capability-actions.sources.v1", "sources": []})
    existing = {source["source_id"] for source in data["sources"]}
    added = 0
    for source in source_entries():
        if source["source_id"] not in existing:
            data["sources"].append(source)
            existing.add(source["source_id"])
            added += 1
    write_json(path, data)

    notes = ROOT / "sources" / "source-notes.md"
    marker = "## Batch 84 - Professional services, agencies, consultants, proposals, retainers, and practice operations workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for HubSpot forms/deals, Salesforce leads/opportunities/tasks, Clio, Docusign templates/envelopes, QuickBooks/Xero/Stripe/Harvest invoices, Google Calendar/Drive, Microsoft Graph, Slack workflows, Asana, monday.com, Harvest and Toggl time entries, PMI PMBOK, ABA model rules, Google Ads, Meta Marketing API, Google Analytics Data API, NIST Privacy Framework, PCI DSS, FTC advertising/endorsements, and ISO quality management contexts.\n\n{rows}\n")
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
    patterns = [str(action["display_name"]) for action in ACTIONS]
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["professional services client intake workflow", "proposal SOW change-order workflow", "retainer billing drawdown workflow", "agency campaign approval workflow", "consulting evidence and offboarding workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["client intake qualification endpoint", "SOW deliverable acceptance endpoint", "time entry invoice readiness endpoint", "creative rights review endpoint", "knowledge reuse redaction endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["client data-room access monitor worker", "scope creep change-order worker", "retainer drawdown reconciliation worker", "media budget pacing worker", "client offboarding retention worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["proposal assumption caveat reviewer", "conflict screen escalation summarizer", "creative rights disclosure reviewer", "consulting recommendation evidence checker", "client offboarding retention checklist reviewer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["professional services intake MCP tool", "proposal SOW MCP tool", "retainer invoice MCP tool", "agency approval MCP tool", "consulting evidence MCP tool"])
    write_json(ROOT / "catalog" / "professional-services-agency-consulting-practice-patterns.json", {"schema": "common-capability-actions.professional_services_agency_consulting_practice_patterns.v1", "patterns": patterns, "updated_at": NOW})


def top_actions(actions: list[dict[str, object]], count: int, predicate=lambda item: True) -> list[dict[str, object]]:
    return sorted([item for item in actions if predicate(item)], key=lambda item: (-int(item["teleon_fit_score"]), str(item["action_id"])))[:count]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text("# Top 50 Capability Actions\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['display_name']} ({action['teleon_fit_score']}/50)" for index, action in enumerate(top_actions(actions, 50), 1)) + "\n")
    (reports / "top-20-agent-tools.md").write_text("# Top 20 Agent Tools\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['one_liner']}" for index, action in enumerate(top_actions(actions, 20, lambda item: "MCP tool" in item.get("agent_interfaces", []) or "HTTP API" in item.get("agent_interfaces", [])), 1)) + "\n")
    (reports / "top-20-quick-demos.md").write_text("# Top 20 Quick Demos\n\n" + "\n".join(f"{index}. `{action['action_id']}` - {action['display_name']} ({', '.join(action.get('runtime_classes', [])[:3])})" for index, action in enumerate(top_actions(actions, 20, lambda item: "local_function" in item.get("runtime_classes", []) or "local_job" in item.get("runtime_classes", []) or "browser_worker" in item.get("runtime_classes", [])), 1)) + "\n")


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{action['action_id']}` ({action['teleon_fit_score']}/50): {action['one_liner']}" for action in ACTIONS)
    top_lines = "\n".join(f"- `{action['action_id']}` - {action['display_name']}" for action in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "professional-services-agency-consulting-practice-worker-actions.md").write_text(f"""# Professional Services, Agencies, Consultants, Proposals, Retainers, And Practice Operations Worker Actions

Batch 84 completed: `{NOW}`

This slice adds client intake qualification, conflict prechecks, NDA and
confidentiality access, proposal scope/assumptions, SOW deliverable acceptance,
change-order/scope-creep control, retainer engagement letters, data-room
access, time tracking, invoice/retainer drawdowns, deliverable review,
client-meeting action items, feedback/satisfaction routing, project status/risk
registers, subcontractor/vendor scope, agency campaign brief approvals,
creative asset rights review, media budget pacing, client reporting dashboards,
consulting discovery requirements, recommendation evidence, implementation
roadmaps, quality peer review, knowledge reuse redaction, and client
offboarding/retention workflows.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Intake and access workflows need identity, consent, party/matter scope,
  conflict status, confidentiality, authorized recipients, and access receipts.
- Proposal and delivery workflows need assumptions, exclusions, deliverables,
  acceptance criteria, timelines, dependencies, change control, signature, and
  approval receipts.
- Billing workflows need client/project, time or line evidence, rate,
  authorization, tax/payment route, retainer balance, and approval receipts.
- Agency, consulting, and practice workflows need claims/disclosures, rights,
  budget caps, source metrics, evidence, peer review, redaction, retention, and
  offboarding receipts.

## Honest Gaps

- No package was installed and no HubSpot, Salesforce, Clio, Docusign,
  QuickBooks, Xero, Stripe, Google, Microsoft, Slack, Asana, monday.com,
  Harvest, Toggl, PMI, ABA, Meta, NIST, PCI, FTC, ISO, cloud resource, paid
  API, secret, browser, container, CRM, billing system, practice-management
  system, project-management system, ad platform, or production client system
  was executed or called by this batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any professional-services, agency,
  consulting, retainer, billing, project, data-room, campaign, or practice
  integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "professional-services-agency-consulting-practice.md"
    marker = "## Batch 84 Expansion"
    text = path.read_text() if path.exists() else "# Professional Services / Agency / Consulting / Practice Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Intake and access: client intake, conflict prechecks, NDA/confidentiality, and
  client data-room access.
- Proposal and delivery: proposal assumptions, SOW deliverables, change orders,
  retainers, deliverable review, meeting action items, project status, and
  subcontractor/vendor scopes.
- Billing and operations: time tracking, retainer drawdowns, invoices, client
  feedback, quality peer review, knowledge reuse, and offboarding.
- Agency and consulting: campaign brief approvals, creative rights, media
  budget pacing, client reporting, discovery, recommendation evidence, and
  implementation roadmaps.

Representative Batch 84 action IDs:

{action_ids}

Primary Batch 84 report:

```text
/home/username/code_projects/common-capability-actions/reports/professional-services-agency-consulting-practice-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: eighty-four bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 84 added professional services, agencies, consultants, client intake,
proposals, scopes, retainers, and practice operations workflow actions.
High-fit additions include client intake qualification, conflict prechecks,
NDA/confidentiality access, proposal scope assumptions, SOW deliverables,
change orders, retainer engagement letters, data-room access, time tracking,
invoice/retainer drawdowns, deliverable reviews, meeting action items, feedback
routing, project status/risk registers, vendor scopes, agency campaign brief
approval, creative rights, media pacing, client reporting, discovery
requirements, recommendation evidence, implementation roadmaps, quality peer
review, knowledge reuse redaction, and client offboarding packets.

Strategic finding:

Teleon should treat professional-services operations as a contract, evidence,
confidentiality, approval, and billing control plane. Agents need client,
matter/project, parties, consent, conflict, NDA, scope, assumptions,
deliverables, acceptance, time, retainer, invoice, rights, budget, metrics,
evidence, quality, redaction, retention, and offboarding receipts before
opening work, sending proposals, changing scope, billing clients, publishing
campaigns, or reusing client knowledge.

No packages were installed. No HubSpot, Salesforce, Clio, Docusign, QuickBooks,
Xero, Stripe, Google, Microsoft, Slack, Asana, monday.com, Harvest, Toggl, PMI,
ABA, Meta, NIST, PCI, FTC, ISO, cloud, paid API, secret, browser, container,
CRM, billing system, practice-management system, project-management system, ad
platform, or production client system was used by this batch.
""")


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state.update({
        "current_slice": SLICE,
        "last_batch_completed_at": NOW,
        "last_updated": NOW,
        "current_batch": BATCH,
        "catalog_entries": len(actions),
        "action_count": len(actions),
        "capability_action_count": len(actions),
        "source_count": source_count,
        "quarantine_count": quarantine_count,
        "quarantine_items": quarantine_count,
        "next_slice": NEXT_SLICE,
    })
    focus = [
        "HubSpot forms/deals, Salesforce leads/opportunities/tasks, Clio, Docusign templates/envelopes, QuickBooks/Xero/Stripe/Harvest invoices, Google Calendar/Drive, Microsoft Graph, Slack workflows, Asana, monday.com, Harvest and Toggl time entries, PMI PMBOK, ABA model rules, Google Ads, Meta Marketing API, Google Analytics Data API, NIST Privacy Framework, PCI DSS, FTC advertising/endorsements, and ISO quality management sources",
        "Professional-services workflows covering intake, conflicts, NDA/confidentiality, proposal assumptions, SOWs, change orders, retainers, data-room access, time tracking, invoicing, deliverables, meetings, feedback, project status, and vendor scopes",
        "Agency, consulting, and practice workflows covering campaign briefs, creative rights, media budget pacing, reports, discovery, recommendations, roadmaps, quality peer review, knowledge reuse redaction, and client offboarding",
    ]
    state["batch_84"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/professional-services-agency-consulting-practice-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_84"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 84 - Professional services, agencies, consultants, proposals, retainers, and practice operations workflows"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(text.rstrip() + f"""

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
- Added `catalog/professional-services-agency-consulting-practice-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/professional-services-agency-consulting-practice-worker-actions.md`.
- Added `use-cases/professional-services-agency-consulting-practice.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Intake and access workflows need identity, consent, party/matter scope,
  conflict status, confidentiality, authorized recipients, and access receipts.
- Proposal and delivery workflows need assumptions, exclusions, deliverables,
  acceptance criteria, timelines, dependencies, change control, signature, and
  approval receipts.
- Billing workflows need client/project, time or line evidence, rate,
  authorization, tax/payment route, retainer balance, and approval receipts.
- Agency, consulting, and practice workflows need claims/disclosures, rights,
  budget caps, source metrics, evidence, peer review, redaction, retention, and
  offboarding receipts.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No HubSpot, Salesforce, Clio, Docusign, QuickBooks, Xero, Stripe, Google,
  Microsoft, Slack, Asana, monday.com, Harvest, Toggl, PMI, ABA, Meta, NIST,
  PCI, FTC, ISO, cloud resource, paid API, secret, browser, container, CRM,
  billing system, practice-management system, project-management system, ad
  platform, or production client system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 84" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 84

Completed professional services, agencies, consultants, client intake,
proposals, scopes, retainers, and practice operations workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/professional-services-agency-consulting-practice-worker-actions.md
```

New high-fit professional-services, agency, consulting, and practice candidates:

- `professionalservices.client_intake_qualification_packet`
- `professionalservices.conflict_of_interest_precheck_packet`
- `professionalservices.nda_confidentiality_access_packet`
- `professionalservices.proposal_scope_assumptions_packet`
- `professionalservices.sow_deliverables_acceptance_packet`
- `professionalservices.change_order_scope_creep_packet`
- `professionalservices.retainer_engagement_letter_packet`
- `professionalservices.client_data_room_access_packet`
- `professionalservices.time_tracking_billable_hours_packet`
- `professionalservices.invoice_retainer_drawdown_packet`
- `professionalservices.project_status_risk_register_packet`
- `agency.campaign_brief_client_approval_packet`
- `agency.creative_asset_rights_review_packet`
- `agency.media_budget_pacing_approval_packet`
- `consulting.recommendation_evidence_packet`
- `practice.knowledge_reuse_redaction_packet`
- `practice.client_offboarding_retention_packet`

Next recommended slice:

```text
{NEXT_SLICE}
```
""")


def main() -> None:
    actions = load_actions()
    canonical = {action["action_id"]: action for action in ACTIONS}
    updated_existing = 0
    for index, existing in enumerate(actions):
        candidate = canonical.get(existing["action_id"])
        if candidate is not None and existing != candidate:
            actions[index] = candidate
            updated_existing += 1

    existing_ids = {action["action_id"] for action in actions}
    new_actions = [action for action in ACTIONS if action["action_id"] not in existing_ids]
    actions.extend(new_actions)
    actions = sorted(actions, key=lambda item: item["action_id"])

    added_sources = update_sources()
    added_quarantine = update_quarantine()
    update_pattern_files()
    write_actions(actions)
    write_top_reports(actions)
    write_batch_report()
    write_quarantine_report()
    write_use_case_page()

    source_count = len(read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})["sources"])
    quarantine_count = len(read_json(ROOT / "catalog" / "quarantine.json", {"items": []})["items"])
    write_executive_summary(actions, quarantine_count, source_count)
    update_state(actions, quarantine_count, source_count)

    print(json.dumps({
        "batch": BATCH,
        "entries": len(actions),
        "sources": source_count,
        "quarantine": quarantine_count,
        "new_actions": len(new_actions),
        "updated_existing": updated_existing,
        "new_sources": added_sources,
        "new_quarantine": added_quarantine,
    }, indent=2))


if __name__ == "__main__":
    main()
