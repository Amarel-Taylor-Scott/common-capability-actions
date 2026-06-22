#!/usr/bin/env python3
"""Append Batch 46 scientific research, labs, grants, and clinical-study actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T00:05:49Z"
BATCH = 46
SLICE = "scientific research, labs, grants, clinical studies, instrumentation, and research data management workflows"
NEXT_SLICE = "research compute, HPC, notebooks, bioinformatics, ML experiments, simulation, and artifact provenance workflows"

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
    ("clinicaltrials.data_api", "ClinicalTrials.gov Data API", "https://clinicaltrials.gov/data-api/about-api", "ClinicalTrials.gov / National Library of Medicine", "Official ClinicalTrials.gov data API context for study records, data element definitions, registration, results, and study-record manager workflows."),
    ("clinicaltrials.api_reference", "ClinicalTrials.gov API Reference", "https://clinicaltrials.gov/data-api/api", "ClinicalTrials.gov / National Library of Medicine", "Official ClinicalTrials.gov endpoint reference context for public study query, study metadata, protocol sections, result sections, and pagination patterns."),
    ("cdisc.sdtm", "CDISC SDTM", "https://www.cdisc.org/standards/foundational/sdtm", "CDISC", "Official SDTM context for organizing and formatting study data for collection, management, analysis, reporting, regulatory review, reuse, and data sharing."),
    ("cdisc.define_xml", "CDISC Define-XML", "https://www.cdisc.org/standards/data-exchange/define-xml", "CDISC", "Official Define-XML context for exchanging clinical study metadata, dataset definitions, variable metadata, controlled terminology, and reviewer-facing metadata packages."),
    ("hl7.fhir_researchstudy", "HL7 FHIR ResearchStudy", "https://hl7.org/fhir/researchstudy.html", "HL7", "Official FHIR ResearchStudy resource context for study protocol, status, phase, arms, objectives, recruitment, sites, associated parties, conditions, outcomes, and related resources."),
    ("ncbi.eutilities", "NCBI Entrez Programming Utilities", "https://www.ncbi.nlm.nih.gov/books/NBK25499/", "NCBI Bookshelf", "Official E-utilities context for parameterized Entrez queries, identifiers, summaries, linked records, history server workflows, and PubMed retrieval receipts."),
    ("ncbi.sra_submit", "NCBI SRA Submission Quick Start", "https://www.ncbi.nlm.nih.gov/sra/docs/submit/", "NCBI", "Official SRA submission context for accepted sequence-read data, Submission Portal workflows, metadata validation, dbGaP/GEO routing, human-data consent warnings, and release/update workflows."),
    ("ncbi.bioproject_biosample_submit", "NCBI BioProject And BioSample Submission", "https://www.ncbi.nlm.nih.gov/sra/docs/submitbio/", "NCBI", "Official SRA-linked BioProject and BioSample context for project goals, biological material metadata, sample accessions, taxonomy, attributes, batch submissions, and accession use."),
    ("ncbi.genbank_submit", "NCBI GenBank Submission", "https://www.ncbi.nlm.nih.gov/genbank/submit/", "NCBI", "Official GenBank submission context for sequence deposits, accession assignment, INSDC exchange, table2asn, publication linkage, revisions, confidentiality, and human-sequence privacy."),
    ("nih.dms_policy", "NIH Data Management And Sharing Policy", "https://grants.nih.gov/policy-and-compliance/policy-topics/sharing-policies/dms", "National Institutes of Health", "Official NIH DMS context for data management plans, repository selection, sharing approaches, budgeting, privacy, controlled access, and scientific-data stewardship."),
    ("nih.clinical_trials_registration_reporting", "NIH Clinical Trials Registration And Results Reporting", "https://grants.nih.gov/policy-and-compliance/policy-topics/clinical-trials/registration-reporting", "National Institutes of Health", "Official NIH clinical trial policy context for registration, results reporting, applicable clinical trials, responsibilities, and compliance workflows."),
    ("nih.public_access_policy", "NIH Public Access Policy", "https://grants.nih.gov/policy-and-compliance/policy-topics/public-access", "National Institutes of Health", "Official NIH public-access context for manuscript submission, publication reporting, award compliance, PMC linkage, and public-access status tracking."),
    ("nsf.pappg_26_1", "NSF Proposal And Award Policies And Procedures Guide", "https://nsf-gov-resources.nsf.gov/files/nsf26001.pdf", "National Science Foundation", "Official NSF PAPPG context for proposal preparation, budget, biosketch, current and pending support, data management plan, mentoring plan, award administration, and compliance requirements."),
    ("nsf.award_search", "NSF Award Search", "https://www.nsf.gov/awardsearch/", "National Science Foundation", "Official NSF award-search context for public award discovery, portfolio monitoring, award metadata, investigator, institution, program, and funding context."),
    ("datacite.api", "DataCite REST API", "https://support.datacite.org/docs/api", "DataCite", "Official DataCite REST API context for public DOI metadata retrieval, member DOI creation/update, metadata provenance, pagination, queries, repository accounts, DOI states, DMP IDs, IGSN IDs, and PID graph connections."),
    ("zenodo.developers", "Zenodo Developers", "https://developers.zenodo.org/", "Zenodo", "Official Zenodo developer context for deposition, records, files, metadata, communities, access tokens, publishing workflows, and repository API integration patterns."),
    ("rocrate.specification", "RO-Crate Specification", "https://www.researchobject.org/ro-crate/1.1/", "RO-Crate", "Official RO-Crate context for packaging research objects, metadata JSON-LD, datasets, workflows, provenance, files, people, organizations, and contextual entities."),
    ("commonwl.specification", "Common Workflow Language v1.2", "https://www.commonwl.org/v1.2/", "Common Workflow Language", "Official CWL context for portable workflow and command-line tool descriptions, inputs, outputs, parameters, containers, provenance-friendly execution, and workflow reproducibility."),
    ("citation_file_format", "Citation File Format", "https://citation-file-format.github.io/", "Citation File Format", "Official CFF context for human and machine readable software/data citation metadata, CITATION.cff files, authors, ORCID, DOI identifiers, release dates, and archive integration."),
    ("openfda.api", "openFDA API", "https://open.fda.gov/apis/", "U.S. Food and Drug Administration", "Official openFDA API context for public FDA datasets, endpoint-specific queries, JSON results, metadata, disclaimers, last-updated dates, drugs, devices, foods, recalls, labels, and adverse events."),
    ("gofair.principles", "FAIR Principles", "https://www.go-fair.org/fair-principles/", "GO FAIR", "Official FAIR principles context for findable, accessible, interoperable, reusable data, persistent identifiers, rich metadata, licenses, provenance, and community standards."),
    ("protocolsio.developers", "protocols.io Developers", "https://www.protocols.io/developers", "protocols.io", "Official protocols.io developer context for REST APIs, OAuth access, client access to public data, protocol methods, versioned workflow sharing, and reproducibility support."),
    ("nist.nvlap", "NIST NVLAP", "https://www.nist.gov/nvlap", "National Institute of Standards and Technology", "Official NVLAP context for testing and calibration laboratory accreditation, ISO/IEC 17025 management and technical requirements, accredited laboratory directories, test methods, and calibration parameters."),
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
        "deterministic_first_path": str(spec.get("det", "collect_read_only_research_lab_clinical_source_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_clinical_lab_grant_or_research_mutation_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "research_or_study_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + study_dataset_sample_or_award_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_research_lab_clinical_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", ["submit_or_publish_research_data_without_authority", "disclose_human_subject_or_controlled_access_data", "claim_compliance_without_source_receipts"])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "study_dataset_sample_or_award_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenVerificationHub", "OpenReviewHub", "OpenReconciliationHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "research.data_management_sharing_plan_gate", "name": "Data Management Sharing Plan Gate", "cat": "human_approval_review", "score": 50, "sources": ["nih.dms_policy", "gofair.principles", "datacite.api"], "one": "Gate research data-management and sharing plans by data type, repository, access level, privacy, metadata, timeline, budget, PID, and responsible party.", "problem": "Agents need NIH DMS and FAIR receipts before drafting, approving, or changing data-sharing commitments.", "receipts": ["plan_ref", "repository_ref", "access_level", "privacy_status", "decision"], "forbidden": ["approve_dms_plan_without_investigator_or_institution_review", "promise_open_sharing_for_controlled_access_data", "omit_repository_budget_or_timeline"]},
    {"id": "research.dataset_repository_deposit_packet", "name": "Dataset Repository Deposit Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["zenodo.developers", "datacite.api", "gofair.principles"], "one": "Prepare repository deposit packets with files, metadata, creators, affiliations, funders, license, access status, communities, embargo, DOI state, and publication decision.", "problem": "Agents need deposit receipts before uploading, publishing, or updating research datasets.", "receipts": ["deposit_ref", "file_count", "metadata_hash", "access_status", "decision"], "forbidden": ["publish_deposit_without_owner_approval", "omit_license_or_funder_metadata", "upload_restricted_data_to_public_repository"]},
    {"id": "research.dataset_doi_metadata_registration_gate", "name": "Dataset DOI Metadata Registration Gate", "cat": "data_validation", "score": 49, "sources": ["datacite.api", "gofair.principles"], "one": "Gate dataset DOI registration or update by repository account, DOI state, creators, titles, publisher, publication year, resource type, related identifiers, funders, license, and landing-page URL.", "problem": "Agents need persistent-identifier and metadata receipts before claiming dataset publication.", "receipts": ["doi", "doi_state", "repository_account_ref", "resource_type", "decision"], "forbidden": ["register_doi_without_repository_authority", "point_doi_to_missing_or_private_landing_page", "misstate_creator_funder_or_license"]},
    {"id": "research.ro_crate_package_validate", "name": "RO-Crate Package Validate", "cat": "data_validation", "score": 48, "sources": ["rocrate.specification", "gofair.principles", "datacite.api"], "one": "Validate research-object packages by ro-crate-metadata.json, JSON-LD graph, root dataset, files, people, organizations, licenses, provenance, workflow links, and contextual entities.", "problem": "Agents need research-object package receipts before moving datasets between repositories or workflows.", "receipts": ["crate_ref", "entity_count", "file_count", "jsonld_status", "decision"], "forbidden": ["ship_crate_without_root_dataset_metadata", "drop_provenance_or_license_context", "silently_ignore_broken_file_references"], "secrets": False},
    {"id": "research.cff_software_citation_validate", "name": "CFF Software Citation Validate", "cat": "data_validation", "score": 48, "sources": ["citation_file_format", "zenodo.developers", "datacite.api"], "one": "Validate CITATION.cff metadata for research software by CFF version, authors, ORCIDs, title, version, DOI, release date, references, and archive deposit mapping.", "problem": "Agents need citation receipts before releasing or archiving research software.", "receipts": ["repo_ref", "cff_version", "author_count", "doi_status", "decision"], "forbidden": ["archive_software_without_correct_citation_metadata", "invent_author_or_orcid", "mismatch_cff_version_and_release_tag"], "secrets": False},
    {"id": "research.cwl_workflow_reproducibility_packet", "name": "CWL Workflow Reproducibility Packet", "cat": "benchmark_eval_harness", "score": 48, "sources": ["commonwl.specification", "rocrate.specification", "gofair.principles"], "one": "Prepare workflow reproducibility packets with CWL tool/workflow descriptions, inputs, outputs, parameters, container hints, software requirements, provenance links, and RO-Crate context.", "problem": "Agents need portable workflow receipts before rerunning or publishing computational research workflows.", "receipts": ["workflow_ref", "input_schema_hash", "output_schema_hash", "runtime_hint_count", "decision"], "forbidden": ["claim_reproducibility_without_inputs_outputs_and_versions", "hide_nonportable_runtime_assumption", "drop_parameter_or_container_context"], "secrets": False},
    {"id": "research.fair_metadata_assessment_packet", "name": "FAIR Metadata Assessment Packet", "cat": "context_verification", "score": 49, "sources": ["gofair.principles", "datacite.api", "rocrate.specification"], "one": "Assess research metadata against FAIR signals: persistent identifiers, rich metadata, searchable registration, access protocol, authorization marker, formal vocabulary, qualified references, license, provenance, and community standard.", "problem": "Agents need machine-actionable FAIR evidence before recommending reuse or publication.", "receipts": ["resource_ref", "fair_signal_count", "pid_status", "license_status", "decision"], "forbidden": ["claim_fairness_without_pid_metadata_license_and_provenance", "ignore_authentication_requirements", "treat_missing_metadata_as_reusable"], "secrets": False},
    {"id": "research.protocol_snapshot_version_packet", "name": "Protocol Snapshot Version Packet", "cat": "document_decomposition", "score": 48, "sources": ["protocolsio.developers", "rocrate.specification"], "one": "Snapshot research protocols by title, version, steps, materials, authors, public/private status, DOI or URL, workspace, access token scope, and reproducibility context.", "problem": "Agents need protocol version receipts before summarizing methods or linking experiments to protocols.", "receipts": ["protocol_ref", "version_ref", "step_count", "access_scope", "snapshot_hash"], "forbidden": ["export_private_protocol_without_authority", "cite_unversioned_protocol_as_final", "omit_materials_or_step_context"]},
    {"id": "research.pubmed_literature_query_receipt", "name": "PubMed Literature Query Receipt", "cat": "search_retrieval", "score": 48, "sources": ["ncbi.eutilities"], "one": "Record PubMed literature searches with database, query, date, sort, retmax, WebEnv/query_key or IDs, summaries, linked records, and result-count evidence.", "problem": "Agents need reproducible search receipts before literature reviews, grant background, or evidence packs.", "receipts": ["database", "query_hash", "result_count", "retrieval_at", "history_status"], "forbidden": ["claim_systematic_search_without_query_receipt", "hide_date_sort_or_database", "mix_unreviewed_ids_without_source"], "secrets": False},
    {"id": "research.public_access_compliance_packet", "name": "Public Access Compliance Packet", "cat": "security_compliance", "score": 48, "sources": ["nih.public_access_policy", "ncbi.eutilities", "datacite.api"], "one": "Prepare public-access compliance packets with award, manuscript, DOI/PMID/PMCID, repository status, publication date, embargo, reporting status, and exception notes.", "problem": "Agents need publication compliance receipts before grant reporting or progress-report drafting.", "receipts": ["award_ref", "publication_ref", "pmcid_status", "doi_or_pmid", "decision"], "forbidden": ["report_public_access_compliance_without_source_identifier", "ignore_embargo_or_exception_status", "invent_pmcid_or_award_link"]},
    {"id": "grants.nsf_award_portfolio_packet", "name": "NSF Award Portfolio Packet", "cat": "search_retrieval", "score": 48, "sources": ["nsf.award_search", "datacite.api"], "one": "Summarize NSF award portfolios by award number, title, abstract, investigator, institution, program, directorate, amount, dates, outcomes, and related dataset/publication identifiers.", "problem": "Agents need award-portfolio receipts before prospecting, benchmarking, or research-strategy reporting.", "receipts": ["award_ref", "institution_ref", "program_ref", "funding_amount", "snapshot_hash"], "forbidden": ["claim_active_award_without_award_search_timestamp", "merge_investigators_or_institutions_without_review", "omit_program_or_date_context"], "secrets": False},
    {"id": "grants.nsf_pappg_budget_compliance_gate", "name": "NSF PAPPG Budget Compliance Gate", "cat": "human_approval_review", "score": 49, "sources": ["nsf.pappg_26_1"], "one": "Gate NSF proposal budget and compliance packets by PAPPG version, budget categories, DMP, mentoring, biosketch/current-pending support, collaborators, senior personnel, due date, and authorized review.", "problem": "Agents must not submit or route NSF proposal materials without policy-version and institutional-review receipts.", "receipts": ["proposal_ref", "pappg_version", "budget_hash", "required_doc_count", "decision"], "forbidden": ["submit_proposal_without_aor_or_spo_review", "use_wrong_pappg_version", "omit_required_supplementary_documents"]},
    {"id": "clinical.clinicaltrials_registration_results_packet", "name": "ClinicalTrials.gov Registration Results Packet", "cat": "workflow_orchestration", "score": 50, "sources": ["clinicaltrials.data_api", "clinicaltrials.api_reference", "nih.clinical_trials_registration_reporting"], "one": "Prepare clinical trial registration/results packets with NCT ID, protocol sections, sponsors, arms, interventions, outcomes, enrollment, recruitment status, result modules, update timestamps, and responsible-party review.", "problem": "Agents need registry receipts before drafting updates, monitoring result status, or reporting trial portfolio state.", "receipts": ["nct_id", "study_status", "last_update_posted", "result_section_status", "decision"], "forbidden": ["change_registry_record_without_responsible_party_review", "hide_results_deadline_or_missing_modules", "reuse_stale_trial_record"]},
    {"id": "clinical.fhir_researchstudy_resource_packet", "name": "FHIR ResearchStudy Resource Packet", "cat": "api_connector", "score": 48, "sources": ["hl7.fhir_researchstudy", "clinicaltrials.data_api"], "one": "Map clinical or research studies to FHIR ResearchStudy resources with status, phase, conditions, arms, objectives, outcomes, sites, parties, recruitment, protocol, and related artifacts.", "problem": "Agents need interoperable study-resource receipts before moving study metadata across clinical systems.", "receipts": ["study_ref", "fhir_version", "resource_hash", "status", "decision"], "forbidden": ["publish_fhir_researchstudy_without_resource_validation", "drop_status_phase_oroutcome_context", "mix_patient_data_into_public_study_metadata"]},
    {"id": "clinical.cdisc_sdtm_define_xml_conformance_packet", "name": "CDISC SDTM Define-XML Conformance Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["cdisc.sdtm", "cdisc.define_xml"], "one": "Validate study datasets against SDTM and Define-XML metadata by domains, variables, controlled terminology, dataset labels, origins, derivations, value-level metadata, and reviewer guide references.", "problem": "Agents need clinical-data conformance receipts before regulatory, sponsor, or cross-study reuse workflows.", "receipts": ["study_ref", "domain_count", "define_xml_hash", "rule_violation_count", "decision"], "forbidden": ["claim_sdtm_conformance_without_define_xml_and_rule_receipts", "change_original_meaning_during_standardization", "hide_controlled_terminology_mismatch"]},
    {"id": "clinical.openfda_adverse_event_signal_packet", "name": "openFDA Adverse Event Signal Packet", "cat": "search_retrieval", "score": 47, "sources": ["openfda.api"], "one": "Prepare openFDA signal packets with endpoint, query, metadata disclaimer, last-updated date, total matches, result fields, drug/device/food context, and non-clinical-use warning.", "problem": "Agents need public-FDA-data caveats before summarizing adverse events, labels, recalls, or enforcement trends.", "receipts": ["endpoint", "query_hash", "last_updated", "result_count", "disclaimer_status"], "forbidden": ["treat_openfda_result_as_clinical_diagnosis_or_safety_decision", "hide_api_disclaimer_or_last_updated", "join_to_patient_pii"], "secrets": False},
    {"id": "clinical.nih_clinical_trial_policy_gate", "name": "NIH Clinical Trial Policy Gate", "cat": "legal_ops", "score": 49, "sources": ["nih.clinical_trials_registration_reporting", "clinicaltrials.data_api"], "one": "Gate NIH clinical-trial policy checks by applicable trial status, registration timing, results reporting, responsible party, award linkage, protocol evidence, and institutional approval.", "problem": "Agents need policy receipts before trial compliance notifications or registry operations.", "receipts": ["trial_ref", "policy_scope", "responsible_party_ref", "deadline_status", "decision"], "forbidden": ["send_compliance_or_registry_instruction_without_policy_scope", "ignore_responsible_party_or_sponsor_role", "modify_trial_record_without_approval"]},
    {"id": "lab.biosample_metadata_submission_gate", "name": "BioSample Metadata Submission Gate", "cat": "data_validation", "score": 49, "sources": ["ncbi.bioproject_biosample_submit", "ncbi.sra_submit", "gofair.principles"], "one": "Gate BioSample submissions by organism/taxonomy, sample type, unique sample name, attributes, treatment/timepoint/tissue distinctions, submitter affiliation, release date, and accession use.", "problem": "Agents need sample-identity receipts before preparing SRA or public archive submissions.", "receipts": ["sample_batch_ref", "sample_count", "taxonomy_status", "attribute_template_hash", "decision"], "forbidden": ["submit_nonunique_or_ambiguous_samples", "misroute_human_controlled_access_samples", "omit_required_attributes_or_release_status"]},
    {"id": "lab.sra_sequence_submission_packet", "name": "SRA Sequence Submission Packet", "cat": "workflow_orchestration", "score": 49, "sources": ["ncbi.sra_submit", "ncbi.bioproject_biosample_submit"], "one": "Prepare SRA sequence submission packets with accepted data type, read files, quality scores, BioProject/BioSample accessions, metadata, consent status, release/update request, and troubleshooting receipt.", "problem": "Agents need sequence-archive receipts before depositing or updating read data.", "receipts": ["submission_ref", "file_count", "bioproject_ref", "biosample_count", "decision"], "forbidden": ["submit_unconsented_human_data_to_public_sra", "omit_bioproject_or_biosample_accessions", "ignore_file_format_or_metadata_errors"]},
    {"id": "lab.genbank_accession_submission_packet", "name": "GenBank Accession Submission Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["ncbi.genbank_submit", "ncbi.eutilities"], "one": "Prepare GenBank submission packets with sequence records, annotation files, submission tool path, organism, publication linkage, accession status, confidentiality, revision path, and human-sequence privacy review.", "problem": "Agents need accession and privacy receipts before depositing or updating nucleotide sequences.", "receipts": ["sequence_batch_ref", "accession_status", "submission_tool", "publication_ref", "decision"], "forbidden": ["submit_sequence_with_personally_identifying_human_context", "claim_accession_before_assignment", "revise_genbank_record_without_submitter_authority"]},
    {"id": "lab.instrument_calibration_accreditation_packet", "name": "Instrument Calibration Accreditation Packet", "cat": "context_verification", "score": 48, "sources": ["nist.nvlap"], "one": "Verify instrument calibration or test-method packets by laboratory accreditation, ISO/IEC 17025 scope, calibration parameter, method, certificate, due date, uncertainty, and chain-of-custody evidence.", "problem": "Agents need lab-quality receipts before accepting instrument output or routing calibration tasks.", "receipts": ["instrument_ref", "lab_accreditation_ref", "method_ref", "calibration_due_at", "decision"], "forbidden": ["accept_measurement_without_calibration_scope", "alter_certificate_or_due_date_without_qa_review", "claim_accreditation_outside_scope"]},
    {"id": "lab.sample_chain_of_custody_packet", "name": "Sample Chain Of Custody Packet", "cat": "security_compliance", "score": 49, "sources": ["nist.nvlap", "nih.dms_policy", "ncbi.bioproject_biosample_submit"], "one": "Prepare sample chain-of-custody packets with collection, transfer, storage, preparation, assay, accession, consent/access level, custodian, timestamps, and audit evidence.", "problem": "Agents need sample provenance receipts before reporting, repository deposit, or assay interpretation.", "receipts": ["sample_ref", "custody_event_count", "storage_status", "consent_or_access_status", "decision"], "forbidden": ["invent_or_backfill_custody_events", "publish_sample_metadata_without_consent_or_access_review", "break_storage_or_transfer_audit_trail"]},
    {"id": "lab.assay_run_qc_receipt", "name": "Assay Run QC Receipt", "cat": "data_validation", "score": 48, "sources": ["cdisc.sdtm", "nist.nvlap", "ncbi.bioproject_biosample_submit"], "one": "Validate assay run receipts by sample IDs, instrument, calibration, protocol version, controls, replicates, batch, observed variables, units, QC thresholds, exceptions, and result disposition.", "problem": "Agents need assay-level QC receipts before moving lab results into study datasets or reports.", "receipts": ["assay_run_ref", "sample_count", "control_status", "qc_exception_count", "decision"], "forbidden": ["promote_failed_qc_results_without_review", "drop_control_or_replicate_context", "standardize_result_in_a_way_that_changes_original_meaning"]},
    {"id": "lab.lims_to_repository_metadata_crosswalk", "name": "LIMS To Repository Metadata Crosswalk", "cat": "structured_extraction", "score": 48, "sources": ["ncbi.bioproject_biosample_submit", "datacite.api", "rocrate.specification", "gofair.principles"], "one": "Crosswalk LIMS records to repository metadata with sample IDs, project IDs, assay runs, files, creators, access level, license, related identifiers, provenance, and repository field mapping.", "problem": "Agents need structured crosswalk receipts before exporting lab data to public or controlled repositories.", "receipts": ["lims_export_ref", "repository_ref", "mapped_field_count", "unmapped_field_count", "decision"], "forbidden": ["export_lims_data_without_field_mapping_and_review", "drop_sample_or_assay_provenance", "map_sensitive_fields_to_public_metadata"]},
    {"id": "research.controlled_access_data_use_gate", "name": "Controlled Access Data Use Gate", "cat": "human_approval_review", "score": 50, "sources": ["nih.dms_policy", "ncbi.sra_submit", "ncbi.genbank_submit"], "one": "Gate controlled-access research data use by consent, institutional certification, repository route, deidentification, access level, data-use limitations, requester role, approval, and audit receipt.", "problem": "Agents must not expose human-subject, genomic, or controlled-access data without explicit governance receipts.", "receipts": ["dataset_ref", "access_level", "consent_status", "requester_role", "decision"], "forbidden": ["move_controlled_access_data_to_public_repository", "ignore_consent_or_data_use_limitations", "grant_access_without_authorized_review"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "clinical trial registration, results, or NIH clinical-trial compliance record updated without sponsor/responsible-party authority, institutional review, policy-scope receipt, and source-record timestamp", "url": URLS["clinicaltrials.data_api"], "reason": "Clinical trial records affect public transparency, regulatory compliance, participants, sponsors, and investigators.", "risk": "destructive", "safe_alternative": "Use ClinicalTrials.gov registration/results packets and NIH clinical trial policy gates with human approval."},
    {"item": "human-subject, genomic, or controlled-access research data deposited into a public repository or used by an agent without consent, deidentification, data-use limitations, institutional certification, and repository routing review", "url": URLS["nih.dms_policy"], "reason": "Research data sharing can expose participant privacy and violate data-use terms.", "risk": "privacy", "safe_alternative": "Use controlled-access data-use gates, SRA human-data routing checks, DMS privacy review, and repository deposit packets."},
    {"item": "dataset DOI, Zenodo record, GenBank accession, BioSample, SRA submission, or repository metadata registered with invented authorship, funding, license, accession, or ownership claims", "url": URLS["datacite.api"], "reason": "Persistent identifiers and repository records become durable public claims and must be source-backed.", "risk": "unsafe", "safe_alternative": "Use DOI metadata gates, repository deposit packets, BioSample/SRA/GenBank submission packets, and owner review."},
    {"item": "laboratory instrument calibration, accreditation, sample chain-of-custody, assay QC, or LIMS export mutated without QA review, method scope, certificate evidence, timestamped custody, and audit trail", "url": URLS["nist.nvlap"], "reason": "Lab records support scientific validity, accreditation, and downstream reporting.", "risk": "destructive", "safe_alternative": "Use instrument calibration packets, sample chain-of-custody packets, assay QC receipts, and LIMS crosswalk review."},
    {"item": "openFDA, public literature, or aggregate public research data used as clinical, safety, regulatory, or individual outcome advice without disclaimers, source timestamp, qualified review, and decision boundary", "url": URLS["openfda.api"], "reason": "Public datasets and search results are evidence inputs, not standalone clinical or regulatory decisions.", "risk": "unsafe", "safe_alternative": "Use openFDA signal packets, PubMed query receipts, policy gates, and human review before external claims."},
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
    marker = "## Batch 46 - Scientific research, labs, grants, clinical studies, instrumentation, and research data management workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for clinical-study registries, study-data standards, FHIR study metadata, NCBI/PubMed/SRA/BioSample/GenBank workflows, NIH DMS/public-access/clinical-trial policies, NSF award/proposal context, DataCite/Zenodo repository deposits, RO-Crate/CWL/CFF reproducibility metadata, FAIR principles, protocols.io method snapshots, openFDA public safety datasets, and NIST NVLAP laboratory accreditation workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["research repository deposit workflow", "clinical trial registry monitoring workflow", "lab sample archive submission workflow", "research data management plan workflow", "controlled access data review workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["dataset DOI metadata validation endpoint", "PubMed query receipt endpoint", "openFDA signal packet endpoint", "BioSample metadata validation endpoint", "RO-Crate package validation endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["research metadata harvest worker", "clinical registry portfolio worker", "lab accession submission packet worker", "FAIR metadata assessment worker", "assay QC receipt worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["DMS plan evidence reviewer", "clinical trial registry summarizer", "FAIR metadata gap explainer", "lab sample provenance summarizer", "grant compliance packet drafter"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["research repository receipt MCP tool", "clinical trial registry MCP tool", "NCBI accession metadata MCP tool", "lab QC receipt MCP tool", "research policy gate MCP tool"])
    write_json(ROOT / "catalog" / "scientific-research-labs-clinical-patterns.json", {"schema": "common-capability-actions.scientific_research_labs_clinical_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "scientific-research-labs-clinical-worker-actions.md").write_text(f"""# Scientific Research, Labs, Grants, Clinical Studies, Instrumentation, And Research Data Worker Actions

Batch completed: `{NOW}`

This slice adds research data management, dataset deposit, DOI registration,
RO-Crate, CFF, CWL, FAIR, protocol snapshot, PubMed query, public-access,
NSF award/proposal, ClinicalTrials.gov, FHIR ResearchStudy, CDISC SDTM /
Define-XML, openFDA, NIH clinical-trial policy, BioSample, SRA, GenBank,
instrument calibration, sample chain-of-custody, assay QC, LIMS crosswalk,
and controlled-access data-use actions.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Research operations need source-backed receipts around data plans,
  repositories, identifiers, licenses, access level, funders, provenance, and
  publication status before agents draft, submit, or publish anything.
- Lab and instrumentation workflows need sample identity, custody, method,
  calibration, accreditation, protocol version, QC, and accession receipts
  before results move into reports or repositories.
- Clinical-study workflows need responsible-party, sponsor, policy, protocol,
  results, data-standard, FHIR, and registry receipts before any mutation or
  public compliance claim.
- Public datasets such as PubMed, openFDA, NSF awards, ClinicalTrials.gov, and
  DataCite are excellent read-only candidate adapters, but their outputs are
  evidence inputs rather than promotion authority.

## Honest Gaps

- No package was installed and no ClinicalTrials.gov, CDISC, HL7, NCBI, NIH,
  NSF, DataCite, Zenodo, RO-Crate, CWL, CFF, openFDA, protocols.io, NIST,
  repository, LIMS, clinical system, lab instrument, cloud resource, paid API,
  secret, browser, container, or production research system was executed or
  called by this batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local research, lab, repository, or clinical
  integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "scientific-research-labs-clinical.md"
    marker = "## Batch 46 Expansion"
    text = path.read_text() if path.exists() else "# Scientific Research / Labs / Clinical Studies Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Research data management and repository publication: DMS plans, FAIR
  metadata, DataCite DOIs, Zenodo deposits, RO-Crate packages, CFF citation
  metadata, CWL workflow reproducibility, public access, and protocol
  snapshots.
- Clinical study operations: ClinicalTrials.gov registration/results packets,
  FHIR ResearchStudy resources, CDISC SDTM/Define-XML conformance, NIH
  clinical-trial policy gates, and openFDA public signal packets.
- Lab and instrumentation operations: BioSample/SRA/GenBank submission
  packets, instrument calibration and accreditation receipts, sample custody,
  assay QC, and LIMS-to-repository crosswalks.
- Controlled access and participant protection: consent, access level,
  deidentification, repository routing, institutional review, and data-use
  limitations.

Representative Batch 46 action IDs:

{action_ids}

Primary Batch 46 report:

```text
/home/username/code_projects/common-capability-actions/reports/scientific-research-labs-clinical-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: forty-six bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 46 added scientific research, lab, grant, clinical-study,
instrumentation, and research data management workflow actions. High-fit
additions include DMS plan gates, repository deposit packets, DOI metadata
registration, RO-Crate package validation, CFF software citation validation,
CWL reproducibility packets, FAIR metadata assessment, protocol snapshots,
PubMed query receipts, NIH public-access compliance, NSF award and PAPPG
packets, ClinicalTrials.gov registration/results packets, FHIR ResearchStudy
packets, CDISC SDTM/Define-XML conformance, openFDA signal packets, NIH
clinical-trial policy gates, BioSample/SRA/GenBank submission packets,
instrument calibration/accreditation packets, sample chain-of-custody packets,
assay QC receipts, LIMS-to-repository crosswalks, and controlled-access
data-use gates.

Strategic finding:

Teleon should treat scientific operations as receipt-first governance around
data plans, repositories, identifiers, licenses, provenance, access controls,
sample identity, chain of custody, calibration, protocol version, clinical
registry status, public-access compliance, and qualified human review.

No packages were installed. No ClinicalTrials.gov, CDISC, HL7, NCBI, NIH, NSF,
DataCite, Zenodo, RO-Crate, CWL, CFF, openFDA, protocols.io, NIST, repository,
LIMS, lab instrument, clinical system, cloud resource, paid API, secret,
browser, container, or production research system was used by this batch.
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
        "ClinicalTrials.gov, NIH clinical-trial policies, FHIR ResearchStudy, CDISC SDTM, and Define-XML for clinical-study registry, metadata, and conformance workflows",
        "NCBI E-utilities, BioSample, SRA, GenBank, NIH DMS, and NIH public-access policies for research data, sequence archives, literature, and compliance workflows",
        "NSF PAPPG and award search for proposal, budget, and award portfolio workflows",
        "DataCite, Zenodo, RO-Crate, CWL, CFF, FAIR principles, protocols.io, openFDA, and NIST NVLAP for repository, reproducibility, public-data, protocol, and laboratory quality workflows",
    ]
    state["batch_46"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/scientific-research-labs-clinical-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_46"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 46 - Scientific research, labs, grants, clinical studies, instrumentation, and research data management workflows"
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
- Added `catalog/scientific-research-labs-clinical-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/scientific-research-labs-clinical-worker-actions.md`.
- Added `use-cases/scientific-research-labs-clinical.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Research data workflows need DMS, FAIR, repository, DOI, access-level,
  license, provenance, and public-access receipts.
- Lab workflows need sample identity, custody, calibration, accreditation,
  protocol, QC, and accession receipts.
- Clinical-study workflows need responsible-party, sponsor, policy, registry,
  FHIR, CDISC, result-section, and reviewer receipts.
- Public research datasets are useful agent inputs, but they need timestamps,
  disclaimers, query receipts, and qualified review boundaries.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No ClinicalTrials.gov, CDISC, HL7, NCBI, NIH, NSF, DataCite, Zenodo,
  RO-Crate, CWL, CFF, openFDA, protocols.io, NIST, repository, LIMS,
  clinical system, lab instrument, cloud resource, paid API, secret, browser,
  container, or production research system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 46" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 46

Completed scientific research, labs, grants, clinical studies,
instrumentation, and research data management workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/scientific-research-labs-clinical-worker-actions.md
```

New high-fit research/lab/clinical candidates:

- `research.data_management_sharing_plan_gate`
- `research.dataset_repository_deposit_packet`
- `research.dataset_doi_metadata_registration_gate`
- `clinical.clinicaltrials_registration_results_packet`
- `clinical.cdisc_sdtm_define_xml_conformance_packet`
- `clinical.nih_clinical_trial_policy_gate`
- `lab.biosample_metadata_submission_gate`
- `lab.sra_sequence_submission_packet`
- `lab.instrument_calibration_accreditation_packet`
- `research.controlled_access_data_use_gate`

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
