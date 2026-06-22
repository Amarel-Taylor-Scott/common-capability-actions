# Banking, Lending, Credit, Treasury, Payments Risk, Consumer Finance, And Financial Operations Worker Actions

Batch 73 completed: `2026-06-10T04:28:14Z`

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

## New Actions

- `banking.kyc_cip_customer_identity_packet` (50/50): Gate customer identity and business verification with identity evidence, beneficial ownership, institution/source checks, risk tier, and reviewer decision.
- `banking.ofac_sanctions_screening_receipt` (50/50): Screen customers, counterparties, payees, and beneficial owners against sanctions sources with match confidence, list version, reviewer, and disposition.
- `banking.bsa_aml_transaction_monitoring_packet` (50/50): Assemble AML monitoring evidence with customer risk, transaction pattern, alerts, typology, threshold, investigation notes, SAR/CTR caveat, and escalation.
- `banking.customer_due_diligence_risk_refresh_packet` (49/50): Refresh customer due diligence with ownership, expected activity, geographies, products, adverse signals, risk scoring, review cycle, and approval.
- `banking.deposit_account_opening_disclosure_packet` (49/50): Prepare account-opening disclosures with product, fees, funds availability, deposit-insurance caveats, ownership category, eligibility, and acknowledgement.
- `banking.account_balance_transaction_sync_packet` (48/50): Ingest balances and transactions with account scope, consent, institution, statement period, BAI/open-banking mapping, freshness, and reconciliation hash.
- `banking.statement_reconciliation_exception_packet` (49/50): Reconcile bank statements with ledger transactions, imported statement lines, ISO/BAI codes, match keys, exceptions, adjustments, and approval.
- `banking.open_banking_consent_scope_packet` (50/50): Gate open-banking access with consent, API client, scopes, accounts, duration, revocation path, FAPI security profile, and data-use purpose.
- `payments.ach_file_originator_validation_packet` (50/50): Validate ACH file and originator evidence with company ID, SEC code, authorization, batch controls, routing/account format, totals, returns, and ODFI approval.
- `payments.same_day_ach_cutoff_limit_packet` (48/50): Check same-day ACH eligibility with amount limits, effective entry date, cutoff window, ODFI policy, returns exposure, and settlement caveat.
- `payments.instant_payment_fednow_readiness_packet` (49/50): Assess instant-payment readiness with participant status, payment message, availability, fraud controls, limits, confirmation, reconciliation, and fallback rail.
- `payments.wire_transfer_dual_control_packet` (50/50): Gate wire transfers with beneficiary, bank, amount, purpose, sanctions screening, callback, dual-control approvals, cutoff, message format, and release receipt.
- `payments.card_dispute_chargeback_evidence_packet` (48/50): Assemble dispute evidence with charge, cardholder claim, order, fulfillment, customer communication, refund state, network deadline, PII scope, and submission decision.
- `payments.pci_card_data_handling_gate` (50/50): Gate card-data handling with PCI scope, tokenization, redaction, storage boundary, cardholder data environment, evidence artifacts, and approval.
- `treasury.cash_position_liquidity_snapshot` (49/50): Snapshot cash position with bank accounts, balances, pending inflows/outflows, restrictions, insurance caveats, liquidity runway, and timestamp.
- `treasury.bank_counterparty_exposure_packet` (48/50): Assess bank counterparty exposure with institution identity, balances, deposit-insurance caveats, concentration, complaint/regulatory signals, and risk decision.
- `treasury.fx_rate_source_hedge_exposure_packet` (48/50): Record FX exposure with currency pairs, approved rate source, exposure date, forecast/cash balance, hedge designation caveat, revaluation, and approval.
- `treasury.payment_run_approval_packet` (50/50): Gate payment runs with invoices, beneficiaries, rails, amount totals, sanctions, duplicate checks, cutoff windows, approvers, and release decision.
- `lending.loan_application_completeness_packet` (49/50): Validate loan applications with applicant, requested product, income/assets, disclosures, required fields, missing documents, timestamps, and review route.
- `lending.adverse_action_notice_packet` (50/50): Prepare adverse-action notices with application, decision reasons, credit-score/source context, consumer-report notice, timing, delivery, and reviewer approval.
- `lending.hmda_lar_reporting_packet` (49/50): Validate HMDA loan/application register fields with institution, application, action taken, demographics, loan terms, geocoding, edits, and submission status.
- `lending.ability_to_repay_qm_packet` (50/50): Assemble ATR/QM evidence with income, assets, employment, debt obligations, DTI, points/fees, product features, documentation, and underwriter decision.
- `credit.consumer_report_permissible_purpose_packet` (50/50): Gate consumer-report access with permissible purpose, subject authorization, product/use case, report source, retention, adverse-action route, and audit trail.
- `credit.policy_exception_review_packet` (49/50): Review credit-policy exceptions with applicant, rule breach, compensating factors, fair-lending caveats, risk grade, approval chain, and conditions.
- `risk.fraud_alert_velocity_packet` (49/50): Detect fraud velocity with account, device/payee/payment patterns, thresholds, recent disputes/returns, sanctions/AML caveats, case owner, and hold/review route.

## Highest-Fit Candidates

- `banking.bsa_aml_transaction_monitoring_packet` - BSA AML Transaction Monitoring Packet
- `banking.kyc_cip_customer_identity_packet` - KYC CIP Customer Identity Packet
- `banking.ofac_sanctions_screening_receipt` - OFAC Sanctions Screening Receipt
- `banking.open_banking_consent_scope_packet` - Open Banking Consent Scope Packet
- `credit.consumer_report_permissible_purpose_packet` - Consumer Report Permissible Purpose Packet
- `lending.ability_to_repay_qm_packet` - Ability To Repay Qualified Mortgage Packet
- `lending.adverse_action_notice_packet` - Adverse Action Notice Packet
- `payments.ach_file_originator_validation_packet` - ACH File Originator Validation Packet
- `payments.pci_card_data_handling_gate` - PCI Card Data Handling Gate
- `payments.wire_transfer_dual_control_packet` - Wire Transfer Dual Control Packet
- `treasury.payment_run_approval_packet` - Payment Run Approval Packet
- `banking.customer_due_diligence_risk_refresh_packet` - Customer Due Diligence Risk Refresh Packet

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
