#!/usr/bin/env python3
"""Append Batch 33 legal, contracts, governance, and board-ops actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T03:43:17Z"
BATCH = 33
SLICE = "legal, contracts, procurement-adjacent operations, corporate governance, and board-ops worker actions"
NEXT_SLICE = "insurance, risk, claims, underwriting, real estate, facilities, and asset-management worker actions"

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

SOURCES = [
    ("docusign.envelopes", "Docusign eSignature Envelopes", "https://developers.docusign.com/docs/esign-rest-api/reference/envelopes/envelopes/", "Docusign", "Envelope API reference for e-signature workflows."),
    ("docusign.templates", "Docusign eSignature Templates", "https://developers.docusign.com/docs/esign-rest-api/reference/templates/templates/", "Docusign", "Template API reference for reusable agreement workflows."),
    ("docusign.connect", "Docusign Connect Webhooks", "https://developers.docusign.com/platform/webhooks/connect/", "Docusign", "Webhook documentation for e-signature status events."),
    ("dropbox.sign_request_send", "Dropbox Sign Send Signature Request", "https://developers.hellosign.com/api/signature-request/send", "Dropbox Sign", "Signature request API reference."),
    ("adobe.acrobat_sign_guide", "Acrobat Sign Developer Guide", "https://opensource.adobe.com/acrobat-sign/developer_guide/index.html", "Adobe", "Developer guide for agreements, signing workflows, webhooks, reminders, audit trails, and archived documents."),
    ("google.vault_holds", "Google Vault Holds API", "https://developers.google.com/vault/reference/rest/v1/matters.holds", "Google", "Vault matter hold API reference for preservation workflows."),
    ("clio.api", "Clio API Reference", "https://docs.developers.clio.com/api-reference/", "Clio", "Legal practice-management API reference."),
    ("sec.edgar.apis", "SEC EDGAR APIs", "https://www.sec.gov/search-filings/edgar-application-programming-interfaces", "SEC", "Official EDGAR API documentation for submissions and company facts."),
    ("sec.forms", "SEC Forms List", "https://www.sec.gov/about/forms/sec-forms", "SEC", "Official SEC forms overview."),
    ("companies_house.api", "Companies House API Overview", "https://developer.company-information.service.gov.uk/", "Companies House", "Official Companies House developer API overview."),
    ("ocds.standard", "Open Contracting Data Standard", "https://standard.open-contracting.org/latest/en/", "Open Contracting Partnership", "Open Contracting Data Standard documentation."),
    ("msgraph.driveitem", "Microsoft Graph DriveItem", "https://learn.microsoft.com/en-us/graph/api/resources/driveitem?view=graph-rest-1.0", "Microsoft Learn", "DriveItem resource for documents and files."),
    ("msgraph.event", "Microsoft Graph Event", "https://learn.microsoft.com/en-us/graph/api/resources/event?view=graph-rest-1.0", "Microsoft Learn", "Calendar event resource for board and meeting workflows."),
    ("spdx.spec_3_0_1", "SPDX Specification 3.0.1", "https://spdx.github.io/spdx-spec/v3.0.1/", "SPDX", "SPDX specification documentation."),
    ("spdx.license_list", "SPDX License List", "https://spdx.org/licenses/", "SPDX", "Standard license identifier list."),
    ("github.licenses", "GitHub Licenses API", "https://docs.github.com/en/rest/licenses/licenses", "GitHub Docs", "License API reference."),
    ("coupa.purchase_orders", "Coupa Purchase Orders", "https://compass.coupa.com/en-us/products/product-documentation/integration-technical-documentation/the-coupa-core-api/resources/transactional-resources/purchase-orders-api", "Coupa", "Coupa purchase order API documentation."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for i in range(max(0, 50 - total)):
        values[-1 - i] = 4
    return dict(zip(SCORE_FIELDS, values))


def contract(action_id: str, suffix: str) -> str:
    return "".join(word.capitalize() for word in re.split(r"[._-]+", action_id)) + suffix + ".v1"


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def source_entries() -> list[dict[str, object]]:
    return [
        {"source_id": sid, "title": title, "url": url, "publisher": publisher, "source_type": "official_docs", "notes": notes}
        for sid, title, url, publisher, notes in SOURCES
    ]


def src(*ids: str) -> list[str]:
    return [URLS[i] for i in ids]


def action(spec: dict[str, object]) -> dict[str, object]:
    action_id = str(spec["id"])
    receipts = list(spec.get("receipts", ["artifact_hash", "source_count", "decision"]))
    return {
        "action_id": action_id,
        "display_name": str(spec["name"]),
        "category": str(spec["cat"]),
        "one_liner": str(spec["one"]),
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "durable_workflow"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["MCP tool", "HTTP API", "CLI", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_read_only_legal_contract_governance_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_legal_commitment_or_governance_action_to_human_review")),
        "success_criteria": list(spec.get("success", [f"{receipts[0]}_recorded", "source_handles_recorded", "decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + artifact_hash + policy_version + effective_date")),
        "retry_strategy": "retry_read_only_or_draft_step_with_same_scope_policy_and_artifact_hash",
        "dlq_strategy": "dead_letter_policy_blocked_unverifiable_or_legally_binding_action_after_retry_budget",
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", False)),
            "forbidden": list(spec.get("forbidden", ["provide_legal_advice", "execute_binding_action_without_approval", "hide_source_or_reviewer"])),
        },
        "receipt_fields": receipts,
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenReconciliationHub", "OpenVerificationHub", "OpenReviewHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "legal.contract_intake_triage_packet", "name": "Contract Intake Triage Packet", "cat": "legal_ops", "score": 49, "sources": ["clio.api", "docusign.templates", "adobe.acrobat_sign_guide"], "one": "Triage incoming contract requests by requester, counterparty, template, matter, agreement type, risk tier, required approvals, and legal owner.", "problem": "Agents need structured intake before drafting or routing legal work.", "receipts": ["request_hash", "agreement_type", "risk_tier", "owner_ref", "decision"], "forbidden": ["draft_from_unknown_template", "skip_legal_owner_assignment", "hide_counterparty_or_matter_context"]},
    {"id": "legal.nda_request_approval_gate", "name": "NDA Request Approval Gate", "cat": "human_approval_review", "score": 49, "sources": ["docusign.templates", "dropbox.sign_request_send", "adobe.acrobat_sign_guide"], "one": "Gate NDA requests by party, purpose, template version, mutuality, jurisdiction, signer authority, expiration, exception clauses, and approval decision.", "problem": "Agents need NDA preflight receipts before creating or sending signature requests.", "receipts": ["party_hash", "template_hash", "mutuality", "exception_count", "decision"], "forbidden": ["send_nda_without_template_approval", "ignore_signer_authority", "alter_confidentiality_terms_without_review"]},
    {"id": "legal.contract_template_version_policy_check", "name": "Contract Template Version Policy Check", "cat": "data_validation", "score": 48, "sources": ["docusign.templates", "adobe.acrobat_sign_guide"], "one": "Check template name, version, jurisdiction, owner, approved clause set, merge fields, signer roles, expiration, and supersession status.", "problem": "Agents need approved template receipts instead of using stale or unowned agreement text.", "receipts": ["template_hash", "version", "jurisdiction", "owner_ref", "decision"], "forbidden": ["use_stale_or_unapproved_template", "drop_merge_field_requirements", "hide_superseded_template_warning"]},
    {"id": "legal.contract_clause_extract_risk_register", "name": "Contract Clause Extract Risk Register", "cat": "structured_extraction", "score": 48, "sources": ["adobe.acrobat_sign_guide", "clio.api"], "one": "Extract clauses into a risk register covering term, renewal, termination, liability, indemnity, assignment, data protection, payment, law, and exceptions.", "problem": "Agents need clause-level evidence before summarizing contract risk.", "receipts": ["contract_hash", "clause_count", "risk_count", "exception_count", "review_required"], "forbidden": ["provide_final_legal_interpretation", "invent_clause_not_in_document", "hide_missing_clause_evidence"], "runtimes": ["local_function", "queue_worker", "k8s_job", "human_review"]},
    {"id": "legal.contract_redline_diff_review_packet", "name": "Contract Redline Diff Review Packet", "cat": "document_decomposition", "score": 48, "sources": ["msgraph.driveitem", "adobe.acrobat_sign_guide"], "one": "Create redline review packets with base document, revised document, changed clause count, materiality, reviewer, comments, and approval decision.", "problem": "Agents need deterministic diff evidence before accepting or rejecting contract redlines.", "receipts": ["base_hash", "revised_hash", "changed_clause_count", "material_change_count", "decision"], "forbidden": ["accept_redline_without_diff", "hide_material_change", "rewrite_contract_text_without_review"]},
    {"id": "legal.contract_metadata_obligation_index", "name": "Contract Metadata Obligation Index", "cat": "context_verification", "score": 49, "sources": ["adobe.acrobat_sign_guide", "docusign.envelopes"], "one": "Index contract metadata and obligations with parties, term, renewal, notice, payment, SLA, reporting, data-use, audit, and termination obligations.", "problem": "Agents need obligation receipts before deadline, renewal, or compliance monitoring.", "receipts": ["contract_hash", "party_count", "obligation_count", "deadline_count", "index_hash"], "forbidden": ["index_without_source_document_hash", "invent_obligation", "ignore_privileged_or_restricted_contract"]},
    {"id": "legal.contract_renewal_notice_monitor", "name": "Contract Renewal Notice Monitor", "cat": "context_freshness", "score": 49, "sources": ["msgraph.event", "adobe.acrobat_sign_guide", "docusign.envelopes"], "one": "Monitor renewal, auto-renew, termination, and notice windows with contract source, owner, deadline, calendar event, and escalation route.", "problem": "Agents need deadline evidence before renewal or termination recommendations.", "receipts": ["contract_hash", "notice_deadline", "renewal_date", "owner_ref", "status"], "forbidden": ["miss_notice_window_due_to_stale_source", "send_notice_without_approval", "hide_auto_renewal_term"], "runtimes": ["cron_worker", "queue_worker", "cloud_function", "human_review"]},
    {"id": "legal.esignature_recipient_authority_preflight", "name": "eSignature Recipient Authority Preflight", "cat": "security_compliance", "score": 50, "sources": ["docusign.envelopes", "dropbox.sign_request_send", "adobe.acrobat_sign_guide"], "one": "Validate signer roles, signing order, authority, authentication, CCs, attachments, reminders, expiration, and recipient changes before sending.", "problem": "Agents need signer authority and recipient receipts before legally binding signature workflows.", "receipts": ["envelope_hash", "signer_count", "authority_status", "auth_method", "decision"], "forbidden": ["send_to_wrong_or_unapproved_signer", "skip_signer_auth_policy", "change_recipient_after_approval_without_review"]},
    {"id": "legal.signature_request_send_approval_gate", "name": "Signature Request Send Approval Gate", "cat": "human_approval_review", "score": 50, "sources": ["dropbox.sign_request_send", "docusign.envelopes", "adobe.acrobat_sign_guide"], "one": "Gate signature sends by document hash, template, recipients, field map, test-mode status, message, signer order, attachments, and approval receipt.", "problem": "Agents must not send legally binding signature requests without preflight and approval evidence.", "receipts": ["document_hash", "request_title", "signer_count", "field_count", "decision"], "forbidden": ["send_binding_signature_request_without_approval", "use_test_mode_as_production_proof", "hide_cc_or_attachment_requirements"], "runtimes": ["durable_workflow", "queue_worker", "human_review", "cloud_function"]},
    {"id": "legal.signed_agreement_archive_custody_receipt", "name": "Signed Agreement Archive Custody Receipt", "cat": "legal_ops", "score": 49, "sources": ["adobe.acrobat_sign_guide", "docusign.envelopes", "dropbox.sign_request_send"], "one": "Archive executed agreements with signed document hash, audit trail, signers, completion date, storage location, retention class, and custody receipt.", "problem": "Agents need contract custody evidence before citing or relying on signed agreements.", "receipts": ["agreement_hash", "audit_trail_hash", "completed_at", "storage_ref", "retention_class"], "forbidden": ["archive_without_audit_trail", "expose_signed_contract_without_scope", "drop_retention_or_custody_metadata"]},
    {"id": "legal.legal_hold_preservation_packet", "name": "Legal Hold Preservation Packet", "cat": "security_compliance", "score": 50, "sources": ["google.vault_holds", "msgraph.driveitem"], "one": "Prepare legal hold preservation packets with matter, custodians, org unit, corpus, query, start/end dates, hold scope, approver, and release policy.", "problem": "Agents need hold evidence and review before preserving or releasing potentially discoverable data.", "receipts": ["matter_hash", "custodian_count", "corpus", "query_hash", "decision"], "forbidden": ["create_or_release_hold_without_approval", "hide_custodian_or_scope", "delete_data_under_hold"]},
    {"id": "legal.matter_privilege_access_review", "name": "Matter Privilege Access Review", "cat": "security_compliance", "score": 49, "sources": ["clio.api", "msgraph.driveitem"], "one": "Review matter workspace access with user, role, privilege class, document scope, external shares, last access, reviewer, and revocation decision.", "problem": "Agents need privilege-aware access receipts before indexing or sharing legal matter context.", "receipts": ["matter_hash", "user_count", "external_share_count", "privilege_class", "decision"], "forbidden": ["index_privileged_matter_without_policy", "share_matter_docs_without_authority", "hide_external_access"]},
    {"id": "legal.outside_counsel_guideline_review_packet", "name": "Outside Counsel Guideline Review Packet", "cat": "legal_ops", "score": 47, "sources": ["clio.api", "msgraph.driveitem"], "one": "Review outside counsel guideline compliance with matter, staffing, rates, budget, billing rules, expense limits, reporting cadence, and exceptions.", "problem": "Agents need matter-guideline receipts before approving outside counsel work or invoices.", "receipts": ["matter_hash", "firm_hash", "budget_status", "exception_count", "decision"], "forbidden": ["approve_guideline_exception_without_review", "ignore_rate_or_staffing_limit", "hide_budget_overrun"]},
    {"id": "legal.legal_invoice_matter_budget_review", "name": "Legal Invoice Matter Budget Review", "cat": "finance_accounting", "score": 48, "sources": ["clio.api", "coupa.purchase_orders"], "one": "Review legal invoices against matter, budget, purchase order, rate card, timekeeper, task codes, expenses, tax, and approval status.", "problem": "Agents need legal spend receipts before invoice approval or accrual.", "receipts": ["matter_hash", "invoice_hash", "po_hash", "variance", "decision"], "forbidden": ["approve_invoice_without_matter_budget_match", "ignore_rate_card_exception", "hide_unapproved_expense"]},
    {"id": "procurement.contract_to_purchase_order_linkage_check", "name": "Contract To Purchase Order Linkage Check", "cat": "data_validation", "score": 49, "sources": ["ocds.standard", "coupa.purchase_orders", "adobe.acrobat_sign_guide"], "one": "Link contracts to requisitions, POs, suppliers, line items, term dates, pricing, amendments, and open contracting identifiers.", "problem": "Agents need contract-to-spend evidence before procurement or payment decisions.", "receipts": ["contract_hash", "po_hash", "supplier_hash", "line_count", "decision"], "forbidden": ["approve_po_without_contract_match_when_required", "ignore_amendment_or_price_mismatch", "drop_supplier_identifier"]},
    {"id": "procurement.supplier_contract_risk_register", "name": "Supplier Contract Risk Register", "cat": "security_compliance", "score": 48, "sources": ["companies_house.api", "ocds.standard", "adobe.acrobat_sign_guide"], "one": "Build supplier contract risk registers with entity profile, contract terms, public procurement identifiers, ownership/source handles, renewal, spend, and risk exceptions.", "problem": "Agents need supplier contract and public-entity evidence before risk or sourcing recommendations.", "receipts": ["supplier_hash", "entity_ref", "contract_count", "risk_count", "decision"], "forbidden": ["claim_supplier_risk_without_source", "ignore_entity_identifier_conflict", "hide_contract_exception"]},
    {"id": "procurement.public_contract_ocds_schema_validate", "name": "Public Contract OCDS Schema Validate", "cat": "data_validation", "score": 48, "sources": ["ocds.standard"], "one": "Validate public contracting records against OCDS release/package structure, parties, planning, tender, award, contract, implementation, documents, and identifiers.", "problem": "Agents need structured procurement data receipts instead of loosely scraping public contract pages.", "receipts": ["ocid", "release_count", "schema_version", "validation_error_count", "decision"], "forbidden": ["publish_invalid_ocds_record", "drop_contract_or_party_identifier", "hide_schema_error"]},
    {"id": "governance.board_agenda_packet_assembly", "name": "Board Agenda Packet Assembly", "cat": "workflow_orchestration", "score": 48, "sources": ["msgraph.event", "msgraph.driveitem"], "one": "Assemble board agenda packets with meeting event, attendees, agenda items, owner, pre-read documents, confidentiality class, approvals, and version hashes.", "problem": "Agents need board packet receipts before distributing sensitive governance materials.", "receipts": ["meeting_hash", "agenda_item_count", "document_count", "confidentiality_class", "status"], "forbidden": ["distribute_board_packet_without_approval", "include_unscoped_confidential_doc", "hide_version_change"]},
    {"id": "governance.board_minutes_approval_packet", "name": "Board Minutes Approval Packet", "cat": "human_approval_review", "score": 48, "sources": ["msgraph.event", "msgraph.driveitem"], "one": "Prepare board minutes approval packets with meeting, attendance, motions, votes, recusals, action items, draft hash, reviewer comments, and approval decision.", "problem": "Agents need governance approval evidence before treating minutes as final.", "receipts": ["meeting_hash", "minutes_hash", "motion_count", "vote_count", "decision"], "forbidden": ["finalize_minutes_without_approval", "invent_vote_or_attendee", "hide_recusal_or_conflict"]},
    {"id": "governance.board_resolution_execution_receipt", "name": "Board Resolution Execution Receipt", "cat": "human_approval_review", "score": 49, "sources": ["docusign.envelopes", "dropbox.sign_request_send", "msgraph.driveitem"], "one": "Track board resolutions through document hash, authority, signers, consent type, execution status, storage, effective date, and custody receipt.", "problem": "Agents need execution evidence before relying on board resolutions.", "receipts": ["resolution_hash", "signer_count", "effective_date", "execution_status", "decision"], "forbidden": ["treat_unsigned_resolution_as_effective", "skip_signer_authority_check", "hide_version_or_storage_ref"]},
    {"id": "governance.corporate_entity_profile_snapshot", "name": "Corporate Entity Profile Snapshot", "cat": "context_freshness", "score": 49, "sources": ["companies_house.api", "sec.edgar.apis"], "one": "Snapshot corporate entity identifiers, name, status, jurisdiction, registered office, filings, company facts, and source freshness.", "problem": "Agents need official entity context before governance, KYC, diligence, or contracting work.", "receipts": ["entity_ref", "jurisdiction", "status", "filing_count", "freshness_status"], "forbidden": ["use_unofficial_entity_status_without_marker", "hide_identifier_conflict", "present_stale_profile_as_current"], "runtimes": ["cron_worker", "local_function", "cloud_function", "k8s_job"]},
    {"id": "governance.officer_director_registry_snapshot", "name": "Officer Director Registry Snapshot", "cat": "context_verification", "score": 48, "sources": ["companies_house.api", "sec.edgar.apis"], "one": "Snapshot officer, director, filing-person, and governance-role records with source, appointment/termination dates, entity, role, and conflict markers.", "problem": "Agents need official role evidence before signer authority, diligence, or board packet checks.", "receipts": ["entity_ref", "role_count", "source_count", "conflict_count", "snapshot_hash"], "forbidden": ["claim_signer_authority_without_source", "hide_role_conflict", "expose_unnecessary_personal_data"]},
    {"id": "governance.sec_edgar_filing_diff_receipt", "name": "SEC EDGAR Filing Diff Receipt", "cat": "context_freshness", "score": 49, "sources": ["sec.edgar.apis", "sec.forms"], "one": "Diff SEC submissions, company facts, and filing metadata by CIK, accession, form type, filing date, item, fiscal period, and source hash.", "problem": "Agents need filing diffs before summarizing changes or triggering governance workflows.", "receipts": ["cik", "accession", "form_type", "filing_date", "diff_hash"], "forbidden": ["represent_as_legal_or_investment_advice", "hide_accession_or_source_url", "scrape_private_filing_portals"]},
    {"id": "governance.annual_report_deadline_monitor", "name": "Annual Report Deadline Monitor", "cat": "notification_alerting", "score": 47, "sources": ["companies_house.api", "sec.edgar.apis", "msgraph.event"], "one": "Monitor annual report, confirmation statement, filing, board approval, and calendar deadlines with entity, jurisdiction, owner, reminder, and escalation status.", "problem": "Agents need deadline receipts before escalating corporate governance work.", "receipts": ["entity_ref", "deadline_type", "due_date", "owner_ref", "status"], "forbidden": ["send_filing_or_notice_without_approval", "ignore_jurisdiction_or_entity_status", "hide_stale_deadline_source"]},
    {"id": "compliance.open_source_license_obligation_packet", "name": "Open Source License Obligation Packet", "cat": "security_compliance", "score": 49, "sources": ["spdx.spec_3_0_1", "spdx.license_list", "github.licenses"], "one": "Prepare open-source license obligation packets with package, SPDX expression, license text URL, obligations, notices, attribution, policy decision, and review status.", "problem": "Agents need license evidence before approving dependency, redistribution, product, or customer deliverable decisions.", "receipts": ["package_ref", "license_expression", "license_list_version", "obligation_count", "decision"], "forbidden": ["approve_use_without_license_source", "invent_license_obligation", "ignore_copyleft_or_notice_requirement"], "runtimes": ["local_function", "queue_worker", "k8s_job", "human_review"]},
]

ACTIONS = [action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "contract draft, signature request, board resolution, notice, filing, legal hold, or corporate-governance action executed without source document, authority, approval, idempotency key, and custody receipt", "url": URLS["docusign.envelopes"], "reason": "Legal and governance actions can create binding obligations or preservation duties.", "risk": "destructive", "safe_alternative": "Use contract intake, signature send, board resolution, legal hold, and governance approval gates with reviewer receipts."},
    {"item": "legal advice, contract interpretation, renewal decision, filing recommendation, or board-governance conclusion generated from model memory without official source, source span, and lawyer/human review", "url": URLS["sec.edgar.apis"], "reason": "Legal conclusions are high-stakes and context-specific.", "risk": "unsafe", "safe_alternative": "Emit evidence packets, risk registers, and review-required decisions rather than final legal advice."},
    {"item": "privileged matter, board packet, signed agreement, or legal-hold data indexed or shared without scope, role, confidentiality class, retention, and access review", "url": URLS["google.vault_holds"], "reason": "Legal and board materials can be privileged, confidential, or preservation-sensitive.", "risk": "privacy", "safe_alternative": "Use privilege access review, legal hold packets, board packet controls, and signed-agreement custody receipts."},
    {"item": "public registry, company profile, officer/director, or SEC filing data treated as current without source URL, identifier, accession/filing date, retrieval time, and stale-source marker", "url": URLS["companies_house.api"], "reason": "Corporate registry and filing data changes over time and must preserve official identifiers.", "risk": "unsafe", "safe_alternative": "Use entity profile, officer/director, EDGAR diff, and annual deadline snapshots with freshness receipts."},
    {"item": "open-source license, SPDX, or procurement-contract obligation classified without official license text, SPDX expression, package/source reference, and reviewer decision", "url": URLS["spdx.license_list"], "reason": "License and procurement obligation errors can affect redistribution, customer deliverables, and compliance.", "risk": "license_unclear", "safe_alternative": "Use SPDX license obligation packets and OCDS/schema-backed contract validation receipts."},
]


def load_actions() -> list[dict[str, object]]:
    return [json.loads(line) for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text("\n".join(json.dumps(a, sort_keys=True) for a in actions) + "\n")
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for a in actions:
            writer.writerow({
                "action_id": a["action_id"],
                "display_name": a["display_name"],
                "category": a["category"],
                "teleon_fit_score": a["teleon_fit_score"],
                "primary_runtime": (a.get("runtime_classes") or [""])[0],
                "source_count": len(a.get("source_urls") or []),
            })


def update_sources() -> int:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path, {"schema": "common-capability-actions.sources.v1", "sources": []})
    existing = {s["source_id"] for s in data["sources"]}
    added = 0
    for source in source_entries():
        if source["source_id"] not in existing:
            data["sources"].append(source)
            existing.add(source["source_id"])
            added += 1
    write_json(path, data)

    notes = ROOT / "sources" / "source-notes.md"
    marker = "## Batch 33 - Legal, contracts, governance, procurement-adjacent, and board-ops"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for contract intake, e-signature, legal hold, matter, filings, company registry, board packet, procurement contract, and open-source license obligation worker actions.\n\n{rows}\n")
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
    patterns = [str(a["display_name"]) for a in ACTIONS]
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["contract intake workflow", "signature approval workflow", "legal hold preservation workflow", "board packet approval workflow", "corporate filing monitor workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["e-signature recipient preflight endpoint", "legal hold packet endpoint", "EDGAR filing diff endpoint", "company registry snapshot endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["contract obligation index worker", "OCDS schema validation worker", "open-source license obligation worker", "board packet custody worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["contract risk evidence summary", "board minutes source-backed summary", "filing diff summary", "license obligation summary"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["contract evidence MCP tool", "signature preflight MCP tool", "legal hold MCP tool", "board packet MCP tool", "filing monitor MCP tool"])
    write_json(ROOT / "catalog" / "legal-contracts-governance-boardops-patterns.json", {"schema": "common-capability-actions.legal_contracts_governance_boardops_patterns.v1", "patterns": patterns, "updated_at": NOW})


def top_actions(actions: list[dict[str, object]], n: int, predicate=lambda a: True) -> list[dict[str, object]]:
    return sorted([a for a in actions if predicate(a)], key=lambda a: (-int(a["teleon_fit_score"]), str(a["action_id"])))[:n]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text("# Top 50 Capability Actions\n\n" + "\n".join(f"{i}. `{a['action_id']}` - {a['display_name']} ({a['teleon_fit_score']}/50)" for i, a in enumerate(top_actions(actions, 50), 1)) + "\n")
    (reports / "top-20-agent-tools.md").write_text("# Top 20 Agent Tools\n\n" + "\n".join(f"{i}. `{a['action_id']}` - {a['one_liner']}" for i, a in enumerate(top_actions(actions, 20, lambda a: "MCP tool" in a.get("agent_interfaces", []) or "HTTP API" in a.get("agent_interfaces", [])), 1)) + "\n")
    (reports / "top-20-quick-demos.md").write_text("# Top 20 Quick Demos\n\n" + "\n".join(f"{i}. `{a['action_id']}` - {a['display_name']} ({', '.join(a.get('runtime_classes', [])[:3])})" for i, a in enumerate(top_actions(actions, 20, lambda a: "local_function" in a.get("runtime_classes", []) or "local_job" in a.get("runtime_classes", []) or "browser_worker" in a.get("runtime_classes", [])), 1)) + "\n")


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{a['action_id']}` ({a['teleon_fit_score']}/50): {a['one_liner']}" for a in ACTIONS)
    top_lines = "\n".join(f"- `{a['action_id']}` - {a['display_name']}" for a in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "legal-contracts-governance-boardops-worker-actions.md").write_text(f"""# Legal, Contracts, Governance, Procurement-Adjacent, And Board-Ops Worker Actions

Batch completed: `{NOW}`

This slice adds legal and governance capability candidates around contract
intake, e-signature preflight, template governance, clause/risk extraction,
redline review, obligation indexing, legal holds, matter privilege, outside
counsel guidelines, legal invoice review, procurement contract linkage, OCDS
validation, board packets, corporate registry snapshots, SEC filing diffs, and
open-source license obligations.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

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
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "legal-compliance.md"
    marker = "## Batch 33 Expansion"
    text = path.read_text() if path.exists() else "# Legal / Compliance Use Cases\n"
    if marker not in text:
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Contract lifecycle: intake triage, NDA gates, template-version checks,
  clause/risk extraction, redline review, obligation indexing, renewal/notice
  monitoring, signer preflight, signature send approval, and archive custody.
- Legal operations: legal hold preservation, matter privilege access, outside
  counsel guideline review, and legal invoice/matter budget review.
- Procurement-adjacent contracts: contract-to-PO linkage, supplier contract risk
  registers, and OCDS public contract validation.
- Corporate governance and board ops: agenda packets, minutes approval,
  resolution execution receipts, entity profile snapshots, officer/director
  registry snapshots, EDGAR filing diffs, and annual deadline monitors.
- Compliance: open-source license obligation packets using SPDX and official
  license sources.

Primary Batch 33 report:

```text
/home/username/code_projects/common-capability-actions/reports/legal-contracts-governance-boardops-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: thirty-three bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 33 added legal, contracts, procurement-adjacent, corporate governance,
and board-ops actions. High-fit additions include e-signature recipient
authority preflight, signature-request send approval, legal hold preservation,
contract metadata obligation indexing, board resolution execution, corporate
entity snapshots, EDGAR filing diffs, contract-to-PO linkage, and open-source
license obligation packets.

Strategic finding:

Teleon should treat legal and governance automation as source-backed,
review-first capability governance. Stable CapabilityTasks can use different
e-signature systems, matter tools, registries, document stores, filing sources,
board workflows, procurement systems, and license standards only when source
documents, authority, approvals, custody, freshness, privilege/access scope, and
retention evidence are preserved.

No packages were installed. No e-signature provider, legal matter system,
document store, legal hold system, company registry, SEC endpoint, procurement
system, cloud resource, paid API, secret, browser, container, or production
legal/board data was used by this batch.
""")


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state.update({"current_slice": SLICE, "last_batch_completed_at": NOW, "last_updated": NOW, "current_batch": BATCH, "catalog_entries": len(actions), "capability_action_count": len(actions), "source_count": source_count, "quarantine_count": quarantine_count, "next_slice": NEXT_SLICE})
    state["batch_33"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/legal-contracts-governance-boardops-worker-actions.md", "source_focus": ["Docusign, Dropbox Sign, Acrobat Sign, Clio, and Google Vault for contract/e-signature/legal-hold patterns", "Companies House, SEC EDGAR, Microsoft Graph events/files, and Open Contracting for governance/procurement evidence", "SPDX specification/license list and GitHub Licenses API for open-source license obligation packets"]}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_33"]["primary_report"], "source_focus": state["batch_33"]["source_focus"]}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 33 - Legal, contracts, procurement-adjacent, corporate governance, and board-ops"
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
- Added `catalog/legal-contracts-governance-boardops-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/legal-contracts-governance-boardops-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `use-cases/legal-compliance.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Legal and governance automation should emit evidence packets, review queues, and custody receipts rather than final legal advice.
- E-signature actions need signer authority, template version, field map, message, test-mode, and approval checks.
- Board and corporate-governance workflows need meeting, document, resolution, registry, role, and filing source handles.
- Procurement-adjacent legal work connects contracts to POs, public contract records, suppliers, and license obligations.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No e-signature provider, legal matter system, document store, legal hold
  system, company registry, SEC endpoint, procurement system, cloud resource,
  paid API, secret, browser, container, or production legal/board data was
  called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 33" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 33

Completed legal, contracts, procurement-adjacent, corporate governance, and board-ops worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/legal-contracts-governance-boardops-worker-actions.md
```

New high-fit legal/governance candidates:

- `legal.esignature_recipient_authority_preflight`
- `legal.signature_request_send_approval_gate`
- `legal.legal_hold_preservation_packet`
- `legal.contract_metadata_obligation_index`
- `legal.contract_renewal_notice_monitor`
- `governance.board_resolution_execution_receipt`
- `governance.corporate_entity_profile_snapshot`
- `governance.sec_edgar_filing_diff_receipt`
- `procurement.contract_to_purchase_order_linkage_check`
- `compliance.open_source_license_obligation_packet`

Next recommended slice:

```text
{NEXT_SLICE}
```
""")


def main() -> None:
    actions = load_actions()
    canonical = {a["action_id"]: a for a in ACTIONS}
    updated_existing = 0
    for index, existing in enumerate(actions):
        candidate = canonical.get(existing["action_id"])
        if candidate is not None and existing != candidate:
            actions[index] = candidate
            updated_existing += 1
    existing_ids = {a["action_id"] for a in actions}
    new_actions = [a for a in ACTIONS if a["action_id"] not in existing_ids]
    actions.extend(new_actions)
    write_actions(actions)

    source_added = update_sources()
    quarantine_added = update_quarantine()
    update_pattern_files()
    write_top_reports(actions)
    write_batch_report()
    write_quarantine_report()
    write_use_case_page()

    source_registry = read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})
    quarantine = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    source_count = len(source_registry.get("sources", []))
    quarantine_count = len(quarantine.get("items", []))
    update_state(actions, quarantine_count, source_count)
    write_executive_summary(actions, quarantine_count, source_count)
    print(json.dumps({"batch": BATCH, "entries": len(actions), "sources": source_count, "quarantine": quarantine_count, "new_actions": len(new_actions), "updated_existing": updated_existing, "new_sources": source_added, "new_quarantine": quarantine_added}, indent=2))


if __name__ == "__main__":
    main()
