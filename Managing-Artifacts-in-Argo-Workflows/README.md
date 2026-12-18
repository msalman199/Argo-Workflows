# 🚀 Argo Workflows – Advanced Artifact Passing with MinIO S3 Storage

![Argo Workflows](https://img.shields.io/badge/Argo%20Workflows-EF7B4D?style=for-the-badge&logo=argo&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white)
![MinIO](https://img.shields.io/badge/MinIO-C72E49?style=for-the-badge&logo=minio&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![S3 Storage](https://img.shields.io/badge/S3-Compatible%20Storage-569A31?style=for-the-badge&logo=amazons3&logoColor=white)
![YAML](https://img.shields.io/badge/YAML-CB171E?style=for-the-badge&logo=yaml&logoColor=white)

## 📌 Project Overview

This project demonstrates advanced artifact management and data sharing in Kubernetes-native workflow orchestration using **Argo Workflows and MinIO S3-compatible object storage**.

The lab focuses on configuring MinIO as an artifact repository and developing workflows that exchange files and JSON data between multiple execution steps through declared artifact inputs and outputs.

Three different workflow patterns were implemented:

1. Producer/Consumer workflow for basic artifact sharing.
2. Sequential data processing pipeline for multi-stage artifact transformation.
3. Parallel Fan-Out/Fan-In workflow for concurrent processing and result aggregation.

Additionally, practical troubleshooting techniques were explored using Argo CLI commands, container inspection, and direct MinIO queries to identify artifact upload failures, connectivity issues, credential mismatches, and artifact naming problems.

---

## 🎯 Learning Objectives

- Configure MinIO as an S3-compatible artifact repository.
- Integrate MinIO with Argo Workflows.
- Understand artifact inputs and outputs.
- Pass files between workflow steps.
- Exchange JSON data between containers.
- Build producer/consumer workflows.
- Implement sequential data processing pipelines.
- Develop parallel fan-out/fan-in workflows.
- Aggregate results from independently executed branches.
- Monitor workflows using Argo CLI.
- Troubleshoot artifact upload and download failures.
- Inspect Argo executor and wait containers.
- Query MinIO directly for artifact verification.

---

## 🛠️ Technologies & Tools

| Technology | Purpose |
|---|---|
| Kubernetes | Container orchestration |
| Argo Workflows | Workflow orchestration |
| MinIO | S3-compatible object storage |
| Docker | Containerization |
| YAML | Workflow configuration |
| JSON | Structured data exchange |
| Argo CLI | Workflow management and diagnostics |
| S3 API | Artifact storage integration |
| Linux | System administration |
| Kubernetes Secrets | Storage credential management |

---

## 🔥 Lab Implementation

### 1️⃣ MinIO Artifact Repository Configuration

Configured MinIO as the S3-compatible artifact repository for Argo Workflows.

**Key Concepts:**

- Configure MinIO object storage.
- Create and manage storage buckets.
- Connect Argo Workflows with MinIO.
- Configure S3-compatible endpoints.
- Manage storage credentials.
- Establish persistent artifact storage.

**Architecture:**

```text
       Kubernetes Cluster
               |
               ▼
        Argo Workflows
               |
               ▼
       Artifact Repository
               |
               ▼
         MinIO Storage
               |
               ▼
         S3-Compatible
          Object Bucket
```

### 2️⃣ Producer/Consumer Workflow

Created a basic producer/consumer workflow to demonstrate artifact sharing between independent workflow steps.

**Key Concepts:**

- Generate files in producer tasks.
- Declare artifact outputs.
- Configure artifact inputs.
- Transfer files between containers.
- Retrieve artifacts from MinIO.
- Validate successful artifact consumption.

**Workflow Architecture:**

```text
       Producer Task
             |
             ▼
       Generate File
             |
             ▼
       Upload Artifact
             |
             ▼
       MinIO Storage
             |
             ▼
      Download Artifact
             |
             ▼
       Consumer Task
             |
             ▼
        Final Output
```

### 3️⃣ Sequential Data Processing Pipeline

Developed a sequential workflow where multiple processing stages exchange artifacts through declared inputs and outputs.

**Key Concepts:**

- Configure sequential task dependencies.
- Pass files between processing stages.
- Exchange structured JSON data.
- Store intermediate artifacts.
- Retrieve previously generated outputs.
- Maintain data persistence across workflow steps.

**Workflow Architecture:**

```text
        Start Workflow
              |
              ▼
       Data Generation
              |
              ▼
       Artifact Upload
              |
              ▼
      Data Transformation
              |
              ▼
       Artifact Upload
              |
              ▼
       Final Processing
              |
              ▼
       Generate Results
              |
              ▼
          Complete
```

### 4️⃣ Parallel Fan-Out/Fan-In Workflow

Implemented a parallel workflow that distributes processing tasks across multiple independent branches and aggregates their results.

**Key Concepts:**

- Execute independent tasks concurrently.
- Implement fan-out execution.
- Store branch-specific artifacts.
- Retrieve results from parallel branches.
- Implement fan-in synchronization.
- Aggregate multiple outputs into a final result.

**Workflow Architecture:**

```text
               Start
                 |
                 ▼
          Input Preparation
                 |
                 ▼
          Parallel Fan-Out
                 |
        ┌────────┼────────┐
        ▼        ▼        ▼
     Branch A Branch B Branch C
        |        |        |
        ▼        ▼        ▼
     Result A Result B Result C
        |        |        |
        └────────┼────────┘
                 |
                 ▼
          Fan-In Aggregation
                 |
                 ▼
           Final Report
                 |
                 ▼
              Complete
```

### 5️⃣ Workflow Monitoring with Argo CLI

Used Argo CLI commands to monitor workflow execution, inspect task status, and investigate artifact-related failures.

**Important Commands:**

```bash
# List workflows
argo list

# Submit a workflow
argo submit workflow.yaml

# Get workflow details
argo get <workflow-name>

# View workflow logs
argo logs <workflow-name>

# Follow workflow logs
argo logs -f <workflow-name>

# Inspect workflow status
argo get <workflow-name> -o json
```

**Key Concepts:**

- Monitor workflow execution phases.
- Inspect task execution status.
- Analyze workflow logs.
- Identify failed workflow steps.
- Investigate artifact transfer problems.
- Understand workflow execution details.

### 6️⃣ Advanced Artifact Troubleshooting

Practiced troubleshooting techniques to diagnose common integration issues between Argo Workflows and MinIO.

**Troubleshooting Areas:**

| Issue | Investigation |
|---|---|
| Artifact Upload Failure | Inspect upload logs and artifact configuration. |
| Connectivity Problems | Verify MinIO endpoint accessibility. |
| Credential Mismatch | Validate Kubernetes Secrets and storage credentials. |
| Artifact Name Mismatch | Compare declared artifact names and references. |
| Download Failure | Inspect artifact repository configuration. |
| Workflow Execution Failure | Analyze `argo get` and `argo logs` output. |
| Wait Container Issues | Inspect the Argo executor's wait container. |
| Storage Problems | Query MinIO directly to verify stored objects. |

**Useful Diagnostic Commands:**

```bash
# Inspect workflow details
argo get <workflow-name>

# Review workflow logs
argo logs <workflow-name>

# Inspect workflow JSON
argo get <workflow-name> -o json

# Inspect Kubernetes pods
kubectl get pods -n argo

# Describe a workflow pod
kubectl describe pod <pod-name> -n argo

# Inspect pod logs
kubectl logs <pod-name> -n argo
```

---

## 📊 Key Technical Achievements

| Achievement | Description |
|---|---|
| MinIO Integration | Configured MinIO as an S3-compatible artifact repository. |
| Artifact Management | Implemented artifact inputs and outputs. |
| File Sharing | Passed files between workflow steps. |
| JSON Exchange | Transferred structured JSON data. |
| Producer/Consumer | Built artifact-sharing workflows. |
| Sequential Pipeline | Implemented multi-stage processing. |
| Parallel Execution | Created fan-out/fan-in workflows. |
| Result Aggregation | Combined outputs from independent branches. |
| Workflow Monitoring | Used Argo CLI for execution monitoring. |
| Troubleshooting | Diagnosed storage and artifact-related failures. |

---

## 🏗️ Overall Architecture

```text
                Kubernetes Cluster
                        |
                        ▼
                 Argo Workflows
                        |
                        ▼
                Workflow Execution
                        |
          ┌─────────────┼─────────────┐
          ▼             ▼             ▼
      Producer      Sequential     Parallel
      Consumer       Pipeline      Pipeline
          |             |             |
          └─────────────┼─────────────┘
                        |
                        ▼
                 Artifact Outputs
                        |
                        ▼
                 MinIO S3 Storage
                        |
                        ▼
                Persistent Artifacts
                        |
                        ▼
                Artifact Retrieval
                        |
                        ▼
                Final Processing
                        |
                        ▼
                  Result Reports
```

---

## 📈 Real-World Applications

The concepts implemented in this lab are useful in production environments for:

- **MLOps Pipelines:** Sharing datasets, trained models, and evaluation results.
- **Data Engineering:** Passing intermediate datasets between processing stages.
- **CI/CD Pipelines:** Storing build artifacts and deployment packages.
- **Parallel Processing:** Executing independent data processing jobs.
- **Data Aggregation:** Combining results from multiple workflow branches.
- **Cloud Automation:** Managing persistent workflow outputs.
- **Enterprise Applications:** Sharing artifacts across different workflow executions.

---

## 🚀 Future Enhancements

Potential improvements to extend this project include:

- Implement artifact garbage collection.
- Configure `archiveLocation` overrides for individual templates.
- Integrate Argo Events for event-driven artifact processing.
- Implement artifact retention policies.
- Configure MinIO bucket versioning.
- Integrate Prometheus and Grafana for storage monitoring.
- Implement automated artifact cleanup.
- Configure MinIO high availability.
- Integrate machine learning pipelines with persistent artifact storage.
- Implement cross-cloud artifact management.
- Add automated backup and recovery workflows.

---

## 🎓 Skills Gained

By completing this lab, I strengthened my practical knowledge of:

- Kubernetes Administration
- Argo Workflows
- MinIO Object Storage
- S3-Compatible APIs
- Artifact Management
- Artifact Inputs and Outputs
- JSON Data Exchange
- Sequential Workflow Automation
- Parallel Fan-Out/Fan-In Execution
- Data Processing Pipelines
- Argo CLI Monitoring
- Kubernetes Troubleshooting
- Cloud-Native DevOps
- Persistent Storage Integration

---

## 🏆 Conclusion

Successfully completed an advanced Argo Workflows artifact management lab by integrating MinIO as an S3-compatible artifact repository.

Developed multiple workflow patterns, including producer/consumer execution, sequential data processing, and parallel fan-out/fan-in pipelines. Implemented artifact inputs and outputs to exchange files and JSON data between workflow steps while maintaining persistent storage through MinIO.

Additionally, strengthened troubleshooting skills by analyzing Argo workflow status, inspecting execution logs and wait containers, and querying MinIO directly to identify storage connectivity, authentication, upload, and artifact configuration issues.

This project demonstrates practical experience in building reliable, scalable, and production-oriented Kubernetes workflow automation systems with persistent artifact management.

**Continuous Learning | Kubernetes | Argo Workflows | Cloud Storage | DevOps Automation**

---

## 👨‍💻 Author

**Hafiz Muhammad Salman**

- GitHub: [@msalman199](https://github.com/msalman199)
- Specialization: Cloud DevOps Engineering | Linux Administration | Kubernetes | Cloud Infrastructure

⭐ If you find this repository useful, don't forget to star it!
