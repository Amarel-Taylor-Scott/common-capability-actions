# Secure SDLC / Software Supply Chain / Release Provenance Use Cases

## Batch 51 Expansion

High-fit CapabilityAction families:

- Secure SDLC: SSDF mapping, secure design, secure code review, secret scan,
  SAST triage, secure release checklist, SAMM/ASVS evidence, and secure-by-
  design gates.
- Dependency governance: dependency graph inventory, alerts, Renovate policy,
  OSV results, reachability, license review, SBOM generation, and SBOM diffs.
- Provenance and signing: SLSA provenance, in-toto attestations, Sigstore
  verification, Rekor inclusion, GitHub artifact attestations, OCI digests, npm
  provenance, and PyPI trusted publishing.
- Release assurance: CSAF/VEX publication, OpenSSF Scorecard checks, package
  behavior analysis, immutable artifact promotion, and rollback evidence.

Representative Batch 51 action IDs:

- `sdlc.ssdf_practice_mapping_packet`
- `sdlc.secure_design_threat_model_gate`
- `sdlc.secure_code_review_receipt`
- `sdlc.secrets_scan_premerge_gate`
- `sdlc.sast_findings_triage_packet`
- `sdlc.release_security_checklist_gate`
- `dependency.dependency_graph_inventory_packet`
- `dependency.dependabot_alert_triage_packet`
- `dependency.renovate_update_policy_packet`
- `dependency.osv_scanner_result_reconcile`
- `dependency.transitive_dependency_reachability_packet`
- `dependency.license_policy_review_packet`
- `sbom.cyclonedx_spdx_generation_packet`
- `sbom.sbom_diff_release_gate`
- `advisory.csaf_vex_publication_packet`
- `provenance.slsa_build_provenance_packet`
- `provenance.intoto_attestation_verify_gate`
- `provenance.github_artifact_attestation_packet`
- `signing.sigstore_cosign_signature_verify_gate`
- `signing.rekor_transparency_log_inclusion_packet`
- `release.oci_image_digest_promotion_gate`
- `release.npm_package_provenance_gate`
- `release.pypi_trusted_publishing_gate`
- `supplychain.openssf_scorecard_policy_packet`
- `supplychain.package_analysis_behavior_packet`

Primary Batch 51 report:

```text
/home/username/code_projects/common-capability-actions/reports/secure-sdlc-supply-chain-worker-actions.md
```
