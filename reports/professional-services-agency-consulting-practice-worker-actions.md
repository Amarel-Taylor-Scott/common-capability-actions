# Professional Services, Agencies, Consultants, Proposals, Retainers, And Practice Operations Worker Actions

Batch 84 completed: `2026-06-10T06:12:27Z`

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

## New Actions

- `professionalservices.client_intake_qualification_packet` (49/50): Qualify new client intake with form source, identity, contact consent, need, fit criteria, sensitive-data scope, and routing decision.
- `professionalservices.conflict_of_interest_precheck_packet` (50/50): Screen conflicts with prospective client, related parties, matter/project, adverse parties, existing records, reviewer note, and waiver/escalation status.
- `professionalservices.nda_confidentiality_access_packet` (49/50): Prepare confidentiality access with NDA/template, signer authority, envelope status, client data scope, access list, retention caveat, and approval.
- `professionalservices.proposal_scope_assumptions_packet` (49/50): Build proposals with client need, assumptions, exclusions, deliverables, timeline, dependencies, pricing caveat, and approval receipt.
- `professionalservices.sow_deliverables_acceptance_packet` (49/50): Track SOW deliverables with scope, acceptance criteria, due dates, owner, signature/status, acceptance evidence, and closeout decision.
- `professionalservices.change_order_scope_creep_packet` (49/50): Detect scope creep and prepare change orders with original scope, requested change, impact, estimate, dependency, client approval, and implementation status.
- `professionalservices.retainer_engagement_letter_packet` (50/50): Prepare engagement letters and retainers with client, service scope, fee terms, billing cadence, trust/retainer caveat, signature, and activation decision.
- `professionalservices.client_data_room_access_packet` (49/50): Manage client data-room access with workspace, documents, role, sharing scope, external recipients, change receipt, retention, and revocation plan.
- `professionalservices.time_tracking_billable_hours_packet` (49/50): Reconcile billable hours with client/project/task, person, rate, timer/manual source, approval, invoice readiness, and adjustment receipt.
- `professionalservices.invoice_retainer_drawdown_packet` (49/50): Prepare invoices and retainer drawdowns with client, engagement, time/expense lines, prior balance, retainer application, tax, approval, and payment route.
- `professionalservices.deliverable_review_approval_packet` (48/50): Review deliverables with brief, acceptance criteria, reviewer, version, defects, approval state, client handoff, and revision loop receipt.
- `professionalservices.client_meeting_action_items_packet` (48/50): Turn client meetings into action items with calendar event, attendees, decisions, owners, due dates, follow-up tasks, sensitive-note redaction, and receipt.
- `professionalservices.client_feedback_satisfaction_packet` (47/50): Collect client feedback with survey/source, project context, rating, testimonial/review use consent, issue escalation, and closeout receipt.
- `professionalservices.project_status_risk_register_packet` (49/50): Prepare project status and risk registers with milestones, tasks, blockers, risks, owners, dates, budget caveat, and client-facing summary approval.
- `professionalservices.subcontractor_vendor_scope_packet` (48/50): Onboard subcontractors with scope, client-data access, payment terms, confidentiality, security/PCI caveat, approval, and offboarding trigger.
- `agency.campaign_brief_client_approval_packet` (49/50): Approve agency campaign briefs with objective, audience, claims, channels, budget, timeline, dependencies, success metrics, and client signoff.
- `agency.creative_asset_rights_review_packet` (49/50): Review creative assets with source files, talent/stock/license rights, endorsements/disclosures, client approvals, usage scope, expiration, and takedown route.
- `agency.media_budget_pacing_approval_packet` (48/50): Track media plans with campaign, platform, budget, pacing, spend cap, approval, invoice/reimbursement route, and pause/escalation rule.
- `agency.client_reporting_dashboard_packet` (48/50): Prepare client reports with metric definitions, source systems, filters/date ranges, caveats, attribution notes, QA status, and delivery approval.
- `consulting.discovery_workshop_requirements_packet` (48/50): Capture discovery workshops with attendees, objectives, requirements, constraints, assumptions, open questions, sensitive-data scope, and confirmation.
- `consulting.recommendation_evidence_packet` (49/50): Attach recommendations to evidence with source documents, assumptions, alternatives, risks, limitations, version, reviewer, and client-ready caveat.
- `consulting.implementation_roadmap_dependency_packet` (48/50): Build implementation roadmaps with workstreams, milestones, dependencies, owners, risks, client responsibilities, acceptance gates, and approval.
- `practice.quality_peer_review_packet` (49/50): Route quality peer reviews with work product, checklist, reviewer independence, defects, remediation, client impact, and release decision.
- `practice.knowledge_reuse_redaction_packet` (49/50): Approve knowledge reuse with source client/material, confidentiality terms, redaction, anonymization, allowed reuse scope, version, and audit receipt.
- `practice.client_offboarding_retention_packet` (48/50): Close client engagements with final deliverables, invoice/payment status, access revocation, retention/legal hold caveat, satisfaction closeout, and archive receipt.

## Highest-Fit Candidates

- `professionalservices.conflict_of_interest_precheck_packet` - Conflict Of Interest Precheck Packet
- `professionalservices.retainer_engagement_letter_packet` - Retainer Engagement Letter Packet
- `agency.campaign_brief_client_approval_packet` - Campaign Brief Client Approval Packet
- `agency.creative_asset_rights_review_packet` - Creative Asset Rights Review Packet
- `consulting.recommendation_evidence_packet` - Consulting Recommendation Evidence Packet
- `practice.knowledge_reuse_redaction_packet` - Knowledge Reuse Redaction Packet
- `practice.quality_peer_review_packet` - Practice Quality Peer Review Packet
- `professionalservices.change_order_scope_creep_packet` - Change Order Scope Creep Packet
- `professionalservices.client_data_room_access_packet` - Client Data Room Access Packet
- `professionalservices.client_intake_qualification_packet` - Client Intake Qualification Packet
- `professionalservices.invoice_retainer_drawdown_packet` - Invoice Retainer Drawdown Packet
- `professionalservices.nda_confidentiality_access_packet` - NDA Confidentiality Access Packet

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
