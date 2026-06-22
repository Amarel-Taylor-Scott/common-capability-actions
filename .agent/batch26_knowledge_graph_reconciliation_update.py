#!/usr/bin/env python3
"""Append Batch 26 knowledge graph, entity resolution, and reconciliation actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T23:52:38Z"
BATCH = 26
SLICE = "knowledge graph, entity resolution, reconciliation, source authority, and context-quality worker actions"
NEXT_SLICE = "search, crawling, retrieval, indexing, and source-monitoring worker actions"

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
    ("w3c.rdf11_concepts", "RDF 1.1 Concepts and Abstract Syntax", "https://www.w3.org/TR/rdf11-concepts/", "W3C", "W3C Recommendation defining RDF graphs, triples, datasets, named graphs, IRIs, literals, blank nodes, and change over time."),
    ("w3c.sparql11_query", "SPARQL 1.1 Query Language", "https://www.w3.org/TR/sparql11-query/", "W3C", "W3C Recommendation for querying RDF graphs and datasets."),
    ("w3c.shacl", "Shapes Constraint Language", "https://www.w3.org/TR/shacl/", "W3C", "W3C Recommendation for validating RDF graphs against shapes and constraints."),
    ("w3c.prov_o", "PROV-O: The PROV Ontology", "https://www.w3.org/TR/prov-o/", "W3C", "W3C Recommendation for modeling provenance with entities, activities, agents, and relationships."),
    ("w3c.json_ld11", "JSON-LD 1.1", "https://www.w3.org/TR/json-ld11/", "W3C", "W3C Recommendation for JSON-based linked data, contexts, compaction, expansion, and framing."),
    ("schema_org.data_model", "Schema.org Data Model", "https://schema.org/docs/datamodel.html", "Schema.org", "Schema.org data model documentation for types, properties, domains, ranges, identifiers, URLs, and sameAs/mainEntity relationships."),
    ("rdflib.docs", "RDFLib Documentation", "https://rdflib.readthedocs.io/en/stable/", "RDFLib", "Official RDFLib documentation for parsing, serializing, merging, querying, persistence, named graphs, SPARQL, and security considerations."),
    ("apache_jena.docs", "Apache Jena Documentation", "https://jena.apache.org/documentation/", "Apache Software Foundation", "Official Apache Jena documentation for RDF, SPARQL, Fuseki, inference, SHACL, TDB2, RDF Patch, and command-line tools."),
    ("rdflib.pyshacl", "RDFLib/pySHACL", "https://github.com/RDFLib/pySHACL", "RDFLib", "Official pySHACL repository for SHACL validation in Python."),
    ("neo4j.graphrag", "Neo4j GraphRAG for Python", "https://neo4j.com/docs/neo4j-graphrag-python/current/", "Neo4j", "Official Neo4j GraphRAG Python documentation."),
    ("neo4j.vector_indexes", "Neo4j Vector Indexes", "https://neo4j.com/docs/cypher-manual/current/indexes/semantic-indexes/vector-indexes/", "Neo4j", "Official Neo4j Cypher documentation for vector indexes."),
    ("openlineage.object_model", "OpenLineage Object Model", "https://openlineage.io/docs/spec/object-model/", "OpenLineage", "Official OpenLineage object model for jobs, runs, datasets, facets, and lineage events."),
    ("datahub.metadata_model", "DataHub Metadata Model", "https://docs.datahub.com/docs/metadata-modeling/metadata-model/", "DataHub", "Official DataHub metadata model documentation for entities, aspects, relationships, URNs, and graph queries."),
    ("openmetadata.metadata_standard", "OpenMetadata Metadata Standard", "https://docs.open-metadata.org/latest/main-concepts/metadata-standard", "OpenMetadata", "Official OpenMetadata metadata standard documentation."),
    ("splink.docs", "Splink Documentation", "https://moj-analytical-services.github.io/splink/", "Splink", "Official Splink documentation for probabilistic record linkage, deduplication, blocking, matching, and evaluation."),
    ("dedupe.docs", "Dedupe Documentation", "https://docs.dedupe.io/", "Dedupe", "Official Dedupe documentation for entity resolution and deduplication workflows."),
    ("recordlinkage.docs", "Python Record Linkage Toolkit Documentation", "https://recordlinkage.readthedocs.io/en/latest/", "Python Record Linkage Toolkit", "Official recordlinkage documentation for preprocessing, indexing, comparing, classification, annotation, and evaluation."),
    ("openrefine.reconciling", "OpenRefine Reconciling", "https://openrefine.org/docs/manual/reconciling", "OpenRefine", "Official OpenRefine manual for reconciliation, authority matching, entity resolution, and human review."),
    ("great_expectations.core_intro", "Great Expectations GX Core Introduction", "https://docs.greatexpectations.io/docs/core/introduction/", "Great Expectations", "Official GX Core introduction for data validation workflows."),
    ("soda.docs", "Soda Documentation", "https://docs.soda.io/", "Soda", "Official Soda documentation for data quality, contracts, tests, observability, deployment options, and integrations."),
    ("soda_core.repo", "sodadata/soda-core", "https://github.com/sodadata/soda-core", "Soda", "Official Soda Core repository for a data contract verification engine with CLI and Python API."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for i in range(max(0, 50 - total)):
        values[-1 - i] = 4
    return dict(zip(SCORE_FIELDS, values))


def source_entries() -> list[dict[str, object]]:
    return [
        {
            "source_id": sid,
            "title": title,
            "url": url,
            "publisher": publisher,
            "source_type": "github_readme" if "github.com" in url else "official_docs",
            "notes": notes,
        }
        for sid, title, url, publisher, notes in SOURCES
    ]


def contract(action_id: str, suffix: str) -> str:
    words = re.split(r"[._-]+", action_id)
    return "".join(word.capitalize() for word in words) + suffix + ".v1"


def urls(*source_ids: str) -> list[str]:
    return [URLS[source_id] for source_id in source_ids]


def action(
    action_id: str,
    display_name: str,
    category: str,
    one_liner: str,
    problem: str,
    sources: list[str],
    success: list[str],
    receipt_fields: list[str],
    forbidden: list[str],
    runtime_classes: list[str] | None = None,
    interfaces: list[str] | None = None,
    deterministic: str | None = None,
    fallback: str | None = None,
    idempotency: str | None = None,
    retry: str = "retry_read_only_graph_or_reconciliation_worker_with_same_source_and_policy_hash",
    dlq: str = "dead_letter_unverifiable_or_policy_blocked_graph_record_after_retry_budget",
    total_score: int = 48,
    openhubs: list[str] | None = None,
    implementations: list[str] | None = None,
    notes: str = "",
) -> dict[str, object]:
    return {
        "action_id": action_id,
        "display_name": display_name,
        "category": category,
        "one_liner": one_liner,
        "common_current_implementations": implementations or ["local_job", "queue_worker", "k8s_job", "cloud_function"],
        "agent_problem_it_solves": problem,
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": runtime_classes or ["local_function", "queue_worker", "k8s_job", "cloud_function"],
        "agent_interfaces": interfaces or ["MCP tool", "HTTP API", "CLI", "SDK"],
        "deterministic_first_path": deterministic or "validate_inputs_then_emit_read_only_graph_or_reconciliation_receipt",
        "fallback_path": fallback or "route_low_confidence_conflicting_or_policy_sensitive_records_to_human_review",
        "success_criteria": success,
        "idempotency_strategy": idempotency or "source_hash + graph_scope_hash + policy_hash",
        "retry_strategy": retry,
        "dlq_strategy": dlq,
        "security_policy": {"secrets_required": False, "forbidden": forbidden},
        "receipt_fields": receipt_fields,
        "openhubs": openhubs or ["OpenContextHub", "OpenReconciliationHub", "OpenReceiptHub", "OpenVerificationHub"],
        "scores": score(total_score),
        "teleon_fit_score": total_score,
        "source_urls": sources,
        "integration_status": "candidate_adapter",
        "notes": notes,
    }


ACTIONS = [
    action(
        "kg.rdf_graph_named_graph_import_receipt",
        "RDF Graph Named Graph Import Receipt",
        "context_verification",
        "Import RDF triples into default or named graph scopes with graph name, source hash, parse format, triple count, and dataset snapshot receipts.",
        "Agents need graph-scope receipts so claims from different sources do not collapse into one undifferentiated context store.",
        urls("w3c.rdf11_concepts", "rdflib.docs", "apache_jena.docs"),
        ["graph_name_recorded", "source_hash_recorded", "parse_format_recorded", "triple_count_recorded", "dataset_snapshot_recorded"],
        ["source_hash", "graph_name", "format", "triple_count", "dataset_snapshot_hash"],
        ["merge_sources_without_named_graph", "drop_blank_node_policy", "accept_unparsed_triples_as_truth"],
        total_score=50,
        deterministic="parse_rdf_into_declared_default_or_named_graph_and_record_dataset_snapshot",
        idempotency="source_hash + graph_name + parser_version + dataset_policy_hash",
    ),
    action(
        "kg.jsonld_context_compaction_review",
        "JSON-LD Context Compaction Review",
        "context_verification",
        "Review JSON-LD context expansion, compaction, framing, @id handling, term aliases, remote-context use, and output hash before ingest.",
        "Agents need JSON-LD context receipts because small context changes can alter entity identifiers, terms, and graph meaning.",
        urls("w3c.json_ld11", "schema_org.data_model", "rdflib.docs"),
        ["context_hash_recorded", "expansion_hash_recorded", "compaction_hash_recorded", "remote_context_policy_recorded", "id_policy_recorded"],
        ["context_hash", "remote_context_count", "expanded_hash", "compacted_hash", "term_alias_count"],
        ["load_remote_context_without_policy", "hide_context_change", "drop_at_id_or_at_type"],
        total_score=48,
        deterministic="expand_and_compact_jsonld_with_declared_context_policy_and_hashes",
        fallback="hold_remote_context_or_identifier_drift_for_review",
        idempotency="json_hash + context_hash + jsonld_processor_version",
    ),
    action(
        "kg.sparql_query_result_receipt",
        "SPARQL Query Result Receipt",
        "context_verification",
        "Run or review SPARQL queries with query hash, dataset version, named graph scope, variables, row count, result hash, and timeout receipts.",
        "Agents need query receipts before using graph results as evidence in answers, reports, or downstream decisions.",
        urls("w3c.sparql11_query", "rdflib.docs", "apache_jena.docs"),
        ["query_hash_recorded", "dataset_version_recorded", "named_graph_scope_recorded", "row_count_recorded", "result_hash_recorded"],
        ["query_hash", "dataset_version", "graph_scope", "row_count", "result_hash"],
        ["answer_from_graph_without_query_receipt", "query_private_graph_without_scope", "hide_timeout_or_partial_result"],
        runtime_classes=["local_function", "queue_worker", "k8s_job", "cloud_function"],
        total_score=49,
        deterministic="execute_read_only_sparql_query_against_declared_dataset_scope",
        fallback="route_mutating_or_timeout_sparql_operation_to_review",
        idempotency="query_hash + dataset_version + graph_scope_hash",
    ),
    action(
        "kg.shacl_shape_validation_gate",
        "SHACL Shape Validation Gate",
        "data_validation",
        "Validate RDF graph data against SHACL shapes with shapes graph hash, focus nodes, severity, violation paths, and promotion decision receipts.",
        "Agents need a deterministic gate before accepting ontology/schema changes or graph ingests as valid context.",
        urls("w3c.shacl", "rdflib.pyshacl", "apache_jena.docs"),
        ["shapes_graph_hash_recorded", "data_graph_hash_recorded", "conformance_recorded", "violation_paths_recorded", "decision_recorded"],
        ["data_graph_hash", "shapes_graph_hash", "conforms", "violation_count", "decision"],
        ["promote_graph_without_shape_validation", "ignore_violation_severity", "hide_shape_version"],
        runtime_classes=["local_function", "queue_worker", "k8s_job", "cloud_function"],
        total_score=50,
        deterministic="run_shacl_validation_and_emit_conformance_report_receipt",
        fallback="block_promotion_or_route_violations_to_human_review",
        idempotency="data_graph_hash + shapes_graph_hash + validator_version",
    ),
    action(
        "kg.prov_activity_entity_agent_lineage_pack",
        "PROV Activity Entity Agent Lineage Pack",
        "context_verification",
        "Normalize provenance into entity, activity, agent, generation, usage, attribution, and derivation records with source handles.",
        "Agents need provenance packs so generated context can explain who did what, using what source, when, and with what derivation.",
        urls("w3c.prov_o", "w3c.rdf11_concepts", "openlineage.object_model"),
        ["entity_ids_recorded", "activity_ids_recorded", "agent_ids_recorded", "derivation_edges_recorded", "source_handles_recorded"],
        ["entity_count", "activity_count", "agent_count", "derivation_edge_count", "source_handle_count"],
        ["claim_provenance_without_agent_or_activity", "drop_derivation_edge", "hide_source_handle"],
        total_score=50,
        deterministic="map_source_events_to_prov_entities_activities_agents_and_derivation_edges",
        idempotency="source_event_hash + prov_mapping_version + source_handle_policy_hash",
    ),
    action(
        "kg.schema_org_type_mapping_receipt",
        "Schema.org Type Mapping Receipt",
        "structured_extraction",
        "Map extracted entities to Schema.org types and properties with domain/range hints, identifier/url/sameAs/mainEntity policy, and validation receipts.",
        "Agents need a common public vocabulary boundary for companies, products, people, pages, offers, articles, and events.",
        urls("schema_org.data_model", "w3c.json_ld11", "w3c.rdf11_concepts"),
        ["type_recorded", "property_mapping_recorded", "domain_range_notes_recorded", "identifier_policy_recorded", "source_url_recorded"],
        ["entity_count", "type_count", "property_count", "identifier_count", "mapping_hash"],
        ["treat_schema_org_as_universal_truth", "use_same_as_without_evidence", "drop_source_url"],
        total_score=48,
        deterministic="map_entities_to_schema_org_terms_with_identifier_and_source_policy_receipt",
        fallback="route_ambiguous_type_or_sameas_claim_to_review",
        idempotency="entity_source_hash + mapping_policy_hash + schema_version",
    ),
    action(
        "kg.rdflib_triple_canonicalization_receipt",
        "RDFLib Triple Canonicalization Receipt",
        "data_validation",
        "Parse, normalize, serialize, merge, and compare RDF graphs with parser/serializer versions, namespace bindings, blank node policy, and graph hashes.",
        "Agents need stable graph hashes before comparing, caching, deduplicating, or promoting RDF context snapshots.",
        urls("rdflib.docs", "w3c.rdf11_concepts", "w3c.json_ld11"),
        ["parser_version_recorded", "serializer_format_recorded", "namespace_bindings_recorded", "blank_node_policy_recorded", "graph_hash_recorded"],
        ["input_hash", "parser_version", "serialization_format", "namespace_binding_count", "graph_hash"],
        ["compare_raw_serialization_as_graph_equivalence", "drop_blank_node_policy", "fetch_untrusted_network_resource_without_policy"],
        total_score=48,
        deterministic="parse_and_serialize_rdf_with_declared_format_namespace_and_blank_node_policy",
        fallback="route_untrusted_network_or_blank_node_instability_to_review",
        idempotency="input_hash + parser_version + serializer_format + canonicalization_policy_hash",
    ),
    action(
        "kg.jena_reasoner_inference_delta_review",
        "Jena Reasoner Inference Delta Review",
        "context_verification",
        "Review inferred triples from Jena/RDFS/OWL/rule-style reasoning with base graph hash, reasoner config, entailment regime, and inference delta.",
        "Agents need to distinguish observed claims from inferred claims before using a graph result as evidence.",
        urls("apache_jena.docs", "w3c.rdf11_concepts", "w3c.shacl"),
        ["base_graph_hash_recorded", "reasoner_config_recorded", "entailment_regime_recorded", "inferred_triple_count_recorded", "delta_hash_recorded"],
        ["base_graph_hash", "reasoner_config_hash", "entailment_regime", "inferred_count", "delta_hash"],
        ["treat_inferred_claim_as_observed", "hide_reasoner_config", "promote_inference_without_shape_check"],
        runtime_classes=["local_job", "queue_worker", "k8s_job", "human_review"],
        total_score=47,
        deterministic="run_reasoner_against_base_graph_and_record_observed_vs_inferred_delta",
        fallback="route_new_or_conflicting_inferences_to_review_and_shape_validation",
        idempotency="base_graph_hash + reasoner_config_hash + rules_hash",
    ),
    action(
        "kg.neo4j_graph_ingest_constraint_receipt",
        "Neo4j Graph Ingest Constraint Receipt",
        "data_ingestion",
        "Ingest node/edge records into a property graph with labels, relationship types, uniqueness constraints, batch manifest, and rejected-row receipts.",
        "Agents need graph-ingest receipts before using a property graph as structured operational memory.",
        urls("neo4j.graphrag", "neo4j.vector_indexes", "datahub.metadata_model"),
        ["label_set_recorded", "relationship_types_recorded", "constraint_policy_recorded", "batch_manifest_recorded", "rejected_rows_recorded"],
        ["batch_id", "node_count", "edge_count", "constraint_count", "rejected_row_count"],
        ["ingest_without_constraint_policy", "merge_entities_without_evidence", "drop_rejected_rows"],
        runtime_classes=["local_job", "queue_worker", "k8s_job", "cloud_run_job"],
        total_score=48,
        deterministic="validate_node_edge_records_then_ingest_with_constraints_and_rejection_manifest",
        fallback="dead_letter_constraint_conflict_or_entity_merge_ambiguity",
        idempotency="batch_manifest_hash + graph_schema_hash + constraint_policy_hash",
    ),
    action(
        "kg.neo4j_vector_graph_retrieval_fusion_receipt",
        "Neo4j Vector Graph Retrieval Fusion Receipt",
        "rag_ingestion",
        "Fuse vector retrieval with graph-neighborhood expansion using index name, embedding model, Cypher query hash, neighborhood policy, and result receipts.",
        "Agents need GraphRAG retrieval receipts that preserve both semantic similarity evidence and graph traversal evidence.",
        urls("neo4j.graphrag", "neo4j.vector_indexes"),
        ["vector_index_recorded", "embedding_model_recorded", "cypher_query_hash_recorded", "neighborhood_policy_recorded", "result_hash_recorded"],
        ["vector_index", "embedding_model", "cypher_query_hash", "node_count", "result_hash"],
        ["answer_without_retrieval_receipt", "mix_embedding_models_without_marker", "expand_private_neighborhood_without_scope"],
        runtime_classes=["local_function", "queue_worker", "k8s_job", "cloud_function"],
        total_score=50,
        deterministic="retrieve_vector_candidates_then_expand_declared_graph_neighborhood_with_result_hash",
        fallback="route_low_similarity_or_private_graph_expansion_to_review",
        idempotency="query_hash + vector_index + embedding_model + graph_snapshot_hash",
    ),
    action(
        "kg.graph_entity_neighborhood_context_pack",
        "Graph Entity Neighborhood Context Pack",
        "compression_context_budgeting",
        "Compress an entity-centered graph neighborhood into a token-bounded context pack with edge types, source handles, path lengths, and omission receipts.",
        "Agents need compact graph context without losing why a relationship was included or omitted.",
        urls("w3c.rdf11_concepts", "neo4j.graphrag", "datahub.metadata_model"),
        ["root_entity_recorded", "edge_type_policy_recorded", "path_length_recorded", "source_handles_recorded", "omission_receipt_recorded"],
        ["root_entity_id", "node_count", "edge_count", "token_budget", "omitted_edge_count"],
        ["compress_away_source_handles", "include_private_edges_without_scope", "hide_omitted_claims"],
        runtime_classes=["local_function", "queue_worker", "cloud_function", "k8s_job"],
        total_score=49,
        deterministic="select_and_compress_graph_neighborhood_with_source_handles_and_token_budget",
        fallback="route_over_budget_or_untrusted_edges_to_context_review",
        idempotency="root_entity_id + graph_snapshot_hash + context_policy_hash",
    ),
    action(
        "kg.entity_resolution_blocking_candidate_pack",
        "Entity Resolution Blocking Candidate Pack",
        "context_verification",
        "Generate candidate match blocks for entity resolution with blocking keys, pair counts, reduction ratio, sampling, and explainable comparison plan.",
        "Agents need bounded candidate sets before comparing millions of possible entity pairs.",
        urls("splink.docs", "recordlinkage.docs", "dedupe.docs"),
        ["blocking_rules_recorded", "candidate_pair_count_recorded", "reduction_ratio_recorded", "sample_pairs_recorded", "comparison_plan_recorded"],
        ["dataset_hash", "blocking_rule_hash", "candidate_pair_count", "reduction_ratio", "sample_hash"],
        ["full_cartesian_match_without_budget", "hide_blocking_rule", "drop_negative_examples"],
        runtime_classes=["local_job", "queue_worker", "k8s_job", "cloud_run_job"],
        total_score=50,
        deterministic="generate_candidate_pairs_with_declared_blocking_rules_and_reduction_receipt",
        fallback="route_exploding_pair_counts_to_sampling_and_review",
        idempotency="dataset_hash + blocking_rule_hash + normalization_policy_hash",
    ),
    action(
        "kg.splink_match_probability_threshold_review",
        "Splink Match Probability Threshold Review",
        "data_validation",
        "Review probabilistic linkage outputs with match weights, probabilities, thresholds, clerical-review bands, clusters, and evaluation metrics.",
        "Agents need policy-controlled thresholds before merging records from probabilistic linkage.",
        urls("splink.docs", "recordlinkage.docs"),
        ["model_settings_recorded", "threshold_recorded", "probability_recorded", "clerical_band_recorded", "cluster_count_recorded"],
        ["model_settings_hash", "threshold", "candidate_pair_count", "auto_match_count", "review_count"],
        ["auto_merge_probabilistic_matches_without_review_band", "hide_threshold_change", "drop_false_positive_metric"],
        runtime_classes=["local_job", "queue_worker", "k8s_job", "human_review"],
        total_score=50,
        deterministic="score_candidate_pairs_and_apply_declared_auto_match_review_and_reject_thresholds",
        fallback="route_borderline_or_high_impact_pairs_to_human_review",
        idempotency="candidate_pair_hash + model_settings_hash + threshold_policy_hash",
    ),
    action(
        "kg.dedupe_training_label_active_learning_receipt",
        "Dedupe Training Label Active Learning Receipt",
        "human_approval_review",
        "Track active-learning label prompts, positive/negative examples, uncertain pairs, training settings, model hash, and reviewer decisions.",
        "Entity-resolution workers need label provenance so future merges can explain the training evidence behind a model.",
        urls("dedupe.docs", "recordlinkage.docs"),
        ["label_prompt_recorded", "positive_examples_recorded", "negative_examples_recorded", "model_hash_recorded", "reviewer_decisions_recorded"],
        ["training_set_hash", "positive_count", "negative_count", "uncertain_pair_count", "model_hash"],
        ["train_without_negative_examples", "hide_reviewer_identity_policy", "reuse_labels_outside_scope"],
        runtime_classes=["local_job", "durable_workflow", "human_review", "queue_worker"],
        interfaces=["MCP tool", "HTTP API", "dashboard action", "CLI"],
        total_score=48,
        deterministic="capture_active_learning_labels_and_model_training_receipt",
        fallback="hold_unlabeled_uncertain_pairs_for_human_review",
        idempotency="training_dataset_hash + label_set_hash + settings_hash",
    ),
    action(
        "kg.recordlinkage_feature_compare_receipt",
        "Record Linkage Feature Compare Receipt",
        "data_validation",
        "Compute record-linkage comparison features with preprocessing, indexing, similarity algorithms, classification inputs, and evaluation receipts.",
        "Agents need field-level comparison evidence before claiming two records refer to the same entity.",
        urls("recordlinkage.docs", "splink.docs"),
        ["preprocessing_policy_recorded", "indexing_method_recorded", "comparison_features_recorded", "classifier_input_recorded", "evaluation_metrics_recorded"],
        ["candidate_pair_hash", "feature_matrix_hash", "comparison_count", "classifier_input_hash", "metrics_hash"],
        ["merge_without_field_comparison_receipt", "hide_normalization_policy", "ignore_evaluation_metrics"],
        runtime_classes=["local_job", "queue_worker", "k8s_job"],
        total_score=48,
        deterministic="preprocess_index_compare_and_record_feature_matrix_receipts",
        fallback="route_missing_features_or_low_precision_results_to_review",
        idempotency="candidate_pair_hash + feature_config_hash + normalization_policy_hash",
    ),
    action(
        "kg.openrefine_reconciliation_service_receipt",
        "OpenRefine Reconciliation Service Receipt",
        "context_verification",
        "Record reconciliation service endpoint, query fields, candidate IDs, scores, selected match, reviewer decision, and authority source.",
        "Agents need authority-matching receipts when normalizing messy names to external identifiers.",
        urls("openrefine.reconciling", "schema_org.data_model"),
        ["service_url_recorded", "query_fields_recorded", "candidate_ids_recorded", "scores_recorded", "review_decision_recorded"],
        ["service_url", "query_hash", "candidate_count", "selected_id", "decision"],
        ["accept_external_identifier_without_review", "send_private_data_to_reconciliation_service_without_scope", "hide_candidate_scores"],
        runtime_classes=["local_function", "browser_worker", "queue_worker", "human_review"],
        interfaces=["MCP tool", "HTTP API", "dashboard action", "CLI"],
        total_score=49,
        deterministic="query_declared_reconciliation_service_and_record_candidates_scores_and_decision",
        fallback="route_ambiguous_or_private_reconciliation_to_human_review",
        idempotency="service_url + query_hash + candidate_policy_hash",
    ),
    action(
        "kg.source_authority_precedence_policy_check",
        "Source Authority Precedence Policy Check",
        "context_verification",
        "Apply source-authority precedence rules across official, primary, secondary, stale, inferred, and user-provided claims with decision receipts.",
        "Agents need a deterministic way to prefer official and fresher sources without hiding conflicting evidence.",
        urls("schema_org.data_model", "w3c.prov_o", "w3c.rdf11_concepts"),
        ["source_authority_tier_recorded", "freshness_recorded", "claim_hash_recorded", "conflict_count_recorded", "decision_recorded"],
        ["claim_hash", "source_count", "authority_tier", "freshness_status", "decision"],
        ["promote_claim_without_source_handle", "hide_lower_authority_conflict", "override_policy_without_receipt"],
        total_score=50,
        deterministic="rank_claims_by_source_authority_freshness_and_policy_then_emit_decision",
        fallback="route_conflicts_or_policy_overrides_to_review",
        idempotency="claim_cluster_hash + authority_policy_hash + freshness_policy_hash",
    ),
    action(
        "kg.conflicting_claim_reconciliation_packet",
        "Conflicting Claim Reconciliation Packet",
        "human_approval_review",
        "Package conflicting claims with source handles, authority tiers, timestamps, provenance, graph edges, and recommended resolution for review.",
        "Agents need a review packet when two credible sources disagree on ownership, pricing, status, dates, people, or technical facts.",
        urls("w3c.prov_o", "openrefine.reconciling", "datahub.metadata_model"),
        ["conflict_cluster_recorded", "source_handles_recorded", "authority_tiers_recorded", "timestamps_recorded", "review_decision_recorded"],
        ["conflict_cluster_hash", "claim_count", "source_count", "authority_policy_hash", "decision"],
        ["auto_resolve_high_impact_conflict", "hide_dissenting_source", "drop_timestamp_or_provenance"],
        runtime_classes=["durable_workflow", "human_review", "queue_worker", "cloud_function"],
        interfaces=["dashboard action", "MCP tool", "HTTP API", "queue command"],
        total_score=50,
        deterministic="assemble_conflicting_claim_evidence_packet_with_policy_recommendation",
        fallback="hold_until_human_decision_when_conflict_is_high_impact_or_ambiguous",
        idempotency="conflict_cluster_hash + authority_policy_hash + review_schema_hash",
    ),
    action(
        "kg.entity_alias_merge_split_review",
        "Entity Alias Merge Split Review",
        "human_approval_review",
        "Review entity alias, merge, and split decisions with identifiers, evidence pairs, negative examples, affected edges, and rollback receipts.",
        "Agents need governed merge/split actions because mistaken identity resolution contaminates every downstream task.",
        urls("splink.docs", "dedupe.docs", "recordlinkage.docs", "openrefine.reconciling"),
        ["entity_ids_recorded", "merge_or_split_decision_recorded", "evidence_pairs_recorded", "affected_edges_recorded", "rollback_receipt_recorded"],
        ["entity_id_set_hash", "decision", "evidence_pair_count", "affected_edge_count", "rollback_hash"],
        ["auto_merge_identity_without_review", "drop_negative_evidence", "mutate_graph_without_rollback_receipt"],
        runtime_classes=["durable_workflow", "human_review", "queue_worker", "local_job"],
        interfaces=["dashboard action", "MCP tool", "HTTP API", "CLI"],
        total_score=50,
        deterministic="prepare_merge_split_candidate_with_evidence_affected_edges_and_rollback_plan",
        fallback="hold_graph_mutation_until_human_approval",
        idempotency="entity_candidate_set_hash + evidence_hash + merge_policy_hash",
    ),
    action(
        "kg.lineage_openlineage_event_normalize",
        "OpenLineage Event Normalize",
        "context_verification",
        "Normalize OpenLineage run, job, dataset, input/output, facet, lifecycle, and error events into a graph-ready lineage receipt.",
        "Agents need normalized lineage events before reasoning over pipelines, datasets, dependencies, and impact analysis.",
        urls("openlineage.object_model", "datahub.metadata_model", "openmetadata.metadata_standard"),
        ["run_id_recorded", "job_namespace_recorded", "dataset_namespace_recorded", "facet_count_recorded", "event_type_recorded"],
        ["run_id", "job_namespace", "job_name", "dataset_count", "facet_count"],
        ["drop_dataset_namespace", "trust_custom_facet_without_schema", "hide_failed_run_event"],
        runtime_classes=["cloud_function", "queue_worker", "k8s_job", "local_function"],
        total_score=50,
        deterministic="validate_and_normalize_openlineage_event_into_lineage_graph_receipt",
        fallback="dead_letter_unknown_facet_or_missing_job_dataset_identity",
        idempotency="producer + run_id + event_time + job_namespace + job_name",
    ),
    action(
        "kg.datahub_metadata_aspect_sync_receipt",
        "DataHub Metadata Aspect Sync Receipt",
        "data_ingestion",
        "Sync metadata aspects, entity URNs, keys, ownership, tags, glossary terms, relationships, and versioned aspect hashes into a receipt-backed graph.",
        "Agents need metadata-catalog receipts so they can reason about data assets without repeatedly crawling catalog APIs.",
        urls("datahub.metadata_model", "openlineage.object_model"),
        ["urn_recorded", "aspect_name_recorded", "aspect_version_recorded", "relationship_edges_recorded", "sync_hash_recorded"],
        ["entity_urn", "aspect_count", "relationship_count", "versioned_aspect_count", "sync_hash"],
        ["sync_catalog_without_access_scope", "drop_aspect_version", "hide_soft_deleted_entity_status"],
        runtime_classes=["queue_worker", "cloud_function", "k8s_job", "local_job"],
        total_score=49,
        deterministic="fetch_declared_metadata_aspects_and_relationships_then_record_versioned_sync_receipt",
        fallback="dead_letter_access_denied_or_schema_mismatch_aspect",
        idempotency="entity_urn + aspect_set_hash + catalog_snapshot_time",
    ),
    action(
        "kg.openmetadata_asset_quality_context_pack",
        "OpenMetadata Asset Quality Context Pack",
        "context_verification",
        "Build an asset-quality context pack from OpenMetadata-style entities, owners, lineage, tags, tests, freshness, usage, and governance fields.",
        "Agents need a compact metadata and quality context before recommending data-asset changes or answering catalog questions.",
        urls("openmetadata.metadata_standard", "openlineage.object_model", "soda.docs"),
        ["asset_identifier_recorded", "owner_recorded", "lineage_recorded", "quality_status_recorded", "governance_fields_recorded"],
        ["asset_id", "owner_count", "lineage_edge_count", "quality_check_count", "context_hash"],
        ["summarize_asset_without_owner_or_lineage", "hide_failed_quality_check", "include_restricted_metadata_without_scope"],
        runtime_classes=["local_function", "queue_worker", "cloud_function", "k8s_job"],
        total_score=48,
        deterministic="collect_asset_metadata_lineage_quality_and_governance_fields_into_context_pack",
        fallback="route_restricted_or_failed_quality_assets_to_review",
        idempotency="asset_id + metadata_snapshot_hash + context_policy_hash",
    ),
    action(
        "kg.great_expectations_context_quality_gate",
        "Great Expectations Context Quality Gate",
        "benchmark_eval_harness",
        "Run or review expectation-suite validation for context datasets with batch identifier, expectation suite, validation result, and promotion decision.",
        "Agents need data-quality gates before treating context datasets as trusted evidence sources.",
        urls("great_expectations.core_intro", "soda.docs", "soda_core.repo"),
        ["batch_identifier_recorded", "expectation_suite_recorded", "validation_result_recorded", "unexpected_count_recorded", "promotion_decision_recorded"],
        ["batch_identifier", "suite_hash", "success_count", "failure_count", "decision"],
        ["promote_context_dataset_without_quality_gate", "hide_unexpected_values", "change_expectations_without_receipt"],
        runtime_classes=["local_job", "queue_worker", "k8s_job", "cloud_function"],
        total_score=49,
        deterministic="run_expectation_suite_against_context_dataset_and_emit_validation_receipt",
        fallback="block_promotion_or_route_failures_to_review",
        idempotency="dataset_snapshot_hash + expectation_suite_hash + validation_engine_version",
    ),
    action(
        "kg.soda_quality_check_receipt",
        "Soda Quality Check Receipt",
        "data_validation",
        "Run Soda-style data checks or contracts with check YAML hash, metric results, failed rows policy, alert routing, and quality decision receipts.",
        "Agents need contract and quality receipts before refreshing downstream context, dashboards, or RAG indexes.",
        urls("soda.docs", "soda_core.repo", "great_expectations.core_intro"),
        ["contract_hash_recorded", "metric_results_recorded", "failed_check_count_recorded", "alert_route_recorded", "decision_recorded"],
        ["dataset_hash", "contract_hash", "check_count", "failed_check_count", "decision"],
        ["refresh_context_after_failed_quality_check", "hide_schema_contract_change", "send_sample_rows_without_scope"],
        runtime_classes=["local_job", "queue_worker", "k8s_job", "cloud_function"],
        total_score=48,
        deterministic="execute_declared_data_contract_checks_and_record_quality_decision",
        fallback="route_failed_checks_to_incident_or_human_review",
        idempotency="dataset_snapshot_hash + contract_hash + check_engine_version",
    ),
    action(
        "kg.context_staleness_supersession_review",
        "Context Staleness Supersession Review",
        "context_freshness",
        "Review stale, superseded, mutated, or conflicting graph/context snapshots with source timestamps, version links, authority tiers, and replacement decisions.",
        "Agents need a safe way to replace old context without deleting warnings, conflicts, or provenance.",
        urls("w3c.rdf11_concepts", "w3c.prov_o", "openlineage.object_model", "datahub.metadata_model"),
        ["source_timestamp_recorded", "snapshot_version_recorded", "supersession_link_recorded", "authority_tier_recorded", "decision_recorded"],
        ["old_snapshot_hash", "new_snapshot_hash", "source_timestamp", "supersession_edge_count", "decision"],
        ["delete_superseded_context_without_receipt", "hide_staleness_warning", "replace_context_without_source_authority_check"],
        runtime_classes=["durable_workflow", "queue_worker", "local_function", "human_review"],
        interfaces=["MCP tool", "HTTP API", "dashboard action", "queue command"],
        total_score=50,
        deterministic="compare_context_snapshots_and_emit_staleness_supersession_decision_packet",
        fallback="hold_conflicting_or_high_impact_supersession_for_review",
        idempotency="old_snapshot_hash + new_snapshot_hash + freshness_policy_hash",
    ),
]

QUARANTINE = [
    {
        "item": "knowledge graph triples or claims accepted as truth without source handle, named graph, timestamp, provenance, and validation",
        "url": URLS["w3c.rdf11_concepts"],
        "reason": "RDF graphs can combine claims from many mutable sources; graph structure alone does not prove source authority or freshness.",
        "risk": "unsafe",
        "safe_alternative": "Use named graph imports, provenance packs, shape validation, and source-authority receipts.",
    },
    {
        "item": "entity merge, alias, or split performed automatically without match evidence, threshold policy, negative examples, rollback, and human review",
        "url": URLS["splink.docs"],
        "reason": "Wrong identity merges contaminate every downstream edge, summary, outreach record, and customer-facing answer.",
        "risk": "unsafe",
        "safe_alternative": "Use candidate blocking, probability thresholds, evidence packets, and human-approved merge/split receipts.",
    },
    {
        "item": "SPARQL or graph query result used for customer-facing answers without query text/hash, dataset version, graph scope, timeout, and result receipt",
        "url": URLS["w3c.sparql11_query"],
        "reason": "Graph answers are not auditable unless the exact query, graph scope, dataset snapshot, and result hash are preserved.",
        "risk": "unsafe",
        "safe_alternative": "Use SPARQL query result receipts with graph scope and dataset-version evidence.",
    },
    {
        "item": "schema, ontology, JSON-LD context, or shape changes promoted without SHACL validation, migration review, compatibility check, and rollback plan",
        "url": URLS["w3c.shacl"],
        "reason": "Ontology and context changes can silently change identifiers, required fields, constraints, and downstream meaning.",
        "risk": "destructive",
        "safe_alternative": "Use JSON-LD context review, SHACL validation gates, and migration/promotion receipts.",
    },
    {
        "item": "external reconciliation service or public identifier match used on private or personal data without consent, scope, privacy review, and candidate-score retention",
        "url": URLS["openrefine.reconciling"],
        "reason": "Authority reconciliation can send sensitive names or records to third-party services and create false positive identity matches.",
        "risk": "privacy",
        "safe_alternative": "Use scoped reconciliation receipts, local services when possible, candidate-score retention, and human review for ambiguous matches.",
    },
]


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def load_actions() -> list[dict[str, object]]:
    return [json.loads(line) for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text("\n".join(json.dumps(a, sort_keys=True) for a in actions) + "\n")
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for a in actions:
            writer.writerow(
                {
                    "action_id": a["action_id"],
                    "display_name": a["display_name"],
                    "category": a["category"],
                    "teleon_fit_score": a["teleon_fit_score"],
                    "primary_runtime": (a.get("runtime_classes") or [""])[0],
                    "source_count": len(a.get("source_urls") or []),
                }
            )


def update_sources() -> int:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path, {"schema": "common-capability-actions.sources.v1", "sources": []})
    existing = {s["source_id"] for s in data["sources"]}
    added = 0
    for src in source_entries():
        if src["source_id"] not in existing:
            data["sources"].append(src)
            existing.add(src["source_id"])
            added += 1
    write_json(path, data)

    notes = ROOT / "sources" / "source-notes.md"
    marker = "## Batch 26 - Knowledge graph, entity resolution, reconciliation, source authority, and context quality"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(
            text.rstrip()
            + f"\n\n{marker}\n\n"
            + "Official sources used for RDF/SPARQL/SHACL/PROV/JSON-LD graph standards, graph libraries, GraphRAG, metadata catalogs, entity-resolution tooling, reconciliation, and data-quality gates.\n\n"
            + rows
            + "\n"
        )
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
    patterns = [
        "RDF named graph import receipt",
        "JSON-LD context compaction review",
        "SPARQL query result receipt",
        "SHACL shape validation gate",
        "PROV lineage pack",
        "Schema.org type mapping receipt",
        "RDF canonicalization receipt",
        "Reasoner inference delta review",
        "Property graph ingest constraint receipt",
        "GraphRAG vector graph retrieval fusion receipt",
        "Graph neighborhood context pack",
        "Entity resolution blocking candidate pack",
        "Probabilistic match threshold review",
        "Active-learning entity labels receipt",
        "Record-linkage feature compare receipt",
        "OpenRefine reconciliation service receipt",
        "Source authority precedence check",
        "Conflicting claim reconciliation packet",
        "Entity alias merge/split review",
        "OpenLineage event normalize",
        "Metadata aspect sync receipt",
        "Asset quality context pack",
        "Context dataset quality gate",
        "Soda quality check receipt",
        "Context staleness supersession review",
    ]
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["graph ingest validation workflow", "entity resolution human-review workflow", "conflicting claim reconciliation workflow", "context supersession review workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["SPARQL query receipt endpoint", "metadata aspect sync endpoint", "quality check receipt endpoint", "source authority policy check endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["RDF graph ingest worker", "entity resolution blocking worker", "GraphRAG retrieval worker", "metadata lineage normalization worker", "data-quality gate worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["conflicting claim packet summarize", "entity merge evidence review", "source authority explanation", "graph context pack compression"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["graph query receipt MCP tool", "entity reconciliation MCP tool", "source authority MCP tool", "context freshness MCP tool"])
    write_json(
        ROOT / "catalog" / "knowledge-graph-reconciliation-patterns.json",
        {"schema": "common-capability-actions.knowledge_graph_reconciliation_patterns.v1", "patterns": patterns, "updated_at": NOW},
    )


def top_actions(actions: list[dict[str, object]], n: int, predicate=lambda a: True) -> list[dict[str, object]]:
    return sorted([a for a in actions if predicate(a)], key=lambda a: (-int(a["teleon_fit_score"]), str(a["action_id"])))[:n]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text(
        "# Top 50 Capability Actions\n\n"
        + "\n".join(f"{i}. `{a['action_id']}` - {a['display_name']} ({a['teleon_fit_score']}/50)" for i, a in enumerate(top_actions(actions, 50), 1))
        + "\n"
    )
    (reports / "top-20-agent-tools.md").write_text(
        "# Top 20 Agent Tools\n\n"
        + "\n".join(f"{i}. `{a['action_id']}` - {a['one_liner']}" for i, a in enumerate(top_actions(actions, 20, lambda a: "MCP tool" in a.get("agent_interfaces", []) or "HTTP API" in a.get("agent_interfaces", [])), 1))
        + "\n"
    )
    (reports / "top-20-quick-demos.md").write_text(
        "# Top 20 Quick Demos\n\n"
        + "\n".join(f"{i}. `{a['action_id']}` - {a['display_name']} ({', '.join(a.get('runtime_classes', [])[:3])})" for i, a in enumerate(top_actions(actions, 20, lambda a: "local_function" in a.get("runtime_classes", []) or "local_job" in a.get("runtime_classes", []) or "browser_worker" in a.get("runtime_classes", [])), 1))
        + "\n"
    )


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{a['action_id']}` ({a['teleon_fit_score']}/50): {a['one_liner']}" for a in ACTIONS)
    top_lines = "\n".join(f"- `{a['action_id']}` - {a['display_name']}" for a in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "knowledge-graph-reconciliation-worker-actions.md").write_text(
        f"""# Knowledge Graph, Entity Resolution, Reconciliation, And Context-Quality Worker Actions

Batch completed: `{NOW}`

This slice adds concrete graph, entity-resolution, reconciliation, source
authority, provenance, metadata-catalog, and context-quality actions that help
Teleon turn volatile agent context into governed evidence.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Graph records are evidence containers, not truth. Named graphs, source
  handles, provenance, shape validation, query receipts, and authority policy
  are required before a graph claim can influence downstream work.
- Entity resolution needs a merge/split control plane. Blocking, match
  probabilities, field-level comparison, active-learning labels, rollback, and
  human review are separate capabilities.
- GraphRAG should preserve both vector evidence and graph traversal evidence:
  index names, embedding model, graph snapshot, Cypher/SPARQL query hashes,
  neighborhood policy, and result hashes.
- Metadata catalogs and lineage standards are high-fit Teleon sources because
  they already model assets, jobs, runs, datasets, relationships, aspects,
  owners, and quality state.
- Data-quality checks should gate context refresh, graph promotion, RAG index
  refresh, and source supersession decisions.

## Honest Gaps

- No package was installed and no graph database, metadata catalog, entity
  resolution library, data-quality engine, browser, container, paid API, secret,
  or production dataset was executed or called.
- Public official docs and READMEs were used as source context for candidate
  capability design, not as proof that any local graph or entity-resolution
  tooling is installed or configured.
"""
    )


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(
        f"""# Executive Summary

Current status: twenty-six bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 26 added knowledge graph, entity resolution, reconciliation, source
authority, metadata-catalog, provenance, and context-quality actions. High-fit
additions include named graph import receipts, SHACL validation gates, PROV
lineage packs, GraphRAG retrieval fusion receipts, entity-resolution blocking
packs, source authority checks, conflicting-claim packets, merge/split reviews,
lineage event normalization, quality gates, and context supersession reviews.

Strategic finding:

Teleon should treat graph/context systems as governed evidence ledgers. A
stable CapabilityTask can swap RDF, property graph, metadata catalog, entity
resolution, data-quality, or GraphRAG runtimes only when source handles,
named scopes, provenance, validation, query receipts, match evidence, and
human-review boundaries are preserved.

No packages were installed. No graph database, metadata catalog, entity
resolution library, data-quality engine, browser, container, paid API, secret,
or production dataset was used by this batch.
"""
    )


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state["current_slice"] = SLICE
    state["last_batch_completed_at"] = NOW
    state["last_updated"] = NOW
    state["current_batch"] = BATCH
    state["catalog_entries"] = len(actions)
    state["capability_action_count"] = len(actions)
    state["source_count"] = source_count
    state["quarantine_count"] = quarantine_count
    state["next_slice"] = NEXT_SLICE
    state["batch_26"] = {
        "slice": SLICE,
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": "reports/knowledge-graph-reconciliation-worker-actions.md",
        "source_focus": [
            "W3C RDF, SPARQL, SHACL, PROV-O, JSON-LD, and Schema.org standards",
            "RDFLib, Apache Jena, pySHACL, Neo4j GraphRAG, OpenLineage, DataHub, and OpenMetadata",
            "Splink, Dedupe, recordlinkage, OpenRefine, Great Expectations, and Soda quality checks",
        ],
    }
    state["last_batch"] = {
        "batch": BATCH,
        "completed_at": NOW,
        "slice": SLICE,
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": state["batch_26"]["primary_report"],
        "source_focus": state["batch_26"]["source_focus"],
    }
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 26 - Knowledge graph, entity resolution, reconciliation, source authority, and context quality"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(
            text.rstrip()
            + f"""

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
- Added `catalog/knowledge-graph-reconciliation-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/knowledge-graph-reconciliation-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Graph claims need named scopes, source handles, provenance, validation, and
  query receipts before they should influence downstream agent decisions.
- Entity resolution should be decomposed into candidate blocking, probability
  scoring, comparison features, active-learning labels, merge/split review,
  rollback, and human approval.
- Metadata catalogs and lineage standards are natural Teleon source systems for
  assets, jobs, runs, relationships, owners, quality state, and impact analysis.
- Context freshness needs supersession receipts that preserve stale warnings,
  conflicting sources, and provenance instead of overwriting old context.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No package, graph database, entity-resolution library, metadata catalog,
  data-quality engine, browser, container, paid API, secret, or production
  dataset was called.

Next research slice: {NEXT_SLICE}.
"""
        )

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 26" not in status_text:
        status_path.write_text(
            status_text.rstrip()
            + f"""

## Batch 26

Completed knowledge graph, entity resolution, reconciliation, source authority,
and context-quality worker action research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/knowledge-graph-reconciliation-worker-actions.md
```

New high-fit graph/reconciliation candidates:

- `kg.rdf_graph_named_graph_import_receipt`
- `kg.shacl_shape_validation_gate`
- `kg.prov_activity_entity_agent_lineage_pack`
- `kg.neo4j_vector_graph_retrieval_fusion_receipt`
- `kg.entity_resolution_blocking_candidate_pack`
- `kg.splink_match_probability_threshold_review`
- `kg.source_authority_precedence_policy_check`
- `kg.conflicting_claim_reconciliation_packet`
- `kg.entity_alias_merge_split_review`
- `kg.lineage_openlineage_event_normalize`
- `kg.context_staleness_supersession_review`

Next recommended slice:

```text
{NEXT_SLICE}
```
"""
        )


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

    source_registry = read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})
    quarantine = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    source_count = len(source_registry.get("sources", []))
    quarantine_count = len(quarantine.get("items", []))
    update_state(actions, quarantine_count, source_count)
    write_executive_summary(actions, quarantine_count, source_count)

    print(
        json.dumps(
            {
                "batch": BATCH,
                "entries": len(actions),
                "sources": source_count,
                "quarantine": quarantine_count,
                "new_actions": len(new_actions),
                "updated_existing": updated_existing,
                "new_sources": source_added,
                "new_quarantine": quarantine_added,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
