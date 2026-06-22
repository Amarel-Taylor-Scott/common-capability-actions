# Banking / Lending / Credit / Treasury / Payments Risk / Consumer Finance Use Cases

## Batch 73 Expansion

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

- `banking.kyc_cip_customer_identity_packet`
- `banking.ofac_sanctions_screening_receipt`
- `banking.bsa_aml_transaction_monitoring_packet`
- `banking.customer_due_diligence_risk_refresh_packet`
- `banking.deposit_account_opening_disclosure_packet`
- `banking.account_balance_transaction_sync_packet`
- `banking.statement_reconciliation_exception_packet`
- `banking.open_banking_consent_scope_packet`
- `payments.ach_file_originator_validation_packet`
- `payments.same_day_ach_cutoff_limit_packet`
- `payments.instant_payment_fednow_readiness_packet`
- `payments.wire_transfer_dual_control_packet`
- `payments.card_dispute_chargeback_evidence_packet`
- `payments.pci_card_data_handling_gate`
- `treasury.cash_position_liquidity_snapshot`
- `treasury.bank_counterparty_exposure_packet`
- `treasury.fx_rate_source_hedge_exposure_packet`
- `treasury.payment_run_approval_packet`
- `lending.loan_application_completeness_packet`
- `lending.adverse_action_notice_packet`
- `lending.hmda_lar_reporting_packet`
- `lending.ability_to_repay_qm_packet`
- `credit.consumer_report_permissible_purpose_packet`
- `credit.policy_exception_review_packet`
- `risk.fraud_alert_velocity_packet`

Primary Batch 73 report:

```text
/home/username/code_projects/common-capability-actions/reports/banking-lending-credit-treasury-payments-risk-consumer-finance-worker-actions.md
```
