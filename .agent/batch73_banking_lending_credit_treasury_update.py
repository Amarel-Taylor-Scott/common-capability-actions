#!/usr/bin/env python3
"""Append Batch 73 banking, lending, credit, treasury, payments-risk, and consumer-finance actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T04:28:14Z"
BATCH = 73
SLICE = "banking, lending, credit, treasury, payments risk, consumer finance, and financial operations workflows"
NEXT_SLICE = "tax, payroll compliance, statutory reporting, equity compensation, close management, and audit workflows"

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
    ("ffiec.bsa_aml_manual", "FFIEC BSA/AML Examination Manual", "https://bsaaml.ffiec.gov/", "FFIEC", "Official FFIEC context for BSA/AML risk assessment, customer due diligence, monitoring, alerts, and examination expectations."),
    ("ofac.sanctions_list_service", "OFAC Sanctions List Service", "https://ofac.treasury.gov/sanctions-list-service", "U.S. Treasury OFAC", "Official OFAC context for sanctions lists, screening sources, list updates, and compliance-sensitive matching workflows."),
    ("fincen.boi", "FinCEN Beneficial Ownership Information", "https://www.fincen.gov/boi", "FinCEN", "Official FinCEN context for beneficial ownership information, reporting companies, ownership/control, and compliance-sensitive customer due diligence."),
    ("fdic.bankfind_api", "FDIC BankFind Suite API", "https://banks.data.fdic.gov/docs/", "FDIC", "Official FDIC context for institution lookup, certification, location, financial, structural, and historical bank data APIs."),
    ("fdic.deposit_insurance", "FDIC Deposit Insurance", "https://www.fdic.gov/resources/deposit-insurance/", "FDIC", "Official FDIC context for deposit insurance, ownership categories, coverage limits, and customer disclosure caveats."),
    ("nacha.rules", "Nacha Operating Rules", "https://www.nacha.org/rules", "Nacha", "Official Nacha context for ACH operating rules, same-day ACH, risk, originator, ODFI/RDFI, return, and authorization workflows."),
    ("frbservices.fedach", "Federal Reserve FedACH Services", "https://www.frbservices.org/financial-services/ach", "Federal Reserve Financial Services", "Official Federal Reserve context for ACH services, file submission, returns, settlement, and processing windows."),
    ("frbservices.fednow", "Federal Reserve FedNow Service", "https://www.frbservices.org/financial-services/fednow", "Federal Reserve Financial Services", "Official Federal Reserve context for instant payment service readiness, participation, transaction processing, and operational windows."),
    ("frbservices.fedwire", "Federal Reserve Fedwire Funds Service", "https://www.frbservices.org/financial-services/wires", "Federal Reserve Financial Services", "Official Federal Reserve context for wire-transfer services, settlement, participant operations, and risk controls."),
    ("frbservices.fx_rates", "Federal Reserve Foreign Exchange Rates", "https://www.frbservices.org/resources/financial-services/foreign-exchange-rates", "Federal Reserve Financial Services", "Official Federal Reserve context for exchange-rate source handling and treasury revaluation evidence."),
    ("iso20022.standard", "ISO 20022", "https://www.iso20022.org/", "ISO 20022", "Official ISO 20022 context for financial message definitions, payments, reporting, and schema-based validation workflows."),
    ("openid.fapi", "OpenID Financial-grade API", "https://openid.net/wg/fapi/", "OpenID Foundation", "Official OpenID Foundation context for financial-grade API security profiles used in open-banking and high-risk financial API access."),
    ("pci.standards", "PCI Security Standards", "https://www.pcisecuritystandards.org/standards/", "PCI Security Standards Council", "Official PCI SSC context for card-data security standards, cardholder data environment, and compliance scope."),
    ("stripe.disputes", "Stripe Disputes Documentation", "https://docs.stripe.com/disputes", "Stripe", "Official Stripe context for payment disputes, evidence, chargebacks, inquiries, timelines, and dispute outcomes."),
    ("cfpb.reg_b_ecoa", "CFPB Regulation B", "https://www.consumerfinance.gov/rules-policy/regulations/1002/", "CFPB", "Official CFPB context for Equal Credit Opportunity Act Regulation B, adverse action, credit discrimination, and lending notices."),
    ("cfpb.reg_c_hmda", "CFPB Regulation C", "https://www.consumerfinance.gov/rules-policy/regulations/1003/", "CFPB", "Official CFPB context for HMDA Regulation C, loan/application registers, demographic reporting, and mortgage data submission."),
    ("cfpb.reg_z_tila", "CFPB Regulation Z", "https://www.consumerfinance.gov/rules-policy/regulations/1026/", "CFPB", "Official CFPB context for Truth in Lending Act Regulation Z, disclosures, ability-to-repay, qualified mortgage, credit cards, and consumer credit."),
    ("cfpb.reg_x_respa", "CFPB Regulation X", "https://www.consumerfinance.gov/rules-policy/regulations/1024/", "CFPB", "Official CFPB context for RESPA Regulation X, mortgage servicing, disclosures, escrow, error resolution, and borrower requests."),
    ("cfpb.reg_v_fcra", "CFPB Regulation V", "https://www.consumerfinance.gov/rules-policy/regulations/1022/", "CFPB", "Official CFPB context for FCRA Regulation V, consumer reports, disputes, identity theft, furnishing, and permissible-use controls."),
    ("cfpb.consumer_reporting_companies", "CFPB Consumer Reporting Companies", "https://www.consumerfinance.gov/consumer-tools/credit-reports-and-scores/consumer-reporting-companies/", "CFPB", "Official CFPB context for consumer reporting companies, credit reports, specialty reports, and consumer-report source handling."),
    ("cfpb.consumer_complaints", "CFPB Consumer Complaint Database", "https://www.consumerfinance.gov/data-research/consumer-complaints/", "CFPB", "Official CFPB context for consumer financial complaints, company responses, products, issues, and public complaint data caveats."),
    ("ftc.fcra", "FTC Fair Credit Reporting Act", "https://www.ftc.gov/legal-library/browse/statutes/fair-credit-reporting-act", "FTC", "Official FTC context for FCRA obligations, consumer reports, permissible purposes, adverse action, and consumer rights."),
    ("federalreserve.reg_cc", "Federal Reserve Regulation CC", "https://www.federalreserve.gov/supervisionreg/reglisting.htm", "Federal Reserve", "Official Federal Reserve regulation listing context for Regulation CC, funds availability, check collection, and deposit timing rules."),
    ("consumerfinance.hmda_data", "CFPB HMDA Data", "https://www.consumerfinance.gov/data-research/hmda/", "CFPB", "Official CFPB context for HMDA data products, submissions, data browser, and mortgage-lending public reporting."),
    ("banking.bai2_format_reference", "BAI Cash Management Balance Reporting", "https://www.bai.org/bai-file-format/", "BAI", "BAI file-format context for cash-management balance reporting, statements, and bank transaction reconciliation workflows."),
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
        "deterministic_first_path": str(spec.get("det", "collect_banking_finance_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_banking_lending_payment_treasury_or_credit_decision_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "financial_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + customer_account_payment_loan_or_case_ref + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_financial_refresh_with_same_idempotency_key_source_hash_and_policy_version")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_banking_finance_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", [
                "open_account_extend_credit_move_money_screen_customer_or_report_financial_position_without_source_policy_and_approval_receipts",
                "expose_consumer_account_card_credit_or_identity_data_without_privacy_scope_and_authorized_recipient_review",
                "treat_unverified_financial_regulatory_or_transaction_data_as_authoritative",
            ])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "customer_account_payment_loan_or_case_ref", "policy_ref", "risk_status", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenVerificationHub", "OpenReceiptHub", "OpenReviewHub", "OpenReconciliationHub", "OpenHardeningHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "banking.kyc_cip_customer_identity_packet", "name": "KYC CIP Customer Identity Packet", "cat": "security_compliance", "score": 50, "sources": ["ffiec.bsa_aml_manual", "fincen.boi", "fdic.bankfind_api"], "one": "Gate customer identity and business verification with identity evidence, beneficial ownership, institution/source checks, risk tier, and reviewer decision.", "problem": "Agents need KYC/CIP receipts before onboarding customers or preparing account-opening decisions.", "receipts": ["customer_ref", "identity_evidence_ref", "beneficial_owner_count", "risk_tier", "decision"], "forbidden": ["open_or_prepare_account_without_identity_and_ownership_receipts", "store_unscoped_identity_documents", "ignore_high_risk_customer_flags"]},
    {"id": "banking.ofac_sanctions_screening_receipt", "name": "OFAC Sanctions Screening Receipt", "cat": "security_compliance", "score": 50, "sources": ["ofac.sanctions_list_service", "ffiec.bsa_aml_manual"], "one": "Screen customers, counterparties, payees, and beneficial owners against sanctions sources with match confidence, list version, reviewer, and disposition.", "problem": "Agents need sanctions receipts before onboarding, payments, wires, payouts, or counterparty approval.", "receipts": ["subject_ref", "list_version", "match_count", "disposition", "decision"], "forbidden": ["clear_or_block_counterparty_without_list_version_and_disposition", "hide_potential_match", "auto_release_high_confidence_sanctions_match"]},
    {"id": "banking.bsa_aml_transaction_monitoring_packet", "name": "BSA AML Transaction Monitoring Packet", "cat": "security_compliance", "score": 50, "sources": ["ffiec.bsa_aml_manual", "ofac.sanctions_list_service"], "one": "Assemble AML monitoring evidence with customer risk, transaction pattern, alerts, typology, threshold, investigation notes, SAR/CTR caveat, and escalation.", "problem": "Agents need AML receipts before closing alerts, escalating cases, or summarizing suspicious activity.", "receipts": ["customer_ref", "alert_ref", "typology_ref", "risk_tier", "decision"], "forbidden": ["close_aml_alert_without_evidence_and_reviewer", "tip_off_customer_or_expose_sar_context", "ignore_policy_threshold_or_prior_alerts"]},
    {"id": "banking.customer_due_diligence_risk_refresh_packet", "name": "Customer Due Diligence Risk Refresh Packet", "cat": "context_verification", "score": 49, "sources": ["ffiec.bsa_aml_manual", "fincen.boi"], "one": "Refresh customer due diligence with ownership, expected activity, geographies, products, adverse signals, risk scoring, review cycle, and approval.", "problem": "Agents need CDD-refresh receipts before changing risk tier or continuing high-risk financial relationships.", "receipts": ["customer_ref", "review_cycle", "ownership_status", "risk_score", "decision"], "forbidden": ["change_customer_risk_tier_without_cdd_receipts", "hide_beneficial_owner_change", "skip_due_review_cycle_for_high_risk_customer"]},
    {"id": "banking.deposit_account_opening_disclosure_packet", "name": "Deposit Account Opening Disclosure Packet", "cat": "legal_ops", "score": 49, "sources": ["fdic.deposit_insurance", "cfpb.reg_b_ecoa", "federalreserve.reg_cc"], "one": "Prepare account-opening disclosures with product, fees, funds availability, deposit-insurance caveats, ownership category, eligibility, and acknowledgement.", "problem": "Agents need disclosure receipts before assisting with deposit-account opening or account-selection workflows.", "receipts": ["applicant_ref", "product_ref", "disclosure_set_hash", "ack_status", "decision"], "forbidden": ["open_or_recommend_deposit_account_without_disclosure_receipts", "misstate_fdic_coverage_or_funds_availability", "hide_fee_or_eligibility_terms"]},
    {"id": "banking.account_balance_transaction_sync_packet", "name": "Account Balance Transaction Sync Packet", "cat": "data_ingestion", "score": 48, "sources": ["openid.fapi", "banking.bai2_format_reference", "fdic.bankfind_api"], "one": "Ingest balances and transactions with account scope, consent, institution, statement period, BAI/open-banking mapping, freshness, and reconciliation hash.", "problem": "Agents need account-sync receipts before cash forecasts, reconciliation, or financial summaries.", "receipts": ["account_ref", "institution_ref", "statement_period", "freshness_timestamp", "decision"], "forbidden": ["sync_account_data_without_consent_scope_and_freshness_receipt", "mix_accounts_or_statement_periods", "expose_account_numbers_or_raw_tokens"]},
    {"id": "banking.statement_reconciliation_exception_packet", "name": "Statement Reconciliation Exception Packet", "cat": "finance_accounting", "score": 49, "sources": ["banking.bai2_format_reference", "iso20022.standard"], "one": "Reconcile bank statements with ledger transactions, imported statement lines, ISO/BAI codes, match keys, exceptions, adjustments, and approval.", "problem": "Agents need reconciliation receipts before closing cash accounts or explaining unreconciled differences.", "receipts": ["account_ref", "period_ref", "match_rate", "exception_count", "decision"], "forbidden": ["mark_cash_account_reconciled_without_exception_receipts", "force_match_unexplained_transaction", "hide_adjustment_or_bank_fee"]},
    {"id": "banking.open_banking_consent_scope_packet", "name": "Open Banking Consent Scope Packet", "cat": "security_compliance", "score": 50, "sources": ["openid.fapi", "cfpb.reg_v_fcra"], "one": "Gate open-banking access with consent, API client, scopes, accounts, duration, revocation path, FAPI security profile, and data-use purpose.", "problem": "Agents need consent receipts before accessing or sharing financial data through APIs.", "receipts": ["consent_ref", "client_ref", "scope_count", "expires_at", "decision"], "forbidden": ["access_financial_data_without_explicit_scope_and_duration", "reuse_consent_for_new_purpose", "store_api_tokens_or_account_data_without_boundary"]},
    {"id": "payments.ach_file_originator_validation_packet", "name": "ACH File Originator Validation Packet", "cat": "data_validation", "score": 50, "sources": ["nacha.rules", "frbservices.fedach", "iso20022.standard"], "one": "Validate ACH file and originator evidence with company ID, SEC code, authorization, batch controls, routing/account format, totals, returns, and ODFI approval.", "problem": "Agents need ACH receipts before submitting, approving, or troubleshooting ACH files.", "receipts": ["ach_file_ref", "originator_ref", "batch_count", "control_total", "decision"], "forbidden": ["submit_ach_without_originator_authorization_and_control_totals", "ignore_sec_code_or_return_risk", "log_full_account_numbers"]},
    {"id": "payments.same_day_ach_cutoff_limit_packet", "name": "Same Day ACH Cutoff Limit Packet", "cat": "finance_accounting", "score": 48, "sources": ["nacha.rules", "frbservices.fedach"], "one": "Check same-day ACH eligibility with amount limits, effective entry date, cutoff window, ODFI policy, returns exposure, and settlement caveat.", "problem": "Agents need timing and limit receipts before promising ACH settlement or retry behavior.", "receipts": ["payment_batch_ref", "effective_date", "cutoff_status", "limit_status", "decision"], "forbidden": ["promise_same_day_settlement_without_cutoff_and_limit_receipts", "split_payments_to_evade_policy", "hide_return_or_reversal_risk"]},
    {"id": "payments.instant_payment_fednow_readiness_packet", "name": "Instant Payment FedNow Readiness Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["frbservices.fednow", "iso20022.standard"], "one": "Assess instant-payment readiness with participant status, payment message, availability, fraud controls, limits, confirmation, reconciliation, and fallback rail.", "problem": "Agents need instant-payment receipts before routing funds through always-on payment rails.", "receipts": ["participant_ref", "payment_ref", "availability_status", "limit_status", "decision"], "forbidden": ["route_instant_payment_without_participant_limit_and_fraud_receipts", "hide_irrevocability_or_fallback_caveat", "send_payment_without_confirmation_route"]},
    {"id": "payments.wire_transfer_dual_control_packet", "name": "Wire Transfer Dual Control Packet", "cat": "human_approval_review", "score": 50, "sources": ["frbservices.fedwire", "iso20022.standard", "ofac.sanctions_list_service"], "one": "Gate wire transfers with beneficiary, bank, amount, purpose, sanctions screening, callback, dual-control approvals, cutoff, message format, and release receipt.", "problem": "Agents need wire-control receipts before preparing or releasing high-risk money movement.", "receipts": ["wire_ref", "beneficiary_ref", "amount", "approval_count", "decision"], "forbidden": ["release_wire_without_dual_control_and_sanctions_receipts", "change_beneficiary_after_approval", "skip_callback_for_new_or_changed_payee"]},
    {"id": "payments.card_dispute_chargeback_evidence_packet", "name": "Card Dispute Chargeback Evidence Packet", "cat": "finance_accounting", "score": 48, "sources": ["stripe.disputes", "pci.standards", "cfpb.consumer_complaints"], "one": "Assemble dispute evidence with charge, cardholder claim, order, fulfillment, customer communication, refund state, network deadline, PII scope, and submission decision.", "problem": "Agents need dispute receipts before submitting evidence, issuing refunds, or responding to chargebacks.", "receipts": ["dispute_ref", "charge_ref", "deadline", "evidence_count", "decision"], "forbidden": ["submit_dispute_evidence_without_deadline_and_pii_scope", "hide_refund_or_fulfillment_state", "invent_customer_communication_or_delivery_proof"]},
    {"id": "payments.pci_card_data_handling_gate", "name": "PCI Card Data Handling Gate", "cat": "security_compliance", "score": 50, "sources": ["pci.standards", "stripe.disputes"], "one": "Gate card-data handling with PCI scope, tokenization, redaction, storage boundary, cardholder data environment, evidence artifacts, and approval.", "problem": "Agents need PCI receipts before touching payment-card evidence, logs, screenshots, exports, or dispute files.", "receipts": ["artifact_ref", "pci_scope", "redaction_status", "storage_boundary", "decision"], "forbidden": ["store_or_transmit_raw_card_data_without_pci_scope", "log_pan_cvv_or_sensitive_auth_data", "attach_unredacted_card_evidence_to_dispute"]},
    {"id": "treasury.cash_position_liquidity_snapshot", "name": "Cash Position Liquidity Snapshot", "cat": "context_freshness", "score": 49, "sources": ["banking.bai2_format_reference", "iso20022.standard", "fdic.bankfind_api"], "one": "Snapshot cash position with bank accounts, balances, pending inflows/outflows, restrictions, insurance caveats, liquidity runway, and timestamp.", "problem": "Agents need liquidity receipts before recommending spend, payment timing, or treasury movements.", "receipts": ["portfolio_ref", "balance_timestamp", "account_count", "liquidity_runway", "decision"], "forbidden": ["recommend_cash_movement_from_stale_or_unreconciled_balance", "ignore_restricted_cash_or_pending_outflow", "misstate_deposit_coverage"]},
    {"id": "treasury.bank_counterparty_exposure_packet", "name": "Bank Counterparty Exposure Packet", "cat": "context_verification", "score": 48, "sources": ["fdic.bankfind_api", "fdic.deposit_insurance", "cfpb.consumer_complaints"], "one": "Assess bank counterparty exposure with institution identity, balances, deposit-insurance caveats, concentration, complaint/regulatory signals, and risk decision.", "problem": "Agents need counterparty receipts before proposing treasury concentration changes or bank-risk summaries.", "receipts": ["institution_ref", "balance_total", "coverage_caveat", "concentration_ratio", "decision"], "forbidden": ["recommend_bank_counterparty_change_without_institution_and_balance_receipts", "overstate_deposit_insurance", "hide_concentration_or_signal_caveat"]},
    {"id": "treasury.fx_rate_source_hedge_exposure_packet", "name": "FX Rate Source Hedge Exposure Packet", "cat": "finance_accounting", "score": 48, "sources": ["frbservices.fx_rates", "iso20022.standard"], "one": "Record FX exposure with currency pairs, approved rate source, exposure date, forecast/cash balance, hedge designation caveat, revaluation, and approval.", "problem": "Agents need FX receipts before revaluation, hedge summaries, or cross-currency treasury recommendations.", "receipts": ["exposure_ref", "currency_pair", "rate_source", "revaluation_amount", "decision"], "forbidden": ["revalue_or_recommend_hedge_without_rate_source_and_approval", "hide_exposure_date_or_currency_basis", "treat_unapproved_forecast_as_committed_cash"]},
    {"id": "treasury.payment_run_approval_packet", "name": "Payment Run Approval Packet", "cat": "human_approval_review", "score": 50, "sources": ["nacha.rules", "frbservices.fedwire", "iso20022.standard", "ofac.sanctions_list_service"], "one": "Gate payment runs with invoices, beneficiaries, rails, amount totals, sanctions, duplicate checks, cutoff windows, approvers, and release decision.", "problem": "Agents need payment-run receipts before batching, approving, or releasing treasury disbursements.", "receipts": ["payment_run_ref", "payment_count", "rail_set", "approval_count", "decision"], "forbidden": ["release_payment_run_without_duplicate_sanctions_and_approval_receipts", "change_amount_or_payee_after_approval", "mix_rails_without_cutoff_and_reconciliation_plan"]},
    {"id": "lending.loan_application_completeness_packet", "name": "Loan Application Completeness Packet", "cat": "data_validation", "score": 49, "sources": ["cfpb.reg_b_ecoa", "cfpb.reg_z_tila", "cfpb.reg_x_respa"], "one": "Validate loan applications with applicant, requested product, income/assets, disclosures, required fields, missing documents, timestamps, and review route.", "problem": "Agents need loan completeness receipts before underwriting handoff or borrower follow-up.", "receipts": ["application_ref", "applicant_ref", "missing_item_count", "disclosure_status", "decision"], "forbidden": ["advance_application_without_required_fields_and_disclosures", "invent_missing_income_or_asset_data", "send_unapproved_borrower_condition_notice"]},
    {"id": "lending.adverse_action_notice_packet", "name": "Adverse Action Notice Packet", "cat": "legal_ops", "score": 50, "sources": ["cfpb.reg_b_ecoa", "cfpb.reg_v_fcra", "ftc.fcra"], "one": "Prepare adverse-action notices with application, decision reasons, credit-score/source context, consumer-report notice, timing, delivery, and reviewer approval.", "problem": "Agents need notice receipts before communicating credit denials, counteroffers, or material adverse decisions.", "receipts": ["application_ref", "notice_ref", "reason_count", "consumer_report_source", "decision"], "forbidden": ["send_adverse_action_notice_without_reason_and_source_receipts", "hide_consumer_report_or_dispute_rights", "auto_decide_credit_without_human_policy_review"]},
    {"id": "lending.hmda_lar_reporting_packet", "name": "HMDA LAR Reporting Packet", "cat": "data_validation", "score": 49, "sources": ["cfpb.reg_c_hmda", "consumerfinance.hmda_data"], "one": "Validate HMDA loan/application register fields with institution, application, action taken, demographics, loan terms, geocoding, edits, and submission status.", "problem": "Agents need HMDA receipts before regulatory reporting, fair-lending analytics, or public mortgage data summaries.", "receipts": ["lar_ref", "application_count", "edit_count", "submission_status", "decision"], "forbidden": ["submit_or_publish_hmda_data_without_edit_and_privacy_receipts", "invent_demographic_or_geocoding_data", "hide_action_taken_or exemption caveat"]},
    {"id": "lending.ability_to_repay_qm_packet", "name": "Ability To Repay Qualified Mortgage Packet", "cat": "legal_ops", "score": 50, "sources": ["cfpb.reg_z_tila", "cfpb.reg_x_respa"], "one": "Assemble ATR/QM evidence with income, assets, employment, debt obligations, DTI, points/fees, product features, documentation, and underwriter decision.", "problem": "Agents need ATR/QM receipts before mortgage underwriting decisions or borrower-facing explanations.", "receipts": ["loan_ref", "borrower_ref", "atr_factor_count", "qm_status", "decision"], "forbidden": ["approve_or_explain_mortgage_without_atr_qm_evidence", "hide_points_fees_or_product_feature_caveat", "invent_income_asset_or_debt_verification"]},
    {"id": "credit.consumer_report_permissible_purpose_packet", "name": "Consumer Report Permissible Purpose Packet", "cat": "legal_ops", "score": 50, "sources": ["cfpb.reg_v_fcra", "ftc.fcra", "cfpb.consumer_reporting_companies"], "one": "Gate consumer-report access with permissible purpose, subject authorization, product/use case, report source, retention, adverse-action route, and audit trail.", "problem": "Agents need permissible-purpose receipts before pulling or using credit or specialty consumer reports.", "receipts": ["subject_ref", "permissible_purpose", "report_source", "authorization_status", "decision"], "forbidden": ["access_consumer_report_without_permissible_purpose_and_authorization", "reuse_report_for_new_purpose", "store_report_beyond_retention_or_scope"]},
    {"id": "credit.policy_exception_review_packet", "name": "Credit Policy Exception Review Packet", "cat": "human_approval_review", "score": 49, "sources": ["cfpb.reg_b_ecoa", "cfpb.reg_v_fcra", "ffiec.bsa_aml_manual"], "one": "Review credit-policy exceptions with applicant, rule breach, compensating factors, fair-lending caveats, risk grade, approval chain, and conditions.", "problem": "Agents need exception receipts before recommending non-standard approvals or declines.", "receipts": ["application_ref", "exception_ref", "compensating_factor_count", "approval_chain", "decision"], "forbidden": ["approve_credit_exception_without_policy_and_fair_lending_receipts", "hide_overrides_or_compensating_factors", "apply_exception_inconsistently_without_review"]},
    {"id": "risk.fraud_alert_velocity_packet", "name": "Fraud Alert Velocity Packet", "cat": "notification_alerting", "score": 49, "sources": ["ffiec.bsa_aml_manual", "nacha.rules", "stripe.disputes"], "one": "Detect fraud velocity with account, device/payee/payment patterns, thresholds, recent disputes/returns, sanctions/AML caveats, case owner, and hold/review route.", "problem": "Agents need fraud receipts before alerting, holding, reversing, or escalating financial activity.", "receipts": ["case_ref", "entity_ref", "velocity_metric", "alert_threshold", "decision"], "forbidden": ["hold_or_reverse_transaction_without_policy_and_review_receipts", "notify_customer_with_sensitive_investigation_detail", "ignore_false_positive_and_appeal_path"]},
]

QUARANTINE = [
    {"item": "KYC, CIP, customer due diligence, beneficial ownership, or sanctions action completed without identity, ownership, list-version, source timestamp, risk-tier, and reviewer disposition receipts", "url": URLS["ffiec.bsa_aml_manual"], "reason": "Customer onboarding and sanctions decisions affect access to financial services and regulated AML/sanctions obligations.", "risk": "privacy", "safe_alternative": "Use KYC/CIP, OFAC screening, AML monitoring, and CDD risk-refresh packets."},
    {"item": "ACH, wire, instant payment, payment run, or treasury money-movement action completed without authorization, dual control, rail/cutoff, sanctions, duplicate, reconciliation, and release receipts", "url": URLS["nacha.rules"], "reason": "Money movement is high-impact, hard to reverse, and requires rail-specific controls and approval evidence.", "risk": "unsafe", "safe_alternative": "Use ACH validation, same-day ACH, FedNow readiness, wire dual-control, and payment-run approval packets."},
    {"item": "Open banking, account sync, consumer-report, card data, dispute, or complaint action completed without consent, permissible purpose, PCI/FCRA scope, retention, redaction, and authorized-recipient receipts", "url": URLS["openid.fapi"], "reason": "Financial-data workflows expose sensitive account, identity, credit, card, and complaint data.", "risk": "privacy", "safe_alternative": "Use open-banking consent, account sync, PCI handling, dispute evidence, and permissible-purpose packets."},
    {"item": "Loan application, adverse action, HMDA, ATR/QM, credit exception, or borrower notice action completed without required fields, disclosures, report sources, fair-lending, timing, and reviewer receipts", "url": URLS["cfpb.reg_b_ecoa"], "reason": "Lending actions affect credit access, consumer rights, regulatory reporting, and fair-lending risk.", "risk": "unsafe", "safe_alternative": "Use loan completeness, adverse-action, HMDA LAR, ATR/QM, and credit exception packets."},
    {"item": "Cash position, bank counterparty exposure, FX hedge, deposit coverage, or liquidity recommendation made without balance freshness, institution source, rate source, restricted-cash, coverage, and assumption receipts", "url": URLS["fdic.bankfind_api"], "reason": "Treasury advice can materially affect liquidity, concentration, currency, and counterparty risk.", "risk": "unsafe", "safe_alternative": "Use cash position, counterparty exposure, FX exposure, and payment-run approval packets."},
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
    marker = "## Batch 73 - Banking, lending, credit, treasury, payments risk, consumer finance, and financial operations workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for BSA/AML, sanctions, beneficial ownership, bank institution lookup, deposit insurance, ACH, FedNow, Fedwire, FX rates, ISO 20022, open-banking security, PCI scope, card disputes, ECOA, HMDA, TILA, RESPA, FCRA, consumer reporting, consumer complaints, funds availability, and bank statement reconciliation workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["kyc aml sanctions workflow", "ach wire instant payment workflow", "open banking consent workflow", "loan adverse action hmda workflow", "treasury liquidity exposure workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["sanctions screening endpoint", "ach file validation endpoint", "card dispute evidence endpoint", "loan completeness endpoint", "consumer report permissible purpose endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["aml transaction monitoring worker", "bank statement reconciliation worker", "open banking sync worker", "hmda lar validation worker", "fraud velocity alert worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["adverse action notice caveat reviewer", "dispute evidence redaction reviewer", "cash liquidity assumption reviewer", "credit exception fair lending reviewer", "wire dual control risk explainer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["kyc aml MCP tool", "payment rail MCP tool", "open banking consent MCP tool", "lending compliance MCP tool", "treasury risk MCP tool"])
    write_json(ROOT / "catalog" / "banking-lending-credit-treasury-payments-risk-consumer-finance-patterns.json", {"schema": "common-capability-actions.banking_lending_credit_treasury_payments_risk_consumer_finance_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "banking-lending-credit-treasury-payments-risk-consumer-finance-worker-actions.md").write_text(f"""# Banking, Lending, Credit, Treasury, Payments Risk, Consumer Finance, And Financial Operations Worker Actions

Batch 73 completed: `{NOW}`

This slice adds KYC/CIP, sanctions screening, BSA/AML transaction monitoring,
customer due-diligence refresh, deposit-account disclosure, balance and
transaction sync, statement reconciliation, open-banking consent, ACH file
validation, same-day ACH cutoff/limit checks, FedNow readiness, wire dual
control, card dispute evidence, PCI card-data handling, treasury cash position,
bank counterparty exposure, FX rate/hedge exposure, payment-run approvals, loan
application completeness, adverse-action notices, HMDA LAR reporting, ATR/QM
review, consumer-report permissible purpose, credit-policy exception review,
and fraud velocity alerts.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Banking onboarding and monitoring workflows need identity, ownership,
  sanctions, BSA/AML, risk-tier, source-version, and reviewer receipts.
- Money-movement workflows need authorization, rail/cutoff, dual control,
  sanctions, duplicate checks, reconciliation, and release receipts.
- Credit and lending workflows need permissible purpose, disclosures, adverse
  action, fair-lending, HMDA, ATR/QM, consumer-report, and exception receipts.
- Treasury workflows need balance freshness, bank identity, concentration,
  deposit-insurance caveats, FX rate source, restricted-cash, and assumption
  receipts before liquidity or exposure recommendations.

## Honest Gaps

- No package was installed and no bank, credit bureau, payment network, ACH
  operator, FedNow/Fedwire participant, card network, treasury system, consumer
  finance provider, cloud resource, paid API, secret, browser, container, or
  production financial system was executed or called by this batch.
- Public official docs and standards were used as source context for candidate
  capability design, not as proof that any local financial integration is
  configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "banking-lending-credit-treasury-payments-risk-consumer-finance.md"
    marker = "## Batch 73 Expansion"
    text = path.read_text() if path.exists() else "# Banking / Lending / Credit / Treasury / Payments Risk / Consumer Finance Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Banking and compliance: KYC/CIP, sanctions screening, BSA/AML monitoring,
  customer due diligence, deposit disclosures, and financial-data consent.
- Payments and treasury: ACH, same-day ACH, FedNow, Fedwire, ISO 20022,
  payment-run approvals, cash position, counterparty exposure, and FX exposure.
- Credit and lending: loan completeness, adverse action, HMDA LAR reporting,
  ATR/QM, consumer-report permissible purpose, and credit-policy exceptions.
- Risk operations: fraud velocity, PCI card-data handling, dispute evidence,
  complaint context, and regulated reviewer decisions.

Representative Batch 73 action IDs:

{action_ids}

Primary Batch 73 report:

```text
/home/username/code_projects/common-capability-actions/reports/banking-lending-credit-treasury-payments-risk-consumer-finance-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: seventy-three bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 73 added banking, lending, credit, treasury, payments-risk, consumer
finance, and financial operations workflow actions. High-fit additions include
KYC/CIP, sanctions screening, BSA/AML transaction monitoring, CDD refresh,
deposit-account disclosures, account sync, statement reconciliation,
open-banking consent, ACH validation, same-day ACH cutoff checks, FedNow
readiness, wire dual control, card-dispute evidence, PCI handling, cash
position, bank counterparty exposure, FX exposure, payment-run approval, loan
application completeness, adverse-action notices, HMDA LAR reporting, ATR/QM,
consumer-report permissible purpose, credit exceptions, and fraud velocity.

Strategic finding:

Teleon should treat financial automation as regulated, high-impact workflow.
Agents need identity, ownership, sanctions, consumer-report purpose, disclosure,
rail/cutoff, dual-control, redaction, fair-lending, liquidity, rate-source, and
reviewer evidence before touching money movement, credit decisions, consumer
financial data, treasury recommendations, or compliance reporting.

No packages were installed. No bank, payment rail, credit bureau, card network,
treasury system, cloud, paid API, secret, browser, container, or production
financial system was used by this batch.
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
        "FFIEC, OFAC, FinCEN, FDIC, Nacha, Federal Reserve, ISO 20022, OpenID FAPI, PCI, Stripe, CFPB, FTC, and BAI official sources",
        "Banking workflows covering KYC/CIP, sanctions, BSA/AML, customer due diligence, deposit disclosure, account sync, open banking, statement reconciliation, and fraud velocity",
        "Financial operations workflows covering ACH, same-day ACH, FedNow, Fedwire, wire dual control, disputes, PCI scope, cash liquidity, counterparty exposure, FX, loan completeness, adverse action, HMDA, ATR/QM, and credit exceptions",
    ]
    state["batch_73"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/banking-lending-credit-treasury-payments-risk-consumer-finance-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_73"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 73 - Banking, lending, credit, treasury, payments risk, consumer finance, and financial operations workflows"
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
- Added `catalog/banking-lending-credit-treasury-payments-risk-consumer-finance-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/banking-lending-credit-treasury-payments-risk-consumer-finance-worker-actions.md`.
- Added `use-cases/banking-lending-credit-treasury-payments-risk-consumer-finance.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Banking onboarding and monitoring need identity, ownership, sanctions,
  BSA/AML, source-version, risk-tier, and reviewer receipts.
- Money movement needs authorization, rail/cutoff, dual control, sanctions,
  duplicate checks, reconciliation, and release receipts.
- Credit and lending need permissible purpose, disclosures, adverse action,
  fair-lending, HMDA, ATR/QM, consumer-report, and exception receipts.
- Treasury needs balance freshness, institution source, concentration,
  deposit-coverage caveats, FX rate source, restricted cash, and assumptions.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No bank, credit bureau, payment network, ACH operator, FedNow/Fedwire
  participant, card network, treasury system, cloud resource, paid API, secret,
  browser, container, or production financial system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 73" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 73

Completed banking, lending, credit, treasury, payments risk, consumer finance,
and financial operations workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/banking-lending-credit-treasury-payments-risk-consumer-finance-worker-actions.md
```

New high-fit banking and finance candidates:

- `banking.kyc_cip_customer_identity_packet`
- `banking.ofac_sanctions_screening_receipt`
- `banking.bsa_aml_transaction_monitoring_packet`
- `banking.open_banking_consent_scope_packet`
- `payments.ach_file_originator_validation_packet`
- `payments.instant_payment_fednow_readiness_packet`
- `payments.wire_transfer_dual_control_packet`
- `payments.pci_card_data_handling_gate`
- `treasury.cash_position_liquidity_snapshot`
- `treasury.payment_run_approval_packet`
- `lending.adverse_action_notice_packet`
- `lending.hmda_lar_reporting_packet`
- `lending.ability_to_repay_qm_packet`
- `credit.consumer_report_permissible_purpose_packet`
- `risk.fraud_alert_velocity_packet`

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
