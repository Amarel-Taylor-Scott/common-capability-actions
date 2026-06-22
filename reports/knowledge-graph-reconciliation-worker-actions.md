# Knowledge Graph, Entity Resolution, Reconciliation, And Context-Quality Worker Actions

Batch completed: `2026-06-09T23:52:38Z`

This slice adds concrete graph, entity-resolution, reconciliation, source
authority, provenance, metadata-catalog, and context-quality actions that help
Teleon turn volatile agent context into governed evidence.

## Sources

- RDF 1.1 Concepts and Abstract Syntax: https://www.w3.org/TR/rdf11-concepts/
- SPARQL 1.1 Query Language: https://www.w3.org/TR/sparql11-query/
- Shapes Constraint Language: https://www.w3.org/TR/shacl/
- PROV-O: The PROV Ontology: https://www.w3.org/TR/prov-o/
- JSON-LD 1.1: https://www.w3.org/TR/json-ld11/
- Schema.org Data Model: https://schema.org/docs/datamodel.html
- RDFLib Documentation: https://rdflib.readthedocs.io/en/stable/
- Apache Jena Documentation: https://jena.apache.org/documentation/
- RDFLib/pySHACL: https://github.com/RDFLib/pySHACL
- Neo4j GraphRAG for Python: https://neo4j.com/docs/neo4j-graphrag-python/current/
- Neo4j Vector Indexes: https://neo4j.com/docs/cypher-manual/current/indexes/semantic-indexes/vector-indexes/
- OpenLineage Object Model: https://openlineage.io/docs/spec/object-model/
- DataHub Metadata Model: https://docs.datahub.com/docs/metadata-modeling/metadata-model/
- OpenMetadata Metadata Standard: https://docs.open-metadata.org/latest/main-concepts/metadata-standard
- Splink Documentation: https://moj-analytical-services.github.io/splink/
- Dedupe Documentation: https://docs.dedupe.io/
- Python Record Linkage Toolkit Documentation: https://recordlinkage.readthedocs.io/en/latest/
- OpenRefine Reconciling: https://openrefine.org/docs/manual/reconciling
- Great Expectations GX Core Introduction: https://docs.greatexpectations.io/docs/core/introduction/
- Soda Documentation: https://docs.soda.io/
- sodadata/soda-core: https://github.com/sodadata/soda-core

## New Actions

- `kg.rdf_graph_named_graph_import_receipt` (50/50): Import RDF triples into default or named graph scopes with graph name, source hash, parse format, triple count, and dataset snapshot receipts.
- `kg.jsonld_context_compaction_review` (48/50): Review JSON-LD context expansion, compaction, framing, @id handling, term aliases, remote-context use, and output hash before ingest.
- `kg.sparql_query_result_receipt` (49/50): Run or review SPARQL queries with query hash, dataset version, named graph scope, variables, row count, result hash, and timeout receipts.
- `kg.shacl_shape_validation_gate` (50/50): Validate RDF graph data against SHACL shapes with shapes graph hash, focus nodes, severity, violation paths, and promotion decision receipts.
- `kg.prov_activity_entity_agent_lineage_pack` (50/50): Normalize provenance into entity, activity, agent, generation, usage, attribution, and derivation records with source handles.
- `kg.schema_org_type_mapping_receipt` (48/50): Map extracted entities to Schema.org types and properties with domain/range hints, identifier/url/sameAs/mainEntity policy, and validation receipts.
- `kg.rdflib_triple_canonicalization_receipt` (48/50): Parse, normalize, serialize, merge, and compare RDF graphs with parser/serializer versions, namespace bindings, blank node policy, and graph hashes.
- `kg.jena_reasoner_inference_delta_review` (47/50): Review inferred triples from Jena/RDFS/OWL/rule-style reasoning with base graph hash, reasoner config, entailment regime, and inference delta.
- `kg.neo4j_graph_ingest_constraint_receipt` (48/50): Ingest node/edge records into a property graph with labels, relationship types, uniqueness constraints, batch manifest, and rejected-row receipts.
- `kg.neo4j_vector_graph_retrieval_fusion_receipt` (50/50): Fuse vector retrieval with graph-neighborhood expansion using index name, embedding model, Cypher query hash, neighborhood policy, and result receipts.
- `kg.graph_entity_neighborhood_context_pack` (49/50): Compress an entity-centered graph neighborhood into a token-bounded context pack with edge types, source handles, path lengths, and omission receipts.
- `kg.entity_resolution_blocking_candidate_pack` (50/50): Generate candidate match blocks for entity resolution with blocking keys, pair counts, reduction ratio, sampling, and explainable comparison plan.
- `kg.splink_match_probability_threshold_review` (50/50): Review probabilistic linkage outputs with match weights, probabilities, thresholds, clerical-review bands, clusters, and evaluation metrics.
- `kg.dedupe_training_label_active_learning_receipt` (48/50): Track active-learning label prompts, positive/negative examples, uncertain pairs, training settings, model hash, and reviewer decisions.
- `kg.recordlinkage_feature_compare_receipt` (48/50): Compute record-linkage comparison features with preprocessing, indexing, similarity algorithms, classification inputs, and evaluation receipts.
- `kg.openrefine_reconciliation_service_receipt` (49/50): Record reconciliation service endpoint, query fields, candidate IDs, scores, selected match, reviewer decision, and authority source.
- `kg.source_authority_precedence_policy_check` (50/50): Apply source-authority precedence rules across official, primary, secondary, stale, inferred, and user-provided claims with decision receipts.
- `kg.conflicting_claim_reconciliation_packet` (50/50): Package conflicting claims with source handles, authority tiers, timestamps, provenance, graph edges, and recommended resolution for review.
- `kg.entity_alias_merge_split_review` (50/50): Review entity alias, merge, and split decisions with identifiers, evidence pairs, negative examples, affected edges, and rollback receipts.
- `kg.lineage_openlineage_event_normalize` (50/50): Normalize OpenLineage run, job, dataset, input/output, facet, lifecycle, and error events into a graph-ready lineage receipt.
- `kg.datahub_metadata_aspect_sync_receipt` (49/50): Sync metadata aspects, entity URNs, keys, ownership, tags, glossary terms, relationships, and versioned aspect hashes into a receipt-backed graph.
- `kg.openmetadata_asset_quality_context_pack` (48/50): Build an asset-quality context pack from OpenMetadata-style entities, owners, lineage, tags, tests, freshness, usage, and governance fields.
- `kg.great_expectations_context_quality_gate` (49/50): Run or review expectation-suite validation for context datasets with batch identifier, expectation suite, validation result, and promotion decision.
- `kg.soda_quality_check_receipt` (48/50): Run Soda-style data checks or contracts with check YAML hash, metric results, failed rows policy, alert routing, and quality decision receipts.
- `kg.context_staleness_supersession_review` (50/50): Review stale, superseded, mutated, or conflicting graph/context snapshots with source timestamps, version links, authority tiers, and replacement decisions.

## Highest-Fit Candidates

- `kg.conflicting_claim_reconciliation_packet` - Conflicting Claim Reconciliation Packet
- `kg.context_staleness_supersession_review` - Context Staleness Supersession Review
- `kg.entity_alias_merge_split_review` - Entity Alias Merge Split Review
- `kg.entity_resolution_blocking_candidate_pack` - Entity Resolution Blocking Candidate Pack
- `kg.lineage_openlineage_event_normalize` - OpenLineage Event Normalize
- `kg.neo4j_vector_graph_retrieval_fusion_receipt` - Neo4j Vector Graph Retrieval Fusion Receipt
- `kg.prov_activity_entity_agent_lineage_pack` - PROV Activity Entity Agent Lineage Pack
- `kg.rdf_graph_named_graph_import_receipt` - RDF Graph Named Graph Import Receipt
- `kg.shacl_shape_validation_gate` - SHACL Shape Validation Gate
- `kg.source_authority_precedence_policy_check` - Source Authority Precedence Policy Check
- `kg.splink_match_probability_threshold_review` - Splink Match Probability Threshold Review
- `kg.datahub_metadata_aspect_sync_receipt` - DataHub Metadata Aspect Sync Receipt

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
