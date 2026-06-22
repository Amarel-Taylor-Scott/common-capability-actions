#!/usr/bin/env python3
"""Append Batch 47 research compute, HPC, notebooks, ML, and artifact provenance actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-10T00:40:10Z"
BATCH = 47
SLICE = "research compute, HPC, notebooks, bioinformatics, ML experiments, simulation, and artifact provenance workflows"
NEXT_SLICE = "AI governance, model risk, benchmark operations, eval harnesses, red-team review, and deployment approval workflows"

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
    ("jupyter.nbformat", "Jupyter Notebook Format", "https://nbformat.readthedocs.io/en/latest/format_description.html", "Project Jupyter", "Official nbformat context for notebook JSON, cells, metadata, outputs, attachments, execution counts, versions, and validation."),
    ("jupyter.server_rest_api", "Jupyter Server REST API", "https://jupyter-server.readthedocs.io/en/latest/developers/rest-api.html", "Project Jupyter", "Official Jupyter Server REST API context for kernels, sessions, contents, terminals, configurations, checkpoints, and runtime inventory."),
    ("papermill.execute", "Papermill Usage", "https://papermill.readthedocs.io/en/latest/usage-execute.html", "Papermill", "Official Papermill context for parameterized notebook execution, input/output notebooks, parameters, engines, request-save-on-cell-execute, and execution metadata."),
    ("mlflow.tracking", "MLflow Tracking", "https://mlflow.org/docs/latest/tracking.html", "MLflow", "Official MLflow tracking context for experiments, runs, parameters, metrics, tags, artifacts, model metadata, and tracking-server APIs."),
    ("kubeflow.pipelines", "Kubeflow Pipelines", "https://www.kubeflow.org/docs/components/pipelines/", "Kubeflow", "Official Kubeflow Pipelines context for components, tasks, pipelines, runs, metadata, artifacts, caching, and pipeline orchestration."),
    ("nextflow.docs", "Nextflow Documentation", "https://www.nextflow.io/docs/latest/index.html", "Nextflow", "Official Nextflow context for dataflow pipelines, processes, channels, executors, containers, configuration, reports, trace files, and workflow portability."),
    ("nfcore.docs", "nf-core Documentation", "https://nf-co.re/docs", "nf-core", "Official nf-core context for community Nextflow pipelines, pipeline releases, profiles, parameters, modules, linting, and reproducible bioinformatics workflows."),
    ("snakemake.docs", "Snakemake Documentation", "https://snakemake.readthedocs.io/en/stable/", "Snakemake", "Official Snakemake context for rule-based workflows, DAGs, inputs, outputs, resources, software deployment, reports, and provenance-friendly execution."),
    ("openwdl.docs", "OpenWDL", "https://openwdl.org/", "OpenWDL", "Official WDL context for workflow language specifications, tasks, workflows, inputs, outputs, commands, runtime attributes, and workflow portability."),
    ("slurm.docs", "Slurm Documentation", "https://slurm.schedmd.com/documentation.html", "SchedMD", "Official Slurm context for workload management, sbatch, srun, job states, accounting, dependencies, arrays, resources, partitions, and scheduling."),
    ("lmod.docs", "Lmod Documentation", "https://lmod.readthedocs.io/en/latest/", "Lmod", "Official Lmod context for environment modules, modulefiles, collections, spider cache, module paths, hidden modules, and reproducible HPC environments."),
    ("mpi.forum", "MPI Forum Documentation", "https://www.mpi-forum.org/docs/", "MPI Forum", "Official MPI Forum context for MPI standards, communicators, ranks, datatypes, collectives, process topology, and parallel-program portability."),
    ("dask.deploying", "Dask Deployment", "https://docs.dask.org/en/stable/deploying.html", "Dask", "Official Dask deployment context for schedulers, workers, clusters, adaptive scaling, distributed execution, and deployment environments."),
    ("ray.jobs", "Ray Jobs", "https://docs.ray.io/en/latest/cluster/running-applications/job-submission/index.html", "Ray", "Official Ray Jobs context for submitting applications to remote clusters, runtime environments, job status, logs, and dependency packaging."),
    ("pytorch.elastic_run", "PyTorch Elastic Run", "https://pytorch.org/docs/stable/elastic/run.html", "PyTorch", "Official torchrun / elastic launch context for distributed PyTorch training, rendezvous, nodes, ranks, processes per node, and failure handling."),
    ("tensorflow.distributed_training", "TensorFlow Distributed Training", "https://www.tensorflow.org/guide/distributed_training", "TensorFlow", "Official TensorFlow distributed training context for strategies, workers, parameter servers, GPUs, collectives, and training-scale decisions."),
    ("openlineage.object_model", "OpenLineage Object Model", "https://openlineage.io/docs/spec/object-model/", "OpenLineage", "Official OpenLineage object model context for jobs, runs, datasets, facets, events, namespaces, producers, and data-lineage observability."),
    ("w3c.prov_overview", "W3C PROV Overview", "https://www.w3.org/TR/prov-overview/", "World Wide Web Consortium", "Official W3C PROV context for entities, activities, agents, derivations, attributions, associations, bundles, and provenance interchange."),
    ("oci.image_spec", "OCI Image Specification", "https://github.com/opencontainers/image-spec/blob/main/spec.md", "Open Container Initiative", "Official OCI image-spec context for image manifests, descriptors, config, layers, media types, digests, annotations, and reproducible image references."),
    ("rocrate.specification", "RO-Crate Specification", "https://www.researchobject.org/ro-crate/1.1/", "RO-Crate", "Official RO-Crate context for packaging research objects, metadata JSON-LD, datasets, workflows, provenance, files, people, organizations, and contextual entities."),
    ("bioconda.usage", "Bioconda Documentation", "https://bioconda.github.io/", "Bioconda", "Official Bioconda context for bioinformatics package channels, recipes, conda environments, package builds, and reproducible software environments."),
    ("citation_file_format", "Citation File Format", "https://citation-file-format.github.io/", "Citation File Format", "Official CFF context for human and machine readable software/data citation metadata, CITATION.cff files, authors, ORCID, DOI identifiers, release dates, and archive integration."),
    ("cyclonedx.json_schema", "CycloneDX JSON Schema", "https://cyclonedx.org/docs/1.6/json/", "CycloneDX", "Official CycloneDX JSON context for software bill of materials, components, dependencies, services, vulnerabilities, metadata, licenses, and tool evidence."),
    ("kubernetes.jobs", "Kubernetes Jobs", "https://kubernetes.io/docs/concepts/workloads/controllers/job/", "Kubernetes", "Official Kubernetes Job context for batch workloads, completions, parallelism, pods, retries, backoff limits, indexes, and controller behavior."),
    ("dvc.experiments", "DVC Experiment Management", "https://dvc.org/doc/user-guide/experiment-management", "DVC", "Official DVC experiment-management context for experiment tracking, parameters, metrics, plots, data dependencies, Git integration, queues, and reproducibility."),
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
        "runtime_classes": list(spec.get("runtimes", ["local_function", "queue_worker", "k8s_job", "human_review"])),
        "agent_interfaces": list(spec.get("interfaces", ["MCP tool", "HTTP API", "CLI", "dashboard action"])),
        "deterministic_first_path": str(spec.get("det", "collect_read_only_research_compute_artifact_evidence_and_emit_receipt")),
        "fallback_path": str(spec.get("fallback", "route_compute_runtime_experiment_or_artifact_promotion_to_human_review")),
        "success_criteria": list(spec.get("success", ["source_handles_recorded", "runtime_or_artifact_scope_recorded", "policy_decision_recorded"])),
        "idempotency_strategy": str(spec.get("idem", "tenant + notebook_job_workflow_run_or_artifact_ref + action_scope_hash + source_hash + policy_version")),
        "retry_strategy": str(spec.get("retry", "retry_read_only_refresh_or_draft_action_with_same_source_hash_and_idempotency_key")),
        "dlq_strategy": str(spec.get("dlq", "dead_letter_research_compute_artifact_action_after_retry_budget")),
        "security_policy": {
            "secrets_required": bool(spec.get("secrets", True)),
            "forbidden": list(spec.get("forbidden", ["execute_untrusted_code_or_workflow", "promote_artifact_without_lineage", "submit_compute_job_without_resource_and_policy_receipts"])),
        },
        "receipt_fields": list(spec.get("receipts", ["source_hash", "runtime_or_artifact_ref", "scope_hash", "policy_ref", "decision"])),
        "openhubs": list(spec.get("hubs", ["OpenReceiptHub", "OpenVerificationHub", "OpenHarnessHub", "OpenReviewHub"])),
        "scores": score(int(spec.get("score", 48))),
        "teleon_fit_score": int(spec.get("score", 48)),
        "source_urls": src(*spec["sources"]),
        "integration_status": "candidate_adapter",
        "notes": str(spec.get("notes", "")),
    }


SPECS = [
    {"id": "notebooks.ipynb_schema_metadata_validate", "name": "IPYNB Schema Metadata Validate", "cat": "data_validation", "score": 49, "sources": ["jupyter.nbformat"], "one": "Validate notebook format, cells, metadata, outputs, attachments, execution counts, kernel/language info, trusted state, and nbformat version before publication or execution.", "problem": "Agents need notebook-structure receipts before treating notebooks as runnable, publishable, or reproducible artifacts.", "receipts": ["notebook_ref", "nbformat_version", "cell_count", "output_count", "validation_status"], "forbidden": ["execute_or_publish_malformed_notebook", "trust_outputs_without_metadata_review", "drop_execution_count_or_kernel_context"], "secrets": False},
    {"id": "notebooks.jupyter_server_session_inventory_packet", "name": "Jupyter Server Session Inventory Packet", "cat": "agent_sandbox_environment", "score": 48, "sources": ["jupyter.server_rest_api"], "one": "Inventory Jupyter server sessions, kernels, contents, terminals, checkpoints, paths, model types, kernel names, and runtime freshness before agent interaction.", "problem": "Agents need live notebook/runtime receipts before opening, executing, or modifying notebook sessions.", "receipts": ["server_ref", "session_count", "kernel_count", "content_ref", "decision"], "forbidden": ["attach_to_unapproved_kernel", "modify_notebook_without_content_checkpoint", "expose_token_or_server_secret"]},
    {"id": "notebooks.parameterized_execution_gate", "name": "Parameterized Notebook Execution Gate", "cat": "workflow_orchestration", "score": 49, "sources": ["papermill.execute", "jupyter.nbformat"], "one": "Gate parameterized notebook execution by input notebook, output notebook, parameters, engine, kernel, execution timeout, per-cell save policy, and output receipt.", "problem": "Agents need parameter and output receipts before using notebooks as automated compute jobs.", "receipts": ["input_notebook_ref", "output_notebook_ref", "parameter_hash", "kernel_name", "decision"], "forbidden": ["execute_notebook_with_unreviewed_parameters", "overwrite_source_notebook_without_output_target", "hide_failed_cell_or_exception"]},
    {"id": "notebooks.output_clear_publish_packet", "name": "Notebook Output Clear Publish Packet", "cat": "security_compliance", "score": 48, "sources": ["jupyter.nbformat", "citation_file_format"], "one": "Prepare notebook publication packets with cleared or retained outputs, metadata, citations, environment hints, rendered artifacts, sensitive-output scan, and reviewer decision.", "problem": "Agents need leakage and citation receipts before publishing research notebooks.", "receipts": ["notebook_ref", "output_policy", "sensitive_output_count", "citation_status", "decision"], "forbidden": ["publish_secret_or_private_data_in_outputs", "strip_outputs_needed_for_reproducibility_without_marker", "omit_software_or_dataset_citation"], "secrets": False},
    {"id": "hpc.slurm_job_submission_receipt", "name": "Slurm Job Submission Receipt", "cat": "workflow_orchestration", "score": 50, "sources": ["slurm.docs"], "one": "Record Slurm job submissions with partition, account, nodes, tasks, CPUs, memory, GPUs, time limit, dependencies, arrays, environment, submit script hash, job ID, and state.", "problem": "Agents need HPC job receipts before submitting, monitoring, or retrying batch compute.", "receipts": ["job_id", "partition", "resource_request_hash", "dependency_status", "state"], "forbidden": ["submit_unbounded_hpc_job_without_account_and_time_limit", "cancel_or_modify_job_without_owner_review", "hide_failed_exit_state"]},
    {"id": "hpc.module_environment_snapshot_packet", "name": "Module Environment Snapshot Packet", "cat": "agent_sandbox_environment", "score": 48, "sources": ["lmod.docs", "slurm.docs"], "one": "Snapshot HPC module environments by module path, loaded modules, versions, collections, hidden/spider results, environment variables, compiler/MPI stack, and job association.", "problem": "Agents need environment receipts before rerunning, debugging, or publishing HPC results.", "receipts": ["environment_ref", "loaded_module_count", "collection_ref", "compiler_stack", "snapshot_hash"], "forbidden": ["rerun_hpc_result_without_module_snapshot", "mix_incompatible_compiler_or_mpi_stack", "log_secrets_from_environment"]},
    {"id": "hpc.mpi_rank_topology_packet", "name": "MPI Rank Topology Packet", "cat": "benchmark_eval_harness", "score": 47, "sources": ["mpi.forum", "slurm.docs"], "one": "Prepare MPI run packets with communicator size, rank topology, nodes, process mapping, collectives, datatypes, launch command, resource allocation, and portability notes.", "problem": "Agents need MPI topology receipts before diagnosing parallel runs or comparing benchmark results.", "receipts": ["run_ref", "rank_count", "node_count", "mapping_hash", "decision"], "forbidden": ["compare_mpi_benchmarks_without_rank_mapping", "hide_nonportable_launcher_or_binding", "ignore_failed_rank_or_collective_error"], "secrets": False},
    {"id": "hpc.dask_cluster_resource_packet", "name": "Dask Cluster Resource Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["dask.deploying"], "one": "Record Dask scheduler and worker topology, adaptive settings, deployment mode, task graph summary, memory limits, dashboard URL policy, worker logs, and scale decisions.", "problem": "Agents need distributed Python compute receipts before routing dataframes, arrays, or task graphs to a cluster.", "receipts": ["cluster_ref", "scheduler_ref", "worker_count", "memory_limit", "decision"], "forbidden": ["submit_sensitive_workload_to_unapproved_cluster", "expose_dashboard_or_logs_without_policy", "scale_without_budget_or_resource_gate"]},
    {"id": "hpc.ray_job_submission_packet", "name": "Ray Job Submission Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["ray.jobs"], "one": "Prepare Ray job packets with entrypoint, runtime environment, package URI, cluster address, job ID, status, logs, dependencies, resource hints, and retry boundaries.", "problem": "Agents need remote-cluster receipts before submitting distributed Python applications.", "receipts": ["job_ref", "entrypoint_hash", "runtime_env_hash", "status", "decision"], "forbidden": ["submit_ray_job_with_unreviewed_runtime_env", "package_secrets_into_working_dir", "ignore_failed_or_stopped_job_status"]},
    {"id": "workflow.nextflow_pipeline_launch_manifest_gate", "name": "Nextflow Pipeline Launch Manifest Gate", "cat": "workflow_orchestration", "score": 49, "sources": ["nextflow.docs", "oci.image_spec"], "one": "Gate Nextflow launches by pipeline revision, config, profiles, parameters, executor, containers, work directory, resume state, reports, trace files, and output policy.", "problem": "Agents need launch-manifest receipts before running or rerunning portable research pipelines.", "receipts": ["pipeline_ref", "revision", "profile_set", "parameter_hash", "decision"], "forbidden": ["launch_pipeline_without_revision_and_parameters", "resume_from_untrusted_workdir", "use_floating_container_tag_without_digest_review"]},
    {"id": "workflow.snakemake_dag_rule_provenance_packet", "name": "Snakemake DAG Rule Provenance Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["snakemake.docs", "oci.image_spec"], "one": "Prepare Snakemake DAG receipts with rules, inputs, outputs, wildcards, resources, environments, containers, reports, benchmark files, and incomplete or protected output state.", "problem": "Agents need rule-level provenance before rerunning or publishing workflow outputs.", "receipts": ["workflow_ref", "rule_count", "dag_hash", "environment_count", "decision"], "forbidden": ["publish_workflow_output_without_dag_and_rule_receipts", "overwrite_protected_outputs", "ignore_incomplete_or_stale_files"], "secrets": False},
    {"id": "workflow.openwdl_task_input_contract_packet", "name": "OpenWDL Task Input Contract Packet", "cat": "data_validation", "score": 48, "sources": ["openwdl.docs", "oci.image_spec"], "one": "Validate WDL task and workflow contracts by inputs, outputs, command blocks, runtime attributes, optional/default values, containers, scatters, calls, and engine portability notes.", "problem": "Agents need task-contract receipts before translating, running, or benchmarking WDL workflows.", "receipts": ["workflow_ref", "task_count", "input_contract_hash", "runtime_attr_count", "decision"], "forbidden": ["run_wdl_without_input_contract_review", "drop_optional_default_or_runtime_attributes", "translate_workflow_without_semantic_diff"]},
    {"id": "workflow.kubeflow_pipeline_component_spec_gate", "name": "Kubeflow Pipeline Component Spec Gate", "cat": "workflow_orchestration", "score": 49, "sources": ["kubeflow.pipelines", "kubernetes.jobs", "oci.image_spec"], "one": "Gate Kubeflow pipeline components by inputs, outputs, container image, command, args, artifact metadata, caching, task graph, run config, and namespace policy.", "problem": "Agents need component-level receipts before deploying ML or data workflows onto Kubernetes-backed pipelines.", "receipts": ["pipeline_ref", "component_count", "image_digest_status", "artifact_schema_hash", "decision"], "forbidden": ["run_component_with_floating_or_untrusted_image", "ignore_namespace_or_service_account_policy", "cache_sensitive_artifact_without_review"]},
    {"id": "bioinformatics.nfcore_pipeline_release_packet", "name": "nf-core Pipeline Release Packet", "cat": "context_verification", "score": 48, "sources": ["nfcore.docs", "nextflow.docs", "bioconda.usage"], "one": "Prepare nf-core pipeline release packets with pipeline version, schema, profiles, test data, modules, containers, conda environments, parameters, lint status, and changelog evidence.", "problem": "Agents need community-pipeline release receipts before recommending or running bioinformatics workflows.", "receipts": ["pipeline_name", "pipeline_version", "schema_status", "test_profile_status", "decision"], "forbidden": ["run_unknown_pipeline_revision_without_release_receipt", "ignore_schema_or_test_profile", "mix_incompatible_module_or_container_versions"], "secrets": False},
    {"id": "bioinformatics.bioconda_environment_lock_packet", "name": "Bioconda Environment Lock Packet", "cat": "agent_sandbox_environment", "score": 48, "sources": ["bioconda.usage", "snakemake.docs", "nextflow.docs"], "one": "Record bioinformatics conda environment packets with channels, packages, versions, platform, solver output, recipe provenance, workflow binding, and lock/recreate status.", "problem": "Agents need environment receipts before reproducing or sharing bioinformatics analyses.", "receipts": ["environment_ref", "package_count", "channel_set", "platform", "decision"], "forbidden": ["rerun_analysis_without_environment_versions", "mix_channels_without_priority_marker", "install_unreviewed_package_in_production_analysis"], "secrets": False},
    {"id": "ml.mlflow_experiment_run_receipt", "name": "MLflow Experiment Run Receipt", "cat": "agent_memory_state", "score": 49, "sources": ["mlflow.tracking", "dvc.experiments", "openlineage.object_model"], "one": "Record ML experiment runs with experiment ID, run ID, parameters, metrics, tags, artifacts, source version, dataset refs, model refs, status, and lineage events.", "problem": "Agents need experiment receipts before comparing, selecting, or promoting model runs.", "receipts": ["experiment_ref", "run_ref", "metric_hash", "artifact_count", "decision"], "forbidden": ["promote_model_from_untracked_or_failed_run", "compare_metrics_without_dataset_and_parameter_context", "log_secrets_as_params_or_tags"]},
    {"id": "ml.distributed_training_strategy_packet", "name": "Distributed Training Strategy Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["tensorflow.distributed_training", "pytorch.elastic_run", "kubernetes.jobs"], "one": "Prepare distributed-training strategy packets with framework, workers, GPUs, rendezvous, strategy, data sharding, checkpoint policy, failure/restart behavior, and resource budget.", "problem": "Agents need distributed-training receipts before scaling model training across nodes or workers.", "receipts": ["training_ref", "framework", "worker_count", "checkpoint_policy", "decision"], "forbidden": ["scale_training_without_budget_and_checkpoint_policy", "compare_runs_with_different_sharding_without_marker", "submit_unbounded_gpu_job"]},
    {"id": "ml.pytorch_elastic_launch_packet", "name": "PyTorch Elastic Launch Packet", "cat": "workflow_orchestration", "score": 48, "sources": ["pytorch.elastic_run", "slurm.docs", "kubernetes.jobs"], "one": "Record torchrun launches with nnodes, nproc-per-node, rendezvous backend/endpoint/id, rank settings, training script, elastic restart budget, logs, and checkpoint link.", "problem": "Agents need PyTorch distributed-launch receipts before submitting or retrying elastic training.", "receipts": ["launch_ref", "nnodes", "nproc_per_node", "rdzv_hash", "decision"], "forbidden": ["launch_elastic_training_without_checkpoint_and_restart_policy", "expose_rendezvous_endpoint_secret", "ignore_rank_failure_or_partial_progress"]},
    {"id": "ml.tensorflow_distributed_strategy_packet", "name": "TensorFlow Distributed Strategy Packet", "cat": "workflow_orchestration", "score": 47, "sources": ["tensorflow.distributed_training", "kubernetes.jobs"], "one": "Record TensorFlow distributed strategy choices, workers, parameter servers, GPUs, collective settings, input pipeline, checkpoints, cluster resolver, and training state.", "problem": "Agents need TensorFlow training receipts before moving from local to distributed runs.", "receipts": ["training_ref", "strategy_name", "worker_count", "checkpoint_ref", "decision"], "forbidden": ["switch_strategy_without_input_pipeline_and_checkpoint_review", "compare_metrics_across_incompatible_strategy_changes", "submit_gpu_job_without_resource_gate"]},
    {"id": "simulation.parameter_sweep_reproducibility_packet", "name": "Parameter Sweep Reproducibility Packet", "cat": "benchmark_eval_harness", "score": 49, "sources": ["slurm.docs", "ray.jobs", "dvc.experiments", "w3c.prov_overview"], "one": "Prepare simulation sweep packets with parameter grid, seeds, scheduler, resource limits, run IDs, artifacts, metrics, provenance, failed combinations, and resume policy.", "problem": "Agents need sweep receipts before claiming simulation coverage or selecting best outputs.", "receipts": ["sweep_ref", "parameter_grid_hash", "seed_set_hash", "run_count", "decision"], "forbidden": ["claim_sweep_complete_with_missing_failed_or_skipped_runs", "omit_random_seed_or_parameter_hash", "select_best_result_without_metric_context"], "secrets": False},
    {"id": "artifacts.openlineage_run_event_packet", "name": "OpenLineage Run Event Packet", "cat": "data_validation", "score": 49, "sources": ["openlineage.object_model", "w3c.prov_overview"], "one": "Validate lineage events by run, job, dataset, namespace, producer, schema, input/output facets, lifecycle event type, timestamps, and source-system mapping.", "problem": "Agents need interoperable lineage receipts before trusting workflow, dataset, or artifact provenance.", "receipts": ["run_ref", "job_ref", "input_dataset_count", "output_dataset_count", "decision"], "forbidden": ["emit_lineage_event_without_namespace_or_producer", "hide_dataset_schema_or_version_change", "treat_lineage_as_trust_without_policy"]},
    {"id": "artifacts.w3c_prov_bundle_packet", "name": "W3C PROV Bundle Packet", "cat": "context_verification", "score": 48, "sources": ["w3c.prov_overview", "rocrate.specification"], "one": "Prepare provenance bundles with entities, activities, agents, derivations, associations, attributions, generations, invalidations, collections, and bundle identifiers.", "problem": "Agents need portable provenance receipts before combining evidence from notebooks, workflows, datasets, and artifacts.", "receipts": ["bundle_ref", "entity_count", "activity_count", "agent_count", "decision"], "forbidden": ["merge_artifacts_without_entity_activity_agent_context", "invent_provenance_relation", "drop_generation_or_invalidation_timestamps"], "secrets": False},
    {"id": "artifacts.oci_image_digest_runtime_gate", "name": "OCI Image Digest Runtime Gate", "cat": "security_compliance", "score": 49, "sources": ["oci.image_spec", "kubernetes.jobs", "kubeflow.pipelines"], "one": "Gate compute runtimes by OCI image digest, manifest, config, layers, annotations, platform, media type, signature/SBOM links, and runtime binding.", "problem": "Agents need immutable image receipts before running research workloads on Kubernetes, HPC, or pipeline systems.", "receipts": ["image_ref", "digest", "platform", "sbom_status", "decision"], "forbidden": ["run_floating_latest_tag_without_digest_review", "ignore_platform_or_layer_mismatch", "promote_unscanned_runtime_image"]},
    {"id": "artifacts.research_sbom_cyclonedx_packet", "name": "Research SBOM CycloneDX Packet", "cat": "security_compliance", "score": 48, "sources": ["cyclonedx.json_schema", "oci.image_spec", "citation_file_format"], "one": "Prepare research software SBOM packets with components, dependencies, services, metadata, licenses, hashes, vulnerabilities, tool evidence, runtime image refs, and citation links.", "problem": "Agents need software supply-chain receipts before publishing or deploying research artifacts.", "receipts": ["artifact_ref", "component_count", "dependency_count", "license_status", "decision"], "forbidden": ["publish_research_software_without_dependency_or_license_receipts", "hide_known_vulnerability_context", "claim_reproducibility_without_runtime_evidence"]},
    {"id": "compute.notebook_to_batch_runtime_promotion_gate", "name": "Notebook To Batch Runtime Promotion Gate", "cat": "human_approval_review", "score": 50, "sources": ["jupyter.nbformat", "papermill.execute", "slurm.docs", "kubernetes.jobs", "openlineage.object_model"], "one": "Gate promotion of notebook logic into batch/HPC/Kubernetes jobs by parameters, side effects, dependencies, runtime image, resource budget, lineage, tests, rollback, and owner approval.", "problem": "Agents need promotion gates before converting exploratory notebooks into recurring compute capabilities.", "receipts": ["notebook_ref", "target_runtime", "parameter_contract_hash", "resource_budget", "decision"], "forbidden": ["promote_exploratory_code_without_tests_and_owner_approval", "run_batch_job_with_unbounded_side_effects", "drop_lineage_or_rollback_plan"]},
]

ACTIONS = [make_action(spec) for spec in SPECS]

QUARANTINE = [
    {"item": "untrusted notebook, workflow, container image, or runtime environment executed as a recurring compute job without source review, dependency receipts, resource budget, sandbox boundary, and owner approval", "url": URLS["jupyter.nbformat"], "reason": "Research compute artifacts can execute arbitrary code and consume shared resources.", "risk": "unsafe", "safe_alternative": "Use notebook validation, parameterized execution gates, OCI digest gates, and notebook-to-batch promotion gates."},
    {"item": "HPC, GPU, Ray, Dask, Slurm, or Kubernetes job submitted without account, quota, resource limits, checkpoint/retry policy, runtime image/environment evidence, and cost or scheduler boundary", "url": URLS["slurm.docs"], "reason": "Distributed jobs can exhaust expensive shared compute and obscure failed or partial results.", "risk": "destructive", "safe_alternative": "Use Slurm, Ray, Dask, distributed training, and runtime promotion receipts with human review."},
    {"item": "ML experiment result, benchmark, simulation sweep, or bioinformatics pipeline output promoted without dataset, parameters, random seeds, environment, lineage, artifact, and metric receipts", "url": URLS["mlflow.tracking"], "reason": "Compute results are not comparable or reproducible without full run context.", "risk": "unsafe", "safe_alternative": "Use MLflow run receipts, DVC experiment receipts, simulation sweep packets, workflow DAG receipts, and OpenLineage events."},
    {"item": "Bioinformatics pipeline, conda environment, module stack, or workflow runtime changed silently between runs without version, digest, channel, profile, or module-stack receipts", "url": URLS["bioconda.usage"], "reason": "Small environment changes can alter scientific outputs and invalidate reproducibility claims.", "risk": "unsafe", "safe_alternative": "Use nf-core release packets, Bioconda environment packets, module snapshots, and OCI digest gates."},
    {"item": "Provenance, SBOM, citation, lineage, or package metadata invented or backfilled after execution without source artifact handles, timestamps, tool evidence, and reviewer decision", "url": URLS["w3c.prov_overview"], "reason": "Artifact provenance is evidence, not decoration; invented provenance breaks trust chains.", "risk": "unsafe", "safe_alternative": "Use W3C PROV bundles, OpenLineage packets, CycloneDX SBOM packets, CFF validation, and immutable artifact receipts."},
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
    marker = "## Batch 47 - Research compute, HPC, notebooks, bioinformatics, ML experiments, simulation, and artifact provenance workflows"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(text.rstrip() + f"\n\n{marker}\n\nOfficial sources used for notebook formats and sessions, parameterized notebooks, ML experiments, Kubeflow pipelines, Nextflow/nf-core/Snakemake/WDL workflows, Slurm, Lmod, MPI, Dask, Ray, PyTorch/TensorFlow distributed training, OpenLineage, W3C PROV, OCI image digests, Bioconda environments, CycloneDX SBOMs, Kubernetes Jobs, and DVC experiment workflows.\n\n{rows}\n")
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
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["parameterized notebook execution workflow", "HPC batch job submission workflow", "distributed ML training workflow", "bioinformatics pipeline provenance workflow", "artifact lineage and SBOM workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["notebook metadata validation endpoint", "workflow manifest validation endpoint", "ML experiment receipt endpoint", "artifact lineage receipt endpoint", "SBOM validation endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["notebook to Kubernetes Job worker", "Kubeflow component validation worker", "distributed training launcher worker", "workflow provenance worker", "container digest gate worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["notebook reproducibility reviewer", "HPC job receipt summarizer", "workflow provenance explainer", "ML run comparison reviewer", "container runtime risk summarizer"])
    append_patterns(ROOT / "catalog" / "mcp-patterns.json", "common-capability-actions.mcp_patterns.v1", "patterns", ["notebook receipt MCP tool", "HPC scheduler receipt MCP tool", "workflow manifest MCP tool", "ML experiment lineage MCP tool", "artifact provenance MCP tool"])
    write_json(ROOT / "catalog" / "research-compute-hpc-ml-artifacts-patterns.json", {"schema": "common-capability-actions.research_compute_hpc_ml_artifacts_patterns.v1", "patterns": patterns, "updated_at": NOW})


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
    (ROOT / "reports" / "research-compute-hpc-ml-artifacts-worker-actions.md").write_text(f"""# Research Compute, HPC, Notebooks, Bioinformatics, ML Experiments, Simulation, And Artifact Provenance Worker Actions

Batch completed: `{NOW}`

This slice adds notebook validation and session inventory, parameterized
execution gates, notebook publication packets, Slurm/Lmod/MPI/Dask/Ray HPC
packets, Nextflow/Snakemake/WDL/Kubeflow workflow gates, nf-core and Bioconda
bioinformatics packets, MLflow/DVC experiment receipts, distributed PyTorch and
TensorFlow training packets, simulation sweep receipts, OpenLineage and W3C PROV
packets, OCI image digest gates, CycloneDX SBOM packets, and notebook-to-batch
promotion gates.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Notebook-to-production transitions need parameter contracts, runtime images,
  dependency/environment receipts, resource budgets, tests, lineage, and owner
  approval.
- HPC and distributed compute jobs need scheduler, account, quota, resource,
  checkpoint, retry, environment, and failure-state receipts before agents
  submit or retry them.
- ML and simulation results need dataset, parameter, random seed, metric,
  artifact, lineage, and environment receipts before comparison or promotion.
- Provenance artifacts such as OpenLineage events, W3C PROV bundles, OCI image
  digests, CycloneDX SBOMs, and CFF metadata are core capability evidence, not
  optional metadata.

## Honest Gaps

- No package was installed and no Jupyter, Papermill, MLflow, Kubeflow,
  Nextflow, nf-core, Snakemake, WDL engine, Slurm, Lmod, MPI, Dask, Ray,
  PyTorch, TensorFlow, OpenLineage backend, OCI registry, Bioconda, DVC,
  Kubernetes, cloud resource, paid API, secret, browser, container, GPU, or
  production compute system was executed or called by this batch.
- Public official docs were used as source context for candidate capability
  design, not as proof that any local compute, HPC, ML, notebook, or workflow
  integration is configured or healthy.
""")


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_use_case_page() -> None:
    path = ROOT / "use-cases" / "research-compute-hpc-ml-artifacts.md"
    marker = "## Batch 47 Expansion"
    text = path.read_text() if path.exists() else "# Research Compute / HPC / ML / Artifact Provenance Use Cases\n"
    if marker not in text:
        action_ids = "\n".join(f"- `{action['action_id']}`" for action in ACTIONS)
        path.write_text(text.rstrip() + f"""

{marker}

High-fit CapabilityAction families:

- Notebook automation: schema validation, live session inventory,
  parameterized execution, output-clearing/publishing, and notebook-to-batch
  promotion gates.
- HPC and distributed compute: Slurm, Lmod, MPI, Dask, Ray, PyTorch,
  TensorFlow, Kubernetes Jobs, resource budgets, checkpoints, retries, and
  environment snapshots.
- Research workflows and bioinformatics: Nextflow, nf-core, Snakemake, WDL,
  Kubeflow, Bioconda, DAGs, pipeline revisions, profiles, parameters,
  containers, and workflow reports.
- Experiment and artifact provenance: MLflow/DVC runs, OpenLineage events,
  W3C PROV bundles, OCI image digests, CycloneDX SBOMs, CFF citations, and
  simulation sweep receipts.

Representative Batch 47 action IDs:

{action_ids}

Primary Batch 47 report:

```text
/home/username/code_projects/common-capability-actions/reports/research-compute-hpc-ml-artifacts-worker-actions.md
```
""")


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(f"""# Executive Summary

Current status: forty-seven bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 47 added research compute, HPC, notebook, bioinformatics, ML experiment,
simulation, and artifact provenance workflow actions. High-fit additions
include notebook schema validation, Jupyter session inventory, parameterized
notebook execution gates, notebook publication packets, Slurm job receipts,
module environment snapshots, MPI topology packets, Dask and Ray cluster/job
packets, Nextflow/Snakemake/WDL/Kubeflow workflow gates, nf-core release and
Bioconda environment packets, MLflow/DVC experiment receipts, PyTorch and
TensorFlow distributed training packets, simulation sweep reproducibility
packets, OpenLineage events, W3C PROV bundles, OCI image digest gates,
CycloneDX research SBOM packets, and notebook-to-batch promotion gates.

Strategic finding:

Teleon should treat research compute as governed artifact promotion. Stable
CapabilityTasks need reproducible runtime contracts, resource budgets,
environment evidence, scheduler receipts, lineage events, SBOM/citation
metadata, random seeds, metrics, checkpoints, and human approval before
exploratory notebooks or one-off scripts become recurring jobs.

No packages were installed. No Jupyter, Papermill, MLflow, Kubeflow, Nextflow,
nf-core, Snakemake, WDL engine, Slurm, Lmod, MPI, Dask, Ray, PyTorch,
TensorFlow, OpenLineage backend, OCI registry, Bioconda, DVC, Kubernetes, cloud
resource, paid API, secret, browser, container, GPU, or production compute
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
        "Jupyter, Papermill, and notebook formats for notebook automation and notebook-to-batch promotion workflows",
        "Slurm, Lmod, MPI, Dask, Ray, Kubernetes Jobs, PyTorch, and TensorFlow for HPC and distributed compute workflows",
        "Nextflow, nf-core, Snakemake, OpenWDL, Kubeflow, and Bioconda for research workflow and bioinformatics runtime workflows",
        "MLflow, DVC, OpenLineage, W3C PROV, OCI image spec, CycloneDX, and CFF for experiment and artifact provenance workflows",
    ]
    state["batch_47"] = {"slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": "reports/research-compute-hpc-ml-artifacts-worker-actions.md", "source_focus": focus}
    state["last_batch"] = {"batch": BATCH, "completed_at": NOW, "slice": SLICE, "new_actions": len(ACTIONS), "new_quarantine_items": len(QUARANTINE), "primary_report": state["batch_47"]["primary_report"], "source_focus": focus}
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 47 - Research compute, HPC, notebooks, bioinformatics, ML experiments, simulation, and artifact provenance workflows"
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
- Added `catalog/research-compute-hpc-ml-artifacts-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/research-compute-hpc-ml-artifacts-worker-actions.md`.
- Added `use-cases/research-compute-hpc-ml-artifacts.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Notebook-to-production workflows need parameter, dependency, runtime, output,
  lineage, test, rollback, and owner-approval receipts.
- HPC and distributed compute jobs need account, quota, resource, checkpoint,
  retry, environment, and failure-state receipts.
- ML and simulation comparisons need dataset, parameter, seed, metric,
  artifact, lineage, and environment receipts.
- Artifact provenance should be represented through interoperable receipts such
  as OpenLineage, W3C PROV, OCI digests, CycloneDX SBOMs, and CFF metadata.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No Jupyter, Papermill, MLflow, Kubeflow, Nextflow, nf-core, Snakemake, WDL
  engine, Slurm, Lmod, MPI, Dask, Ray, PyTorch, TensorFlow, OpenLineage
  backend, OCI registry, Bioconda, DVC, Kubernetes, cloud resource, paid API,
  secret, browser, container, GPU, or production compute system was called.

Next research slice: {NEXT_SLICE}.
""")

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 47" not in status_text:
        status_path.write_text(status_text.rstrip() + f"""

## Batch 47

Completed research compute, HPC, notebooks, bioinformatics, ML experiments,
simulation, and artifact provenance workflow research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/research-compute-hpc-ml-artifacts-worker-actions.md
```

New high-fit research compute candidates:

- `notebooks.parameterized_execution_gate`
- `hpc.slurm_job_submission_receipt`
- `workflow.nextflow_pipeline_launch_manifest_gate`
- `workflow.kubeflow_pipeline_component_spec_gate`
- `ml.mlflow_experiment_run_receipt`
- `simulation.parameter_sweep_reproducibility_packet`
- `artifacts.openlineage_run_event_packet`
- `artifacts.oci_image_digest_runtime_gate`
- `artifacts.research_sbom_cyclonedx_packet`
- `compute.notebook_to_batch_runtime_promotion_gate`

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
