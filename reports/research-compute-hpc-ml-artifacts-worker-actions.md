# Research Compute, HPC, Notebooks, Bioinformatics, ML Experiments, Simulation, And Artifact Provenance Worker Actions

Batch completed: `2026-06-10T00:40:10Z`

This slice adds notebook validation and session inventory, parameterized
execution gates, notebook publication packets, Slurm/Lmod/MPI/Dask/Ray HPC
packets, Nextflow/Snakemake/WDL/Kubeflow workflow gates, nf-core and Bioconda
bioinformatics packets, MLflow/DVC experiment receipts, distributed PyTorch and
TensorFlow training packets, simulation sweep receipts, OpenLineage and W3C PROV
packets, OCI image digest gates, CycloneDX SBOM packets, and notebook-to-batch
promotion gates.

## Sources

- Jupyter Notebook Format: https://nbformat.readthedocs.io/en/latest/format_description.html
- Jupyter Server REST API: https://jupyter-server.readthedocs.io/en/latest/developers/rest-api.html
- Papermill Usage: https://papermill.readthedocs.io/en/latest/usage-execute.html
- MLflow Tracking: https://mlflow.org/docs/latest/tracking.html
- Kubeflow Pipelines: https://www.kubeflow.org/docs/components/pipelines/
- Nextflow Documentation: https://www.nextflow.io/docs/latest/index.html
- nf-core Documentation: https://nf-co.re/docs
- Snakemake Documentation: https://snakemake.readthedocs.io/en/stable/
- OpenWDL: https://openwdl.org/
- Slurm Documentation: https://slurm.schedmd.com/documentation.html
- Lmod Documentation: https://lmod.readthedocs.io/en/latest/
- MPI Forum Documentation: https://www.mpi-forum.org/docs/
- Dask Deployment: https://docs.dask.org/en/stable/deploying.html
- Ray Jobs: https://docs.ray.io/en/latest/cluster/running-applications/job-submission/index.html
- PyTorch Elastic Run: https://pytorch.org/docs/stable/elastic/run.html
- TensorFlow Distributed Training: https://www.tensorflow.org/guide/distributed_training
- OpenLineage Object Model: https://openlineage.io/docs/spec/object-model/
- W3C PROV Overview: https://www.w3.org/TR/prov-overview/
- OCI Image Specification: https://github.com/opencontainers/image-spec/blob/main/spec.md
- RO-Crate Specification: https://www.researchobject.org/ro-crate/1.1/
- Bioconda Documentation: https://bioconda.github.io/
- Citation File Format: https://citation-file-format.github.io/
- CycloneDX JSON Schema: https://cyclonedx.org/docs/1.6/json/
- Kubernetes Jobs: https://kubernetes.io/docs/concepts/workloads/controllers/job/
- DVC Experiment Management: https://dvc.org/doc/user-guide/experiment-management

## New Actions

- `notebooks.ipynb_schema_metadata_validate` (49/50): Validate notebook format, cells, metadata, outputs, attachments, execution counts, kernel/language info, trusted state, and nbformat version before publication or execution.
- `notebooks.jupyter_server_session_inventory_packet` (48/50): Inventory Jupyter server sessions, kernels, contents, terminals, checkpoints, paths, model types, kernel names, and runtime freshness before agent interaction.
- `notebooks.parameterized_execution_gate` (49/50): Gate parameterized notebook execution by input notebook, output notebook, parameters, engine, kernel, execution timeout, per-cell save policy, and output receipt.
- `notebooks.output_clear_publish_packet` (48/50): Prepare notebook publication packets with cleared or retained outputs, metadata, citations, environment hints, rendered artifacts, sensitive-output scan, and reviewer decision.
- `hpc.slurm_job_submission_receipt` (50/50): Record Slurm job submissions with partition, account, nodes, tasks, CPUs, memory, GPUs, time limit, dependencies, arrays, environment, submit script hash, job ID, and state.
- `hpc.module_environment_snapshot_packet` (48/50): Snapshot HPC module environments by module path, loaded modules, versions, collections, hidden/spider results, environment variables, compiler/MPI stack, and job association.
- `hpc.mpi_rank_topology_packet` (47/50): Prepare MPI run packets with communicator size, rank topology, nodes, process mapping, collectives, datatypes, launch command, resource allocation, and portability notes.
- `hpc.dask_cluster_resource_packet` (48/50): Record Dask scheduler and worker topology, adaptive settings, deployment mode, task graph summary, memory limits, dashboard URL policy, worker logs, and scale decisions.
- `hpc.ray_job_submission_packet` (48/50): Prepare Ray job packets with entrypoint, runtime environment, package URI, cluster address, job ID, status, logs, dependencies, resource hints, and retry boundaries.
- `workflow.nextflow_pipeline_launch_manifest_gate` (49/50): Gate Nextflow launches by pipeline revision, config, profiles, parameters, executor, containers, work directory, resume state, reports, trace files, and output policy.
- `workflow.snakemake_dag_rule_provenance_packet` (49/50): Prepare Snakemake DAG receipts with rules, inputs, outputs, wildcards, resources, environments, containers, reports, benchmark files, and incomplete or protected output state.
- `workflow.openwdl_task_input_contract_packet` (48/50): Validate WDL task and workflow contracts by inputs, outputs, command blocks, runtime attributes, optional/default values, containers, scatters, calls, and engine portability notes.
- `workflow.kubeflow_pipeline_component_spec_gate` (49/50): Gate Kubeflow pipeline components by inputs, outputs, container image, command, args, artifact metadata, caching, task graph, run config, and namespace policy.
- `bioinformatics.nfcore_pipeline_release_packet` (48/50): Prepare nf-core pipeline release packets with pipeline version, schema, profiles, test data, modules, containers, conda environments, parameters, lint status, and changelog evidence.
- `bioinformatics.bioconda_environment_lock_packet` (48/50): Record bioinformatics conda environment packets with channels, packages, versions, platform, solver output, recipe provenance, workflow binding, and lock/recreate status.
- `ml.mlflow_experiment_run_receipt` (49/50): Record ML experiment runs with experiment ID, run ID, parameters, metrics, tags, artifacts, source version, dataset refs, model refs, status, and lineage events.
- `ml.distributed_training_strategy_packet` (48/50): Prepare distributed-training strategy packets with framework, workers, GPUs, rendezvous, strategy, data sharding, checkpoint policy, failure/restart behavior, and resource budget.
- `ml.pytorch_elastic_launch_packet` (48/50): Record torchrun launches with nnodes, nproc-per-node, rendezvous backend/endpoint/id, rank settings, training script, elastic restart budget, logs, and checkpoint link.
- `ml.tensorflow_distributed_strategy_packet` (47/50): Record TensorFlow distributed strategy choices, workers, parameter servers, GPUs, collective settings, input pipeline, checkpoints, cluster resolver, and training state.
- `simulation.parameter_sweep_reproducibility_packet` (49/50): Prepare simulation sweep packets with parameter grid, seeds, scheduler, resource limits, run IDs, artifacts, metrics, provenance, failed combinations, and resume policy.
- `artifacts.openlineage_run_event_packet` (49/50): Validate lineage events by run, job, dataset, namespace, producer, schema, input/output facets, lifecycle event type, timestamps, and source-system mapping.
- `artifacts.w3c_prov_bundle_packet` (48/50): Prepare provenance bundles with entities, activities, agents, derivations, associations, attributions, generations, invalidations, collections, and bundle identifiers.
- `artifacts.oci_image_digest_runtime_gate` (49/50): Gate compute runtimes by OCI image digest, manifest, config, layers, annotations, platform, media type, signature/SBOM links, and runtime binding.
- `artifacts.research_sbom_cyclonedx_packet` (48/50): Prepare research software SBOM packets with components, dependencies, services, metadata, licenses, hashes, vulnerabilities, tool evidence, runtime image refs, and citation links.
- `compute.notebook_to_batch_runtime_promotion_gate` (50/50): Gate promotion of notebook logic into batch/HPC/Kubernetes jobs by parameters, side effects, dependencies, runtime image, resource budget, lineage, tests, rollback, and owner approval.

## Highest-Fit Candidates

- `compute.notebook_to_batch_runtime_promotion_gate` - Notebook To Batch Runtime Promotion Gate
- `hpc.slurm_job_submission_receipt` - Slurm Job Submission Receipt
- `artifacts.oci_image_digest_runtime_gate` - OCI Image Digest Runtime Gate
- `artifacts.openlineage_run_event_packet` - OpenLineage Run Event Packet
- `ml.mlflow_experiment_run_receipt` - MLflow Experiment Run Receipt
- `notebooks.ipynb_schema_metadata_validate` - IPYNB Schema Metadata Validate
- `notebooks.parameterized_execution_gate` - Parameterized Notebook Execution Gate
- `simulation.parameter_sweep_reproducibility_packet` - Parameter Sweep Reproducibility Packet
- `workflow.kubeflow_pipeline_component_spec_gate` - Kubeflow Pipeline Component Spec Gate
- `workflow.nextflow_pipeline_launch_manifest_gate` - Nextflow Pipeline Launch Manifest Gate
- `workflow.snakemake_dag_rule_provenance_packet` - Snakemake DAG Rule Provenance Packet
- `artifacts.research_sbom_cyclonedx_packet` - Research SBOM CycloneDX Packet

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
