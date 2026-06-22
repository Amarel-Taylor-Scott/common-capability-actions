# Secure SDLC, Software Supply Chain, Artifact Signing, Release Engineering, Dependency Governance, And Provenance Worker Actions

Batch completed: `2026-06-10T01:11:37Z`

This slice adds SSDF mapping, secure design review, secure code review, secret
scan gates, SAST triage, release checklists, dependency inventories, Dependabot
and Renovate policy packets, OSV reconciliation, reachability and license
review, CycloneDX/SPDX SBOM generation, SBOM diff release gates, CSAF/VEX
publication, SLSA provenance, in-toto attestations, GitHub artifact
attestations, Sigstore/Cosign/Rekor verification, OCI digest promotion, npm and
PyPI provenance gates, OpenSSF Scorecard packets, and package behavior analysis.

## Sources

- NIST Secure Software Development Framework: https://csrc.nist.gov/pubs/sp/800/218/final
- SLSA Specification: https://slsa.dev/spec/v1.0/
- SLSA Provenance: https://slsa.dev/spec/v1.0/provenance
- in-toto Attestation Framework: https://github.com/in-toto/attestation
- Sigstore Cosign Verification: https://docs.sigstore.dev/cosign/verifying/
- Sigstore Rekor: https://docs.sigstore.dev/logging/overview/
- Sigstore Fulcio: https://docs.sigstore.dev/certificate_authority/overview/
- SPDX Specification: https://spdx.github.io/spdx-spec/v2.3/
- CycloneDX JSON Schema: https://cyclonedx.org/docs/1.6/json/
- OCI Image Specification: https://github.com/opencontainers/image-spec/blob/main/spec.md
- GitHub Dependency Graph: https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/about-the-dependency-graph
- Dependabot Alerts: https://docs.github.com/en/code-security/dependabot/dependabot-alerts/about-dependabot-alerts
- GitHub Secret Scanning: https://docs.github.com/en/code-security/secret-scanning/about-secret-scanning
- GitHub Artifact Attestations: https://docs.github.com/en/actions/security-guides/using-artifact-attestations-to-establish-provenance-for-builds
- Renovate Documentation: https://docs.renovatebot.com/
- OpenSSF Scorecard: https://github.com/ossf/scorecard
- OpenSSF Package Analysis: https://github.com/ossf/package-analysis
- OSV-Scanner: https://google.github.io/osv-scanner/
- Open Source Vulnerability Schema: https://ossf.github.io/osv-schema/
- OpenVEX Specification: https://github.com/openvex/spec
- Common Security Advisory Framework 2.0: https://docs.oasis-open.org/csaf/csaf/v2.0/csaf-v2.0.html
- CISA Secure by Design: https://www.cisa.gov/securebydesign
- OWASP SAMM: https://owaspsamm.org/model/
- OWASP Application Security Verification Standard: https://owasp.org/www-project-application-security-verification-standard/
- OWASP Dependency-Track: https://docs.dependencytrack.org/
- npm Package Provenance: https://docs.npmjs.com/generating-provenance-statements
- PyPI Trusted Publishing: https://docs.pypi.org/trusted-publishers/

## New Actions

- `sdlc.ssdf_practice_mapping_packet` (50/50): Map software workstreams to SSDF practices with practice/task IDs, evidence, owner, lifecycle stage, security outcome, gaps, and improvement decision.
- `sdlc.secure_design_threat_model_gate` (49/50): Gate design changes by trust boundaries, assets, abuse cases, ASVS requirement scope, security-by-design principles, mitigations, residual risk, and reviewer decision.
- `sdlc.secure_code_review_receipt` (49/50): Prepare secure code review receipts with changed files, security-relevant flows, ASVS/control checks, reviewer notes, test evidence, unresolved findings, and merge decision.
- `sdlc.secrets_scan_premerge_gate` (49/50): Gate merges by secret-scanning status, token type, push-protection outcome, bypass reason, validity check, remediation action, and reviewer decision.
- `sdlc.sast_findings_triage_packet` (48/50): Triages static-analysis findings by rule, location, data flow, severity, exploitability context, false-positive basis, owner, fix commit, test, and exception expiry.
- `sdlc.release_security_checklist_gate` (50/50): Gate releases by secure-design review, test status, vulnerability state, SBOM, provenance, signatures, secrets scan, changelog, rollback plan, and approver signoff.
- `dependency.dependency_graph_inventory_packet` (49/50): Inventory dependencies by manifest, ecosystem, package, version, scope, direct/transitive status, lockfile, maintainer/source, SBOM mapping, and dependency graph freshness.
- `dependency.dependabot_alert_triage_packet` (49/50): Triage dependency alerts by advisory, vulnerable requirement, manifest path, severity, CVE/OSV aliases, fixed version, exploitability, owner, deadline, and closure evidence.
- `dependency.renovate_update_policy_packet` (48/50): Prepare dependency-update policy packets with package rules, schedule, grouping, automerge, lockfile maintenance, vulnerability alert handling, test requirements, and owner routing.
- `dependency.osv_scanner_result_reconcile` (49/50): Reconcile OSV scanner results with lockfiles, SBOMs, git commits, container images, affected ranges, aliases, severities, fixed versions, ignored results, and verification state.
- `dependency.transitive_dependency_reachability_packet` (48/50): Assess transitive dependency reachability by call path, import path, package ecosystem, vulnerable symbol or module, runtime scope, compensating controls, and confidence.
- `dependency.license_policy_review_packet` (48/50): Review dependency license policy by SPDX identifiers, package/component, direct/transitive status, license expression, obligation class, exception, owner, and approval decision.
- `sbom.cyclonedx_spdx_generation_packet` (49/50): Generate SBOM packets with tool, format, schema version, component inventory, dependencies, licenses, hashes, external refs, services, vulnerabilities, and source artifact mapping.
- `sbom.sbom_diff_release_gate` (49/50): Gate releases by SBOM diff, added/removed/changed components, license deltas, vulnerability deltas, high-risk package changes, advisory impact, and approver decision.
- `advisory.csaf_vex_publication_packet` (48/50): Prepare advisory publication packets with CSAF/VEX status, product tree, affected versions, remediations, vulnerability IDs, document tracking, publisher, TLP/sharing status, and release decision.
- `provenance.slsa_build_provenance_packet` (50/50): Validate build provenance with subject, builder ID, build type, invocation, parameters, materials, metadata, completeness, reproducibility notes, and source/build integrity evidence.
- `provenance.intoto_attestation_verify_gate` (49/50): Gate attestations by statement type, predicate type, subject digest, materials, signer identity, signature, transparency log bundle, policy result, and verification decision.
- `provenance.github_artifact_attestation_packet` (48/50): Prepare GitHub artifact attestation packets with workflow, artifact digest, repository, ref, build identity, provenance statement, verification result, and release binding.
- `signing.sigstore_cosign_signature_verify_gate` (49/50): Verify artifact or image signatures by digest, certificate identity, OIDC issuer, Fulcio certificate, Rekor inclusion, bundle, policy, and verification result.
- `signing.rekor_transparency_log_inclusion_packet` (48/50): Record Rekor inclusion packets with UUID, log index, integrated time, signed entry timestamp, inclusion proof, artifact digest, signer identity, and verification status.
- `release.oci_image_digest_promotion_gate` (50/50): Gate image promotion by immutable digest, manifest, platform, SBOM, signature, attestation, vulnerability status, base image, rollout target, and rollback plan.
- `release.npm_package_provenance_gate` (48/50): Gate npm releases by package name/version, workflow identity, provenance statement, registry metadata, tarball digest, source ref, signer identity, and publish decision.
- `release.pypi_trusted_publishing_gate` (48/50): Gate PyPI releases by trusted-publisher configuration, project link, workflow identity, OIDC token scope, distribution file digest, provenance status, and release approval.
- `supplychain.openssf_scorecard_policy_packet` (48/50): Assess repositories with Scorecard checks, branch protection, code review, token permissions, dependency updates, signed releases, security policy, vulnerabilities, and policy exceptions.
- `supplychain.package_analysis_behavior_packet` (47/50): Record package-analysis behavior packets with install scripts, network/process/file behavior, registry metadata, maintainer/package age, suspicious signals, advisory links, and review decision.

## Highest-Fit Candidates

- `provenance.slsa_build_provenance_packet` - SLSA Build Provenance Packet
- `release.oci_image_digest_promotion_gate` - OCI Image Digest Promotion Gate
- `sdlc.release_security_checklist_gate` - Release Security Checklist Gate
- `sdlc.ssdf_practice_mapping_packet` - SSDF Practice Mapping Packet
- `dependency.dependabot_alert_triage_packet` - Dependabot Alert Triage Packet
- `dependency.dependency_graph_inventory_packet` - Dependency Graph Inventory Packet
- `dependency.osv_scanner_result_reconcile` - OSV Scanner Result Reconcile
- `provenance.intoto_attestation_verify_gate` - in-toto Attestation Verify Gate
- `sbom.cyclonedx_spdx_generation_packet` - CycloneDX SPDX Generation Packet
- `sbom.sbom_diff_release_gate` - SBOM Diff Release Gate
- `sdlc.secrets_scan_premerge_gate` - Secrets Scan Premerge Gate
- `sdlc.secure_code_review_receipt` - Secure Code Review Receipt

## Teleon Takeaways

- Release gates should require SBOMs, vulnerability state, license review,
  provenance, signatures, immutable digests, rollback plans, and owner approval.
- Dependency governance needs inventory, affected ranges, fixed versions,
  reachability, VEX/advisory status, license obligations, and update policy.
- Signing and provenance are only useful when subject digests, signer identity,
  issuer, transparency-log evidence, and policy verification are preserved.
- Secure SDLC workflows should turn design, code review, SAST, secret scanning,
  and release checks into auditable CapabilityAction receipts.

## Honest Gaps

- No package was installed and no NIST, SLSA, in-toto, Sigstore, SPDX,
  CycloneDX, OCI, GitHub, Renovate, OpenSSF, OSV, OpenVEX, CSAF, CISA, OWASP,
  npm, PyPI, package manager, registry, repository, CI/CD system, scanner,
  signing service, cloud resource, paid API, secret, browser, container, or
  production release system was executed or called by this batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local secure-SDLC, supply-chain, signing,
  dependency, or release integration is configured or healthy.
