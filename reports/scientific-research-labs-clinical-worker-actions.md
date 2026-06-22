# Scientific Research, Labs, Grants, Clinical Studies, Instrumentation, And Research Data Worker Actions

Batch completed: `2026-06-10T00:05:49Z`

This slice adds research data management, dataset deposit, DOI registration,
RO-Crate, CFF, CWL, FAIR, protocol snapshot, PubMed query, public-access,
NSF award/proposal, ClinicalTrials.gov, FHIR ResearchStudy, CDISC SDTM /
Define-XML, openFDA, NIH clinical-trial policy, BioSample, SRA, GenBank,
instrument calibration, sample chain-of-custody, assay QC, LIMS crosswalk,
and controlled-access data-use actions.

## Sources

- ClinicalTrials.gov Data API: https://clinicaltrials.gov/data-api/about-api
- ClinicalTrials.gov API Reference: https://clinicaltrials.gov/data-api/api
- CDISC SDTM: https://www.cdisc.org/standards/foundational/sdtm
- CDISC Define-XML: https://www.cdisc.org/standards/data-exchange/define-xml
- HL7 FHIR ResearchStudy: https://hl7.org/fhir/researchstudy.html
- NCBI Entrez Programming Utilities: https://www.ncbi.nlm.nih.gov/books/NBK25499/
- NCBI SRA Submission Quick Start: https://www.ncbi.nlm.nih.gov/sra/docs/submit/
- NCBI BioProject And BioSample Submission: https://www.ncbi.nlm.nih.gov/sra/docs/submitbio/
- NCBI GenBank Submission: https://www.ncbi.nlm.nih.gov/genbank/submit/
- NIH Data Management And Sharing Policy: https://grants.nih.gov/policy-and-compliance/policy-topics/sharing-policies/dms
- NIH Clinical Trials Registration And Results Reporting: https://grants.nih.gov/policy-and-compliance/policy-topics/clinical-trials/registration-reporting
- NIH Public Access Policy: https://grants.nih.gov/policy-and-compliance/policy-topics/public-access
- NSF Proposal And Award Policies And Procedures Guide: https://nsf-gov-resources.nsf.gov/files/nsf26001.pdf
- NSF Award Search: https://www.nsf.gov/awardsearch/
- DataCite REST API: https://support.datacite.org/docs/api
- Zenodo Developers: https://developers.zenodo.org/
- RO-Crate Specification: https://www.researchobject.org/ro-crate/1.1/
- Common Workflow Language v1.2: https://www.commonwl.org/v1.2/
- Citation File Format: https://citation-file-format.github.io/
- openFDA API: https://open.fda.gov/apis/
- FAIR Principles: https://www.go-fair.org/fair-principles/
- protocols.io Developers: https://www.protocols.io/developers
- NIST NVLAP: https://www.nist.gov/nvlap

## New Actions

- `research.data_management_sharing_plan_gate` (50/50): Gate research data-management and sharing plans by data type, repository, access level, privacy, metadata, timeline, budget, PID, and responsible party.
- `research.dataset_repository_deposit_packet` (49/50): Prepare repository deposit packets with files, metadata, creators, affiliations, funders, license, access status, communities, embargo, DOI state, and publication decision.
- `research.dataset_doi_metadata_registration_gate` (49/50): Gate dataset DOI registration or update by repository account, DOI state, creators, titles, publisher, publication year, resource type, related identifiers, funders, license, and landing-page URL.
- `research.ro_crate_package_validate` (48/50): Validate research-object packages by ro-crate-metadata.json, JSON-LD graph, root dataset, files, people, organizations, licenses, provenance, workflow links, and contextual entities.
- `research.cff_software_citation_validate` (48/50): Validate CITATION.cff metadata for research software by CFF version, authors, ORCIDs, title, version, DOI, release date, references, and archive deposit mapping.
- `research.cwl_workflow_reproducibility_packet` (48/50): Prepare workflow reproducibility packets with CWL tool/workflow descriptions, inputs, outputs, parameters, container hints, software requirements, provenance links, and RO-Crate context.
- `research.fair_metadata_assessment_packet` (49/50): Assess research metadata against FAIR signals: persistent identifiers, rich metadata, searchable registration, access protocol, authorization marker, formal vocabulary, qualified references, license, provenance, and community standard.
- `research.protocol_snapshot_version_packet` (48/50): Snapshot research protocols by title, version, steps, materials, authors, public/private status, DOI or URL, workspace, access token scope, and reproducibility context.
- `research.pubmed_literature_query_receipt` (48/50): Record PubMed literature searches with database, query, date, sort, retmax, WebEnv/query_key or IDs, summaries, linked records, and result-count evidence.
- `research.public_access_compliance_packet` (48/50): Prepare public-access compliance packets with award, manuscript, DOI/PMID/PMCID, repository status, publication date, embargo, reporting status, and exception notes.
- `grants.nsf_award_portfolio_packet` (48/50): Summarize NSF award portfolios by award number, title, abstract, investigator, institution, program, directorate, amount, dates, outcomes, and related dataset/publication identifiers.
- `grants.nsf_pappg_budget_compliance_gate` (49/50): Gate NSF proposal budget and compliance packets by PAPPG version, budget categories, DMP, mentoring, biosketch/current-pending support, collaborators, senior personnel, due date, and authorized review.
- `clinical.clinicaltrials_registration_results_packet` (50/50): Prepare clinical trial registration/results packets with NCT ID, protocol sections, sponsors, arms, interventions, outcomes, enrollment, recruitment status, result modules, update timestamps, and responsible-party review.
- `clinical.fhir_researchstudy_resource_packet` (48/50): Map clinical or research studies to FHIR ResearchStudy resources with status, phase, conditions, arms, objectives, outcomes, sites, parties, recruitment, protocol, and related artifacts.
- `clinical.cdisc_sdtm_define_xml_conformance_packet` (49/50): Validate study datasets against SDTM and Define-XML metadata by domains, variables, controlled terminology, dataset labels, origins, derivations, value-level metadata, and reviewer guide references.
- `clinical.openfda_adverse_event_signal_packet` (47/50): Prepare openFDA signal packets with endpoint, query, metadata disclaimer, last-updated date, total matches, result fields, drug/device/food context, and non-clinical-use warning.
- `clinical.nih_clinical_trial_policy_gate` (49/50): Gate NIH clinical-trial policy checks by applicable trial status, registration timing, results reporting, responsible party, award linkage, protocol evidence, and institutional approval.
- `lab.biosample_metadata_submission_gate` (49/50): Gate BioSample submissions by organism/taxonomy, sample type, unique sample name, attributes, treatment/timepoint/tissue distinctions, submitter affiliation, release date, and accession use.
- `lab.sra_sequence_submission_packet` (49/50): Prepare SRA sequence submission packets with accepted data type, read files, quality scores, BioProject/BioSample accessions, metadata, consent status, release/update request, and troubleshooting receipt.
- `lab.genbank_accession_submission_packet` (48/50): Prepare GenBank submission packets with sequence records, annotation files, submission tool path, organism, publication linkage, accession status, confidentiality, revision path, and human-sequence privacy review.
- `lab.instrument_calibration_accreditation_packet` (48/50): Verify instrument calibration or test-method packets by laboratory accreditation, ISO/IEC 17025 scope, calibration parameter, method, certificate, due date, uncertainty, and chain-of-custody evidence.
- `lab.sample_chain_of_custody_packet` (49/50): Prepare sample chain-of-custody packets with collection, transfer, storage, preparation, assay, accession, consent/access level, custodian, timestamps, and audit evidence.
- `lab.assay_run_qc_receipt` (48/50): Validate assay run receipts by sample IDs, instrument, calibration, protocol version, controls, replicates, batch, observed variables, units, QC thresholds, exceptions, and result disposition.
- `lab.lims_to_repository_metadata_crosswalk` (48/50): Crosswalk LIMS records to repository metadata with sample IDs, project IDs, assay runs, files, creators, access level, license, related identifiers, provenance, and repository field mapping.
- `research.controlled_access_data_use_gate` (50/50): Gate controlled-access research data use by consent, institutional certification, repository route, deidentification, access level, data-use limitations, requester role, approval, and audit receipt.

## Highest-Fit Candidates

- `clinical.clinicaltrials_registration_results_packet` - ClinicalTrials.gov Registration Results Packet
- `research.controlled_access_data_use_gate` - Controlled Access Data Use Gate
- `research.data_management_sharing_plan_gate` - Data Management Sharing Plan Gate
- `clinical.cdisc_sdtm_define_xml_conformance_packet` - CDISC SDTM Define-XML Conformance Packet
- `clinical.nih_clinical_trial_policy_gate` - NIH Clinical Trial Policy Gate
- `grants.nsf_pappg_budget_compliance_gate` - NSF PAPPG Budget Compliance Gate
- `lab.biosample_metadata_submission_gate` - BioSample Metadata Submission Gate
- `lab.sample_chain_of_custody_packet` - Sample Chain Of Custody Packet
- `lab.sra_sequence_submission_packet` - SRA Sequence Submission Packet
- `research.dataset_doi_metadata_registration_gate` - Dataset DOI Metadata Registration Gate
- `research.dataset_repository_deposit_packet` - Dataset Repository Deposit Packet
- `research.fair_metadata_assessment_packet` - FAIR Metadata Assessment Packet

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
