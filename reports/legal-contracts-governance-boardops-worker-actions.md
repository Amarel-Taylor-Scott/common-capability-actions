# Legal, Contracts, Governance, Procurement-Adjacent, And Board-Ops Worker Actions

Batch completed: `2026-06-10T03:43:17Z`

This slice adds legal and governance capability candidates around contract
intake, e-signature preflight, template governance, clause/risk extraction,
redline review, obligation indexing, legal holds, matter privilege, outside
counsel guidelines, legal invoice review, procurement contract linkage, OCDS
validation, board packets, corporate registry snapshots, SEC filing diffs, and
open-source license obligations.

## Sources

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

## New Actions

- `legal.contract_intake_triage_packet` (49/50): Triage incoming contract requests by requester, counterparty, template, matter, agreement type, risk tier, required approvals, and legal owner.
- `legal.nda_request_approval_gate` (49/50): Gate NDA requests by party, purpose, template version, mutuality, jurisdiction, signer authority, expiration, exception clauses, and approval decision.
- `legal.contract_template_version_policy_check` (48/50): Check template name, version, jurisdiction, owner, approved clause set, merge fields, signer roles, expiration, and supersession status.
- `legal.contract_clause_extract_risk_register` (48/50): Extract clauses into a risk register covering term, renewal, termination, liability, indemnity, assignment, data protection, payment, law, and exceptions.
- `legal.contract_redline_diff_review_packet` (48/50): Create redline review packets with base document, revised document, changed clause count, materiality, reviewer, comments, and approval decision.
- `legal.contract_metadata_obligation_index` (49/50): Index contract metadata and obligations with parties, term, renewal, notice, payment, SLA, reporting, data-use, audit, and termination obligations.
- `legal.contract_renewal_notice_monitor` (49/50): Monitor renewal, auto-renew, termination, and notice windows with contract source, owner, deadline, calendar event, and escalation route.
- `legal.esignature_recipient_authority_preflight` (50/50): Validate signer roles, signing order, authority, authentication, CCs, attachments, reminders, expiration, and recipient changes before sending.
- `legal.signature_request_send_approval_gate` (50/50): Gate signature sends by document hash, template, recipients, field map, test-mode status, message, signer order, attachments, and approval receipt.
- `legal.signed_agreement_archive_custody_receipt` (49/50): Archive executed agreements with signed document hash, audit trail, signers, completion date, storage location, retention class, and custody receipt.
- `legal.legal_hold_preservation_packet` (50/50): Prepare legal hold preservation packets with matter, custodians, org unit, corpus, query, start/end dates, hold scope, approver, and release policy.
- `legal.matter_privilege_access_review` (49/50): Review matter workspace access with user, role, privilege class, document scope, external shares, last access, reviewer, and revocation decision.
- `legal.outside_counsel_guideline_review_packet` (47/50): Review outside counsel guideline compliance with matter, staffing, rates, budget, billing rules, expense limits, reporting cadence, and exceptions.
- `legal.legal_invoice_matter_budget_review` (48/50): Review legal invoices against matter, budget, purchase order, rate card, timekeeper, task codes, expenses, tax, and approval status.
- `procurement.contract_to_purchase_order_linkage_check` (49/50): Link contracts to requisitions, POs, suppliers, line items, term dates, pricing, amendments, and open contracting identifiers.
- `procurement.supplier_contract_risk_register` (48/50): Build supplier contract risk registers with entity profile, contract terms, public procurement identifiers, ownership/source handles, renewal, spend, and risk exceptions.
- `procurement.public_contract_ocds_schema_validate` (48/50): Validate public contracting records against OCDS release/package structure, parties, planning, tender, award, contract, implementation, documents, and identifiers.
- `governance.board_agenda_packet_assembly` (48/50): Assemble board agenda packets with meeting event, attendees, agenda items, owner, pre-read documents, confidentiality class, approvals, and version hashes.
- `governance.board_minutes_approval_packet` (48/50): Prepare board minutes approval packets with meeting, attendance, motions, votes, recusals, action items, draft hash, reviewer comments, and approval decision.
- `governance.board_resolution_execution_receipt` (49/50): Track board resolutions through document hash, authority, signers, consent type, execution status, storage, effective date, and custody receipt.
- `governance.corporate_entity_profile_snapshot` (49/50): Snapshot corporate entity identifiers, name, status, jurisdiction, registered office, filings, company facts, and source freshness.
- `governance.officer_director_registry_snapshot` (48/50): Snapshot officer, director, filing-person, and governance-role records with source, appointment/termination dates, entity, role, and conflict markers.
- `governance.sec_edgar_filing_diff_receipt` (49/50): Diff SEC submissions, company facts, and filing metadata by CIK, accession, form type, filing date, item, fiscal period, and source hash.
- `governance.annual_report_deadline_monitor` (47/50): Monitor annual report, confirmation statement, filing, board approval, and calendar deadlines with entity, jurisdiction, owner, reminder, and escalation status.
- `compliance.open_source_license_obligation_packet` (49/50): Prepare open-source license obligation packets with package, SPDX expression, license text URL, obligations, notices, attribution, policy decision, and review status.

## Highest-Fit Candidates

- `legal.esignature_recipient_authority_preflight` - eSignature Recipient Authority Preflight
- `legal.legal_hold_preservation_packet` - Legal Hold Preservation Packet
- `legal.signature_request_send_approval_gate` - Signature Request Send Approval Gate
- `compliance.open_source_license_obligation_packet` - Open Source License Obligation Packet
- `governance.board_resolution_execution_receipt` - Board Resolution Execution Receipt
- `governance.corporate_entity_profile_snapshot` - Corporate Entity Profile Snapshot
- `governance.sec_edgar_filing_diff_receipt` - SEC EDGAR Filing Diff Receipt
- `legal.contract_intake_triage_packet` - Contract Intake Triage Packet
- `legal.contract_metadata_obligation_index` - Contract Metadata Obligation Index
- `legal.contract_renewal_notice_monitor` - Contract Renewal Notice Monitor
- `legal.matter_privilege_access_review` - Matter Privilege Access Review
- `legal.nda_request_approval_gate` - NDA Request Approval Gate

## Teleon Takeaways

- Legal automation should mostly produce evidence packets, review queues, and
  custody receipts rather than final legal advice or binding external actions.
- Contract workflows decompose into intake, template/version check, clause and
  redline review, signer authority, signature send approval, archive custody,
  obligation indexing, renewal monitoring, and notice escalation.
- Corporate governance and board operations need source-backed meeting,
  document, minutes, resolution, registry, officer/director, and filing
  receipts.
- Procurement-adjacent legal operations connect signed contracts to suppliers,
  POs, public contract identifiers, open contracting data, and license
  obligations.

## Honest Gaps

- No package was installed and no e-signature provider, legal matter system,
  document store, legal hold system, company registry, SEC endpoint,
  procurement system, cloud resource, paid API, secret, browser, container, or
  production legal/board data was executed or called.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local legal, contract, governance, board, or
  procurement-adjacent integration is configured or healthy.
