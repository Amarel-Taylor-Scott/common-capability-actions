# Research Compute / HPC / ML / Artifact Provenance Use Cases

## Batch 47 Expansion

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

- `notebooks.ipynb_schema_metadata_validate`
- `notebooks.jupyter_server_session_inventory_packet`
- `notebooks.parameterized_execution_gate`
- `notebooks.output_clear_publish_packet`
- `hpc.slurm_job_submission_receipt`
- `hpc.module_environment_snapshot_packet`
- `hpc.mpi_rank_topology_packet`
- `hpc.dask_cluster_resource_packet`
- `hpc.ray_job_submission_packet`
- `workflow.nextflow_pipeline_launch_manifest_gate`
- `workflow.snakemake_dag_rule_provenance_packet`
- `workflow.openwdl_task_input_contract_packet`
- `workflow.kubeflow_pipeline_component_spec_gate`
- `bioinformatics.nfcore_pipeline_release_packet`
- `bioinformatics.bioconda_environment_lock_packet`
- `ml.mlflow_experiment_run_receipt`
- `ml.distributed_training_strategy_packet`
- `ml.pytorch_elastic_launch_packet`
- `ml.tensorflow_distributed_strategy_packet`
- `simulation.parameter_sweep_reproducibility_packet`
- `artifacts.openlineage_run_event_packet`
- `artifacts.w3c_prov_bundle_packet`
- `artifacts.oci_image_digest_runtime_gate`
- `artifacts.research_sbom_cyclonedx_packet`
- `compute.notebook_to_batch_runtime_promotion_gate`

Primary Batch 47 report:

```text
/home/username/code_projects/common-capability-actions/reports/research-compute-hpc-ml-artifacts-worker-actions.md
```
