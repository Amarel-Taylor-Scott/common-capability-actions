#!/usr/bin/env python3
"""Append Batch 51 secure SDLC, software supply chain, signing, release, and provenance actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T01:11:37Z"
BATCH = 51
SLICE = "secure SDLC, software supply chain, artifact signing, release engineering, dependency governance, and provenance workflows"
NEXT_SLICE = "observability, telemetry, SLOs, incident analytics, cost governance, and runtime optimization workflows"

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
    ("nist.ssdf", "NIST Secure Software Development Framework", "https://csrc.nist.gov/pubs/sp/800/218/final", "National Institute of Standards and Technology", "Official SSDF context for secure software development practices, protecting software, producing well-secured software, vulnerability response, and lifecycle controls."),
    ("slsa.spec", "SLSA Specification", "https://slsa.dev/spec/v1.0/", "SLSA", "Official SLSA context for supply-chain integrity levels, source, build, dependencies, provenance, verification, and threat mitigations."),
    ("slsa.provenance", "SLSA Provenance", "https://slsa.dev/spec/v1.0/provenance", "SLSA", "Official SLSA provenance context for buildType, builder, invocation, materials, metadata, subject, dependencies, and verifiable build statements."),
    ("intoto.attestations", "in-toto Attestation Framework", "https://github.com/in-toto/attestation", "in-toto", "Official in-toto attestation context for statements, predicates, subjects, materials, SLSA provenance, VEX, SBOM, and verifiable supply-chain metadata."),
    ("sigstore.cosign_verify", "Sigstore Cosign Verification", "https://docs.sigstore.dev/cosign/verifying/", "Sigstore", "Official Cosign verification context for container signatures, keyless verification, identities, certificate identities, Rekor bundles, attestations, and policy checks."),
    ("sigstore.rekor", "Sigstore Rekor", "https://docs.sigstore.dev/logging/overview/", "Sigstore", "Official Rekor context for transparency log entries, inclusion proofs, UUIDs, signed entries, bundles, and public supply-chain transparency."),
    ("sigstore.fulcio", "Sigstore Fulcio", "https://docs.sigstore.dev/certificate_authority/overview/", "Sigstore", "Official Fulcio context for short-lived signing certificates, OIDC identity, certificate authority workflow, issuer, subject, and keyless signing evidence."),
    ("spdx.spec", "SPDX Specification", "https://spdx.github.io/spdx-spec/v2.3/", "SPDX", "Official SPDX context for software bill of materials, packages, files, licenses, relationships, annotations, external document refs, and document creation info."),
    ("cyclonedx.json_schema", "CycloneDX JSON Schema", "https://cyclonedx.org/docs/1.6/json/", "CycloneDX", "Official CycloneDX JSON context for SBOMs, components, dependencies, services, vulnerabilities, metadata, licenses, and tool evidence."),
    ("oci.image_spec", "OCI Image Specification", "https://github.com/opencontainers/image-spec/blob/main/spec.md", "Open Container Initiative", "Official OCI image-spec context for image manifests, descriptors, config, layers, media types, digests, annotations, and reproducible image references."),
    ("github.dependency_graph", "GitHub Dependency Graph", "https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/about-the-dependency-graph", "GitHub Docs", "Official GitHub dependency graph context for manifest parsing, dependency inventory, dependency review, package ecosystems, and supply-chain visibility."),
    ("github.dependabot_alerts", "Dependabot Alerts", "https://docs.github.com/en/code-security/dependabot/dependabot-alerts/about-dependabot-alerts", "GitHub Docs", "Official Dependabot alert context for dependency vulnerability alerts, affected manifests, advisories, severity, vulnerable requirements, fixed versions, and remediation workflow."),
    ("github.secret_scanning", "GitHub Secret Scanning", "https://docs.github.com/en/code-security/secret-scanning/about-secret-scanning", "GitHub Docs", "Official secret scanning context for detected secrets, push protection, partner patterns, custom patterns, bypass review, validity checks, and alert workflows."),
    ("github.artifact_attestations", "GitHub Artifact Attestations", "https://docs.github.com/en/actions/security-guides/using-artifact-attestations-to-establish-provenance-for-builds", "GitHub Docs", "Official artifact attestation context for build provenance, artifact identity, signing, verification, GitHub Actions workflows, and SLSA-style evidence."),
    ("renovate.docs", "Renovate Documentation", "https://docs.renovatebot.com/", "Renovate", "Official Renovate context for dependency update automation, package rules, schedules, grouping, automerge, vulnerability alerts, lock files, and update policy."),
    ("ossf.scorecard", "OpenSSF Scorecard", "https://github.com/ossf/scorecard", "OpenSSF", "Official Scorecard context for automated checks of open-source project security practices, branch protection, token permissions, dependency update tooling, signed releases, and security policy."),
    ("ossf.package_analysis", "OpenSSF Package Analysis", "https://github.com/ossf/package-analysis", "OpenSSF", "Official package analysis context for analyzing package behavior, install-time behavior, network/file/process activity, dynamic analysis, and open-source package risk."),
    ("ossf.osv_scanner", "OSV-Scanner", "https://google.github.io/osv-scanner/", "OpenSSF / Google", "Official OSV-Scanner context for scanning dependencies, SBOMs, lockfiles, git repos, container images, OSV advisories, and vulnerability result output."),
    ("osv.schema", "Open Source Vulnerability Schema", "https://ossf.github.io/osv-schema/", "Open Source Security Foundation", "Official OSV schema context for open-source vulnerability records, affected packages, ranges, aliases, severity, references, and database-specific metadata."),
    ("openvex.spec", "OpenVEX Specification", "https://github.com/openvex/spec", "OpenVEX", "Official OpenVEX context for vulnerability exploitability statements, affected/not affected status, products, subcomponents, justifications, and document metadata."),
    ("oasis.csaf", "Common Security Advisory Framework 2.0", "https://docs.oasis-open.org/csaf/csaf/v2.0/csaf-v2.0.html", "OASIS", "Official CSAF context for machine-readable security advisories, product trees, vulnerabilities, remediation, scores, references, and document tracking."),
    ("cisa.secure_by_design", "CISA Secure by Design", "https://www.cisa.gov/securebydesign", "Cybersecurity and Infrastructure Security Agency", "Official Secure by Design context for product security principles, secure defaults, vulnerability classes, evidence, transparency, and manufacturer accountability."),
    ("owasp.samm", "OWASP SAMM", "https://owaspsamm.org/model/", "OWASP", "Official SAMM context for software assurance maturity across governance, design, implementation, verification, and operations practices."),
    ("owasp.asvs", "OWASP Application Security Verification Standard", "https://owasp.org/www-project-application-security-verification-standard/", "OWASP", "Official ASVS context for web application security verification levels, requirements, authentication, session, access control, validation, cryptography, and API checks."),
    ("owasp.dependency_track", "OWASP Dependency-Track", "https://docs.dependencytrack.org/", "OWASP", "Official Dependency-Track context for SBOM ingestion, component inventory, vulnerability analysis, policy evaluation, VEX, projects, and portfolio risk."),
    ("npm.package_provenance", "npm Package Provenance", "https://docs.npmjs.com/generating-provenance-statements", "npm Docs", "Official npm provenance context for generating package provenance statements, publishing with provenance, GitHub Actions integration, and package build evidence."),
    ("pypi.trusted_publishing", "PyPI Trusted Publishing", "https://docs.pypi.org/trusted-publishers/", "Python Package Index", "Official PyPI trusted-publisher context for publishing without long-lived API tokens using OpenID Connect, publisher configuration, project links, and release evidence."),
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
        "common_current_implementations": list(spec.get("impl", ["local_function", "queue_worker", "cloud_function", "durable_workflow"])),
        "agent_problem_it_solves": str(spec["problem"]),
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "cloud_function", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["MCP tool", "HTTP API", "CLI", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_read_only_secure_sdlc_supply_chain_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_supply_chain_release_or_signing_decision_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "repo_package_artifact_or_release_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + repo_package_artifact_or_release_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_secure_sdlc_supply_chain_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", ["publish_or_promote_artifact_without_provenance", "leak_or_bypass_secret", "suppress_supply_chain_risk_without_review"])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "repo_package_artifact_or_release_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub", "OpenReviewHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "sdlc.ssdf_practice_mapping_packet", "name": "SSDF Practice Mapping Packet", "cat": "security_compliance", "score": 50, "sources": ["nist.ssdf", "owasp.samm", "cisa.secure_by_design"], "one": "Map software workstreams to SSDF practices with practice/task IDs, evidence, owner, lifecycle stage, security outcome, gaps, and improvement decision.", "problem": "Agents need secure-development receipts before claiming SDLC maturity or changing release gates.", "receipts": ["repo_ref", "practice_count", "gap_count", "owner_count", "decision"], "forbidden": ["claim_ssdf_alignment_without_evidence", "hide_unowned_secure_development_gap", "treat_generated_summary_as_control_evidence"]},
    {"id": "sdlc.secure_design_threat_model_gate", "name": "Secure Design Threat Model Gate", "cat": "human_approval_review", "score": 49, "sources": ["cisa.secure_by_design", "owasp.samm", "owasp.asvs"], "one": "Gate design changes by trust boundaries, assets, abuse cases, ASVS requirement scope, security-by-design principles, mitigations, residual risk, and reviewer decision.", "problem": "Agents need design-risk receipts before proposing or approving security-sensitive architecture changes.", "receipts": ["design_ref", "asset_count", "threat_count", "mitigation_count", "decision"], "forbidden": ["approve_security_sensitive_design_without_threat_model", "ignore_abuse_case_or_trust_boundary", "hide_residual_high_risk"]},
    {"id": "sdlc.secure_code_review_receipt", "name": "Secure Code Review Receipt", "cat": "code_intelligence", "score": 49, "sources": ["nist.ssdf", "owasp.asvs"], "one": "Prepare secure code review receipts with changed files, security-relevant flows, ASVS/control checks, reviewer notes, test evidence, unresolved findings, and merge decision.", "problem": "Agents need review evidence before merging code touching auth, crypto, validation, secrets, data, or release logic.", "receipts": ["pull_request_ref", "security_file_count", "finding_count", "test_status", "decision"], "forbidden": ["merge_security_sensitive_code_without_review", "hide_unresolved_finding", "claim_review_without_tests_or_scope"]},
    {"id": "sdlc.secrets_scan_premerge_gate", "name": "Secrets Scan Premerge Gate", "cat": "security_compliance", "score": 49, "sources": ["github.secret_scanning", "nist.ssdf"], "one": "Gate merges by secret-scanning status, token type, push-protection outcome, bypass reason, validity check, remediation action, and reviewer decision.", "problem": "Agents need secret-scan receipts before code or generated artifacts enter the main branch.", "receipts": ["repo_ref", "commit_ref", "secret_alert_count", "bypass_status", "decision"], "forbidden": ["merge_detected_secret_without_remediation", "approve_push_protection_bypass_without_reason", "log_secret_value_in_receipt"]},
    {"id": "sdlc.sast_findings_triage_packet", "name": "SAST Findings Triage Packet", "cat": "code_intelligence", "score": 48, "sources": ["nist.ssdf", "owasp.asvs"], "one": "Triages static-analysis findings by rule, location, data flow, severity, exploitability context, false-positive basis, owner, fix commit, test, and exception expiry.", "problem": "Agents need finding-level receipts before suppressing, routing, or closing static-analysis alerts.", "receipts": ["finding_ref", "rule_ref", "severity", "triage_status", "decision"], "forbidden": ["suppress_sast_finding_without_basis_and_expiry", "close_alert_without_fix_or_test", "hide_security_data_flow_context"]},
    {"id": "sdlc.release_security_checklist_gate", "name": "Release Security Checklist Gate", "cat": "human_approval_review", "score": 50, "sources": ["nist.ssdf", "slsa.spec", "cisa.secure_by_design"], "one": "Gate releases by secure-design review, test status, vulnerability state, SBOM, provenance, signatures, secrets scan, changelog, rollback plan, and approver signoff.", "problem": "Agents need release-readiness receipts before publishing software to users or production.", "receipts": ["release_ref", "check_count", "blocking_issue_count", "rollback_status", "decision"], "forbidden": ["release_without_security_gate_and_rollback", "hide_blocking_vulnerability_or_secret", "publish_unsigned_or_unprovenanced_artifact_when_required"]},
    {"id": "dependency.dependency_graph_inventory_packet", "name": "Dependency Graph Inventory Packet", "cat": "context_verification", "score": 49, "sources": ["github.dependency_graph", "cyclonedx.json_schema", "spdx.spec"], "one": "Inventory dependencies by manifest, ecosystem, package, version, scope, direct/transitive status, lockfile, maintainer/source, SBOM mapping, and dependency graph freshness.", "problem": "Agents need dependency inventory receipts before vulnerability or license decisions.", "receipts": ["repo_ref", "manifest_count", "dependency_count", "lockfile_status", "source_hash"], "forbidden": ["prioritize_dependency_risk_without_inventory", "ignore_lockfile_or_transitive_context", "mix_sbom_and_manifest_without_mapping"], "secrets": False},
    {"id": "dependency.dependabot_alert_triage_packet", "name": "Dependabot Alert Triage Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["github.dependabot_alerts", "osv.schema"], "one": "Triage dependency alerts by advisory, vulnerable requirement, manifest path, severity, CVE/OSV aliases, fixed version, exploitability, owner, deadline, and closure evidence.", "problem": "Agents need alert receipts before creating, closing, or deferring dependency updates.", "receipts": ["alert_ref", "package_ref", "severity", "fixed_version", "decision"], "forbidden": ["dismiss_alert_without_reason_and_expiry", "close_alert_without_fixed_version_or_vex_status", "ignore_manifest_path_or_scope"]},
    {"id": "dependency.renovate_update_policy_packet", "name": "Renovate Update Policy Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["renovate.docs", "github.dependabot_alerts"], "one": "Prepare dependency-update policy packets with package rules, schedule, grouping, automerge, lockfile maintenance, vulnerability alert handling, test requirements, and owner routing.", "problem": "Agents need update-policy receipts before automating dependency PRs.", "receipts": ["repo_ref", "rule_count", "automerge_policy", "schedule", "decision"], "forbidden": ["automerge_security_update_without_tests_and_policy", "ignore_package_rule_or_schedule", "disable_updates_without_review"]},
    {"id": "dependency.osv_scanner_result_reconcile", "name": "OSV Scanner Result Reconcile", "cat": "data_validation", "score": 49, "sources": ["ossf.osv_scanner", "osv.schema", "cyclonedx.json_schema"], "one": "Reconcile OSV scanner results with lockfiles, SBOMs, git commits, container images, affected ranges, aliases, severities, fixed versions, ignored results, and verification state.", "problem": "Agents need scanner result receipts before routing dependency fixes.", "receipts": ["scan_ref", "result_count", "ignored_count", "fixed_version_count", "decision"], "forbidden": ["ignore_osv_result_without_policy", "close_result_without_dependency_update_or_vex", "mix_scan_targets_without_marker"], "secrets": False},
    {"id": "dependency.transitive_dependency_reachability_packet", "name": "Transitive Dependency Reachability Packet", "cat": "code_intelligence", "score": 48, "sources": ["github.dependency_graph", "osv.schema"], "one": "Assess transitive dependency reachability by call path, import path, package ecosystem, vulnerable symbol or module, runtime scope, compensating controls, and confidence.", "problem": "Agents need reachability receipts before prioritizing or suppressing transitive dependency risk.", "receipts": ["package_ref", "vulnerability_ref", "reachability_status", "call_path_count", "decision"], "forbidden": ["suppress_transitive_risk_without_reachability_evidence", "claim_unreachable_without_callgraph_scope", "ignore_runtime_or_dev_dependency_context"]},
    {"id": "dependency.license_policy_review_packet", "name": "License Policy Review Packet", "cat": "legal_ops", "score": 48, "sources": ["spdx.spec", "github.dependency_graph", "owasp.dependency_track"], "one": "Review dependency license policy by SPDX identifiers, package/component, direct/transitive status, license expression, obligation class, exception, owner, and approval decision.", "problem": "Agents need license receipts before adding packages or publishing SBOMs.", "receipts": ["package_ref", "license_expression", "policy_status", "obligation_count", "decision"], "forbidden": ["approve_unknown_or_disallowed_license_without_legal_review", "drop_transitive_license_context", "rewrite_license_expression_without_source"]},
    {"id": "sbom.cyclonedx_spdx_generation_packet", "name": "CycloneDX SPDX Generation Packet", "cat": "document_conversion", "score": 49, "sources": ["cyclonedx.json_schema", "spdx.spec", "owasp.dependency_track"], "one": "Generate SBOM packets with tool, format, schema version, component inventory, dependencies, licenses, hashes, external refs, services, vulnerabilities, and source artifact mapping.", "problem": "Agents need SBOM generation receipts before release, vulnerability analysis, or customer assurance.", "receipts": ["artifact_ref", "sbom_format", "component_count", "schema_version", "decision"], "forbidden": ["publish_sbom_without_source_artifact_mapping", "hide_generation_tool_or_schema_version", "drop_license_or_dependency_relationships"], "secrets": False},
    {"id": "sbom.sbom_diff_release_gate", "name": "SBOM Diff Release Gate", "cat": "human_approval_review", "score": 49, "sources": ["cyclonedx.json_schema", "spdx.spec", "oasis.csaf"], "one": "Gate releases by SBOM diff, added/removed/changed components, license deltas, vulnerability deltas, high-risk package changes, advisory impact, and approver decision.", "problem": "Agents need component-delta receipts before release promotion.", "receipts": ["release_ref", "added_component_count", "removed_component_count", "vulnerability_delta_count", "decision"], "forbidden": ["release_with_unreviewed_sbom_delta", "ignore_new_high_risk_dependency", "hide_removed_or_changed_component"], "secrets": False},
    {"id": "advisory.csaf_vex_publication_packet", "name": "CSAF VEX Publication Packet", "cat": "notification_alerting", "score": 48, "sources": ["oasis.csaf", "openvex.spec", "cyclonedx.json_schema"], "one": "Prepare advisory publication packets with CSAF/VEX status, product tree, affected versions, remediations, vulnerability IDs, document tracking, publisher, TLP/sharing status, and release decision.", "problem": "Agents need advisory evidence before customer-facing vulnerability publication or suppression.", "receipts": ["advisory_ref", "product_count", "vulnerability_count", "vex_status_count", "decision"], "forbidden": ["publish_advisory_without_product_version_review", "suppress_vulnerability_without_vex_justification", "misstate_affected_status"]},
    {"id": "provenance.slsa_build_provenance_packet", "name": "SLSA Build Provenance Packet", "cat": "context_verification", "score": 50, "sources": ["slsa.provenance", "slsa.spec", "intoto.attestations"], "one": "Validate build provenance with subject, builder ID, build type, invocation, parameters, materials, metadata, completeness, reproducibility notes, and source/build integrity evidence.", "problem": "Agents need build provenance receipts before trusting artifacts or release claims.", "receipts": ["artifact_ref", "builder_id", "build_type", "material_count", "decision"], "forbidden": ["promote_artifact_without_provenance", "ignore_material_or_builder_mismatch", "claim_slsa_level_without_verification"]},
    {"id": "provenance.intoto_attestation_verify_gate", "name": "in-toto Attestation Verify Gate", "cat": "security_compliance", "score": 49, "sources": ["intoto.attestations", "slsa.provenance", "sigstore.cosign_verify"], "one": "Gate attestations by statement type, predicate type, subject digest, materials, signer identity, signature, transparency log bundle, policy result, and verification decision.", "problem": "Agents need attestation verification receipts before release promotion or deployment.", "receipts": ["attestation_ref", "predicate_type", "subject_digest", "signer_identity", "decision"], "forbidden": ["accept_attestation_with_wrong_subject_digest", "ignore_signer_identity_or_policy_failure", "promote_unverified_predicate"]},
    {"id": "provenance.github_artifact_attestation_packet", "name": "GitHub Artifact Attestation Packet", "cat": "security_compliance", "score": 48, "sources": ["github.artifact_attestations", "slsa.provenance", "sigstore.rekor"], "one": "Prepare GitHub artifact attestation packets with workflow, artifact digest, repository, ref, build identity, provenance statement, verification result, and release binding.", "problem": "Agents need workflow-backed artifact receipts before trusting CI-built release files.", "receipts": ["artifact_ref", "workflow_ref", "digest", "repository_ref", "decision"], "forbidden": ["release_artifact_without_matching_attestation", "ignore_wrong_repo_or_ref", "trust_download_without_digest_check"]},
    {"id": "signing.sigstore_cosign_signature_verify_gate", "name": "Sigstore Cosign Signature Verify Gate", "cat": "security_compliance", "score": 49, "sources": ["sigstore.cosign_verify", "sigstore.fulcio", "sigstore.rekor"], "one": "Verify artifact or image signatures by digest, certificate identity, OIDC issuer, Fulcio certificate, Rekor inclusion, bundle, policy, and verification result.", "problem": "Agents need signature receipts before deploying or mirroring signed artifacts.", "receipts": ["artifact_ref", "digest", "certificate_identity", "rekor_status", "decision"], "forbidden": ["deploy_signed_artifact_without_identity_policy_check", "trust_signature_without_digest_match", "ignore_rekor_or_certificate_failure"]},
    {"id": "signing.rekor_transparency_log_inclusion_packet", "name": "Rekor Transparency Log Inclusion Packet", "cat": "context_verification", "score": 48, "sources": ["sigstore.rekor", "sigstore.cosign_verify"], "one": "Record Rekor inclusion packets with UUID, log index, integrated time, signed entry timestamp, inclusion proof, artifact digest, signer identity, and verification status.", "problem": "Agents need transparency-log receipts before accepting keyless signatures or attestations.", "receipts": ["rekor_uuid", "log_index", "integrated_time", "artifact_digest", "decision"], "forbidden": ["claim_transparency_without_inclusion_proof", "ignore_signed_entry_mismatch", "drop_signer_identity_context"], "secrets": False},
    {"id": "release.oci_image_digest_promotion_gate", "name": "OCI Image Digest Promotion Gate", "cat": "human_approval_review", "score": 50, "sources": ["oci.image_spec", "sigstore.cosign_verify", "cyclonedx.json_schema"], "one": "Gate image promotion by immutable digest, manifest, platform, SBOM, signature, attestation, vulnerability status, base image, rollout target, and rollback plan.", "problem": "Agents need immutable image receipts before promoting containers between environments.", "receipts": ["image_ref", "digest", "platform", "signature_status", "decision"], "forbidden": ["promote_floating_tag_without_digest", "ignore_signature_or_sbom_status", "deploy_without_rollback_plan"]},
    {"id": "release.npm_package_provenance_gate", "name": "npm Package Provenance Gate", "cat": "security_compliance", "score": 48, "sources": ["npm.package_provenance", "slsa.provenance", "sigstore.rekor"], "one": "Gate npm releases by package name/version, workflow identity, provenance statement, registry metadata, tarball digest, source ref, signer identity, and publish decision.", "problem": "Agents need package provenance receipts before publishing JavaScript packages.", "receipts": ["package_ref", "version", "tarball_digest", "provenance_status", "decision"], "forbidden": ["publish_package_without_expected_workflow_identity", "reuse_version_or_mismatch_tarball_digest", "use_long_lived_token_when_trusted_publish_path_required"]},
    {"id": "release.pypi_trusted_publishing_gate", "name": "PyPI Trusted Publishing Gate", "cat": "security_compliance", "score": 48, "sources": ["pypi.trusted_publishing", "sigstore.fulcio", "slsa.provenance"], "one": "Gate PyPI releases by trusted-publisher configuration, project link, workflow identity, OIDC token scope, distribution file digest, provenance status, and release approval.", "problem": "Agents need trusted-publishing receipts before publishing Python artifacts without long-lived secrets.", "receipts": ["project_ref", "version", "workflow_identity", "distribution_digest", "decision"], "forbidden": ["publish_with_unreviewed_trusted_publisher_config", "use_long_lived_token_when_oidc_required", "release_file_without_digest_and_project_match"]},
    {"id": "supplychain.openssf_scorecard_policy_packet", "name": "OpenSSF Scorecard Policy Packet", "cat": "security_compliance", "score": 48, "sources": ["ossf.scorecard", "nist.ssdf"], "one": "Assess repositories with Scorecard checks, branch protection, code review, token permissions, dependency updates, signed releases, security policy, vulnerabilities, and policy exceptions.", "problem": "Agents need repo hygiene receipts before onboarding third-party or internal code.", "receipts": ["repo_ref", "scorecard_score", "failed_check_count", "exception_count", "decision"], "forbidden": ["approve_repo_without_failed_check_review", "ignore_critical_scorecard_regression", "treat_score_as_complete_security_assurance"], "secrets": False},
    {"id": "supplychain.package_analysis_behavior_packet", "name": "Package Analysis Behavior Packet", "cat": "security_compliance", "score": 47, "sources": ["ossf.package_analysis", "osv.schema", "npm.package_provenance"], "one": "Record package-analysis behavior packets with install scripts, network/process/file behavior, registry metadata, maintainer/package age, suspicious signals, advisory links, and review decision.", "problem": "Agents need package-behavior receipts before allowing new dependencies or automation plugins.", "receipts": ["package_ref", "behavior_signal_count", "registry_ref", "suspicious_status", "decision"], "forbidden": ["install_suspicious_package_without_review", "execute_untrusted_package_analysis_in_production", "ignore_install_script_or_network_behavior"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "software artifact, package, image, or release promoted without SBOM, dependency inventory, vulnerability status, license review, provenance, signature, digest, rollback, and owner approval", "url": URLS["nist.ssdf"], "reason": "Release promotion needs verifiable supply-chain evidence, not just a green build.", "risk": "unsafe", "safe_alternative": "Use release checklist gates, SBOM diff gates, SLSA provenance packets, OCI digest gates, and signing verification."},
    {"item": "dependency vulnerability, license issue, malicious package signal, or SBOM delta suppressed without package identity, affected range, reachability, VEX/advisory evidence, owner, expiry, and documented risk acceptance", "url": URLS["osv.schema"], "reason": "Dependency suppression can hide exploitable or legally risky components.", "risk": "unsafe", "safe_alternative": "Use dependency alert triage, OSV reconciliation, license review, reachability packets, and VEX publication gates."},
    {"item": "artifact signature, attestation, keyless identity, or transparency log claim accepted without digest match, signer identity policy, issuer, certificate, Rekor inclusion, and verification result", "url": URLS["sigstore.cosign_verify"], "reason": "Signing only establishes trust when identity and subject are verified.", "risk": "unsafe", "safe_alternative": "Use Cosign verification gates, Rekor inclusion packets, Fulcio identity checks, and in-toto attestation gates."},
    {"item": "secret scanning, secure code review, SAST, secure design, or release checklist bypassed because an agent says the change is low risk without source evidence, reviewer approval, and expiration", "url": URLS["github.secret_scanning"], "reason": "Agent summaries are not replacement evidence for SDLC gates.", "risk": "unsafe", "safe_alternative": "Use secrets scan gates, secure code review receipts, SAST triage packets, threat-model gates, and release checklists."},
    {"item": "third-party package behavior or supply-chain risk assessed by installing untrusted code in a production or privileged environment", "url": URLS["ossf.package_analysis"], "reason": "Package behavior analysis can execute untrusted install/runtime behavior and must be sandboxed.", "risk": "unsafe", "safe_alternative": "Use metadata-first package analysis receipts and sandboxed dynamic analysis outside production."},
]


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
    marker = "## Batch 51 - Secure SDLC, software supply chain, artifact signing, release engineering, dependency governance, and provenance workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for secure software development, SLSA and in-toto provenance, Sigstore signing and transparency logs, SBOMs, OCI image digests, GitHub dependency and secret scanning, artifact attestations, dependency update automation, OpenSSF Scorecard and package analysis, OSV/OpenVEX/CSAF, secure-by-design guidance, OWASP SAMM/ASVS/Dependency-Track, npm provenance, and PyPI trusted publishing workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["secure release gate workflow", "SBOM diff review workflow", "artifact provenance verification workflow", "dependency update policy workflow", "package signing verification workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["SBOM validation endpoint", "artifact attestation verification endpoint", "dependency alert triage endpoint", "secret scan receipt endpoint", "OCI digest promotion endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["SBOM generation worker", "SLSA provenance verification worker", "dependency risk reconciliation worker", "release security gate worker", "package behavior analysis worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["secure release evidence reviewer", "dependency risk summary writer", "SBOM diff explainer", "provenance policy failure summarizer", "secure design review assistant"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["secure SDLC receipt MCP tool", "SBOM receipt MCP tool", "artifact signing MCP tool", "dependency governance MCP tool", "release provenance MCP tool"])
    write_json(ROOT / "catalog" / "secure-sdlc-supply-chain-patterns.json", {"schema": "common-capability-actions.secure_sdlc_supply_chain_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "secure-sdlc-supply-chain-worker-actions.md").write_text(f"""# Secure SDLC, Software Supply Chain, Artifact Signing, Release Engineering, Dependency Governance, And Provenance Worker Actions

Batch completed: `{NOW}`

This slice adds SSDF mapping, secure design review, secure code review, secret
scan gates, SAST triage, release checklists, dependency inventories, Dependabot
and Renovate policy packets, OSV reconciliation, reachability and license
review, CycloneDX/SPDX SBOM generation, SBOM diff release gates, CSAF/VEX
publication, SLSA provenance, in-toto attestations, GitHub artifact
attestations, Sigstore/Cosign/Rekor verification, OCI digest promotion, npm and
PyPI provenance gates, OpenSSF Scorecard packets, and package behavior analysis.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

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
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "secure-sdlc-supply-chain.md"
    marker = "## Batch 51 Expansion"
    text = path.read_text() if path.exists() else "# Secure SDLC / Software Supply Chain / Release Provenance Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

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

{action_ids}

Primary Batch 51 report:

```text
/home/username/code_projects/common-capability-actions/reports/secure-sdlc-supply-chain-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: fifty-one bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 51 added secure SDLC, software supply chain, artifact signing, release
engineering, dependency governance, and provenance workflow actions. High-fit
additions include SSDF mappings, secure design gates, secure code review,
secret scan gates, SAST triage, release checklists, dependency inventories,
Dependabot and Renovate policy packets, OSV scan reconciliation, reachability,
license review, CycloneDX/SPDX SBOM generation, SBOM diff gates, CSAF/VEX
publication, SLSA provenance, in-toto attestations, GitHub artifact
attestations, Sigstore/Cosign/Rekor verification, OCI digest promotion, npm and
PyPI provenance gates, OpenSSF Scorecard checks, and package behavior analysis.

Strategic finding:

Teleon should treat release engineering as governed artifact promotion.
CapabilityTasks should preserve secure-design evidence, code-review evidence,
dependency inventory, vulnerability/license state, SBOM diffs, provenance,
signatures, immutable digests, package-publishing identity, advisory/VEX state,
and explicit approval before artifacts move into production or public package
registries.

No packages were installed. No NIST, SLSA, in-toto, Sigstore, SPDX, CycloneDX,
OCI, GitHub, Renovate, OpenSSF, OSV, OpenVEX, CSAF, CISA, OWASP, npm, PyPI,
package manager, registry, repository, CI/CD system, scanner, signing service,
cloud resource, paid API, secret, browser, container, or production release
system was used by this batch.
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
        "capability_action_count": len(actions),
        "source_count": source_count,
        "quarantine_count": quarantine_count,
        "quarantine_items": quarantine_count,
        "next_slice": NEXT_SLICE,
    })
    focus = [
        "NIST SSDF, CISA Secure by Design, OWASP SAMM, and OWASP ASVS for secure SDLC, design, review, and release workflow gates",
        "GitHub dependency graph, Dependabot alerts, secret scanning, Renovate, OSV Scanner, OSV schema, OpenSSF Scorecard, and package analysis for dependency and repository governance workflows",
        "CycloneDX, SPDX, OWASP Dependency-Track, CSAF, and OpenVEX for SBOM, license, advisory, vulnerability, and exploitability workflows",
        "SLSA, in-toto, Sigstore/Cosign/Fulcio/Rekor, GitHub artifact attestations, OCI image spec, npm provenance, and PyPI trusted publishing for artifact provenance, signing, release, and package-publishing workflows",
    ]
    state["batch_51"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/secure-sdlc-supply-chain-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_51"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 51 - Secure SDLC, software supply chain, artifact signing, release engineering, dependency governance, and provenance workflows"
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
- Added `catalog/secure-sdlc-supply-chain-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/secure-sdlc-supply-chain-worker-actions.md`.
- Added `use-cases/secure-sdlc-supply-chain.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Release workflows need SBOMs, vulnerability/license state, provenance,
  signatures, immutable digests, rollback plans, and owner approvals.
- Dependency workflows need inventory, affected ranges, fixed versions,
  reachability, VEX/advisory status, license policy, and update policy.
- Signing evidence must preserve subject digest, signer identity, issuer,
  certificate, transparency-log inclusion, and verification policy.
- Secure SDLC gates should record source-backed evidence for design, code
  review, SAST, secret scanning, and release checklists.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No NIST, SLSA, in-toto, Sigstore, SPDX, CycloneDX, OCI, GitHub, Renovate,
  OpenSSF, OSV, OpenVEX, CSAF, CISA, OWASP, npm, PyPI, package manager,
  registry, repository, CI/CD system, scanner, signing service, cloud resource,
  paid API, secret, browser, container, or production release system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 51" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 51

Completed secure SDLC, software supply chain, artifact signing, release
engineering, dependency governance, and provenance workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/secure-sdlc-supply-chain-worker-actions.md
```

New high-fit secure supply-chain candidates:

- `sdlc.release_security_checklist_gate`
- `dependency.dependabot_alert_triage_packet`
- `dependency.osv_scanner_result_reconcile`
- `sbom.cyclonedx_spdx_generation_packet`
- `sbom.sbom_diff_release_gate`
- `provenance.slsa_build_provenance_packet`
- `provenance.intoto_attestation_verify_gate`
- `signing.sigstore_cosign_signature_verify_gate`
- `release.oci_image_digest_promotion_gate`
- `supplychain.openssf_scorecard_policy_packet`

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

    print(json.dumps({
        "batch": BATCH,
        "entries": len(actions),
        "sources": source_count,
        "quarantine": quarantine_count,
        "new_actions": len(new_actions),
        "updated_existing": updated_existing,
        "new_sources": source_added,
        "new_quarantine": quarantine_added,
    }, indent=2))


if __name__ == "__main__":
    main()
