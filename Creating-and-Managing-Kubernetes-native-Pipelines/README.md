# 🚀 Argo Workflows – Kubernetes-Native CI/CD Pipeline Automation

![Argo Workflows](https://img.shields.io/badge/Argo%20Workflows-EF7B4D?style=for-the-badge&logo=argo&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)
![YAML](https://img.shields.io/badge/YAML-CB171E?style=for-the-badge&logo=yaml&logoColor=white)
![CI/CD](https://img.shields.io/badge/CI%2FCD-Pipeline%20Automation-green?style=for-the-badge)

## 📌 Project Overview

This project demonstrates how to build Kubernetes-native CI/CD pipelines using **Argo Workflows, kind Kubernetes, Docker, and Node.js**.

The lab focuses on deploying Argo Workflows on a local Kubernetes cluster, developing and containerizing a real Node.js application, and automating its application lifecycle through progressively advanced workflow pipelines.

Multiple pipeline architectures were implemented, including DAG-based CI/CD execution, reusable WorkflowTemplates, parallel test execution, and conditional deployment logic.

The project demonstrates how Argo Workflows can automate application testing, container image building, and Kubernetes deployment while providing reusable pipeline components and flexible execution control.

---

## 🎯 Learning Objectives

- Deploy a local Kubernetes cluster using kind.
- Install and configure Argo Workflows.
- Develop a Node.js application.
- Containerize applications using Docker.
- Build DAG-based CI/CD pipelines.
- Automate application checkout, testing, building, and deployment.
- Configure Kubernetes application manifests.
- Create reusable Argo WorkflowTemplates.
- Implement parallel task execution.
- Configure conditional execution using `when` expressions.
- Manage workflow dependencies.
- Build scalable Kubernetes-native automation pipelines.

---

## 🛠️ Technologies & Tools

| Technology | Purpose |
|---|---|
| Kubernetes | Container orchestration |
| kind | Local Kubernetes cluster |
| Argo Workflows | CI/CD workflow automation |
| Node.js | Application development |
| Docker | Application containerization |
| YAML | Workflow and Kubernetes configurations |
| WorkflowTemplate | Reusable pipeline components |
| DAG | Task dependency management |
| Linux | Environment management |
| Kubernetes Services | Application networking |

---

## 🔥 Lab Implementation

### 1️⃣ Local Kubernetes Cluster Setup

Installed and configured a local Kubernetes cluster using kind to provide an environment for executing Argo Workflows.

**Key Concepts:**
- kind cluster creation.
- Kubernetes configuration.
- Namespace management.
- Kubernetes resource deployment.
- Cluster connectivity verification.
- Argo Workflows installation.

### 2️⃣ Argo Workflows Installation

Installed Argo Workflows on the local Kubernetes cluster.

**Key Concepts:**
- Argo Workflows deployment.
- Workflow controller configuration.
- Workflow execution.
- Kubernetes integration.
- Workflow monitoring.
- Task dependency management.

### 3️⃣ Node.js Application Development

Developed a real Node.js application to demonstrate an end-to-end CI/CD automation process.

**Key Concepts:**
- Node.js application development.
- Application configuration.
- Dependency management.
- Application testing.
- Application packaging.
- Deployment preparation.

### 4️⃣ Docker Containerization

Built a custom Docker image for the Node.js application.

**Key Concepts:**
- Dockerfile creation.
- Application containerization.
- Image building.
- Container configuration.
- Image references.
- Container port management.

### 5️⃣ DAG-Based CI/CD Pipeline

Created a DAG-based Argo Workflow to automate the complete application delivery lifecycle.

The pipeline includes four major stages:

**Stage 1: Source Checkout**
- Retrieve application source code.
- Prepare the build environment.
- Make source files available to downstream tasks.

**Stage 2: Application Testing**
- Execute application tests.
- Validate application functionality.
- Identify potential application issues.

**Stage 3: Docker Image Build**
- Build the application container image.
- Configure image references.
- Prepare the image for deployment.

**Stage 4: Kubernetes Deployment**
- Apply Kubernetes deployment manifests.
- Configure application services.
- Verify deployment configuration.

**Workflow Architecture:**

```text
          Start Workflow
                |
                ▼
          Source Checkout
                |
                ▼
          Application Tests
                |
                ▼
          Docker Image Build
                |
                ▼
         Kubernetes Deployment
                |
                ▼
             Complete
```

**Important Configuration:**

Maintained consistency between:

- Container ports.
- Kubernetes Service target ports.
- Docker image references.
- Deployment manifest configurations.

### 6️⃣ Reusable WorkflowTemplate Implementation

Extracted common pipeline logic into reusable Argo WorkflowTemplates.

Created reusable components for:

- Application build.
- Application testing.
- Kubernetes deployment.

A separate workflow was configured to reference these templates, reducing duplication and improving pipeline maintainability.

**Workflow Architecture:**

```text
          Main Workflow
                |
                ▼
        WorkflowTemplate
                |
        ┌───────┼────────┐
        ▼       ▼        ▼
      Build    Test    Deploy
     Template Template Template
        |       |        |
        └───────┼────────┘
                |
                ▼
          Final Result
```

**Key Benefits:**
- Reusable pipeline components.
- Reduced YAML duplication.
- Improved maintainability.
- Standardized execution logic.
- Simplified workflow management.

### 7️⃣ Parallel Test Execution

Implemented parallel execution to run independent testing tasks concurrently.

**Key Concepts:**
- Parallel DAG task execution.
- Independent task dependencies.
- Concurrent test execution.
- Workflow synchronization.
- Improved pipeline efficiency.

**Workflow Architecture:**

```text
             Start
               |
               ▼
          Source Checkout
               |
               ▼
          Parallel Tests
               |
       ┌───────┼───────┐
       ▼       ▼       ▼
    Test A   Test B   Test C
       |       |       |
       └───────┼───────┘
               |
               ▼
        Test Completion
               |
               ▼
        Deployment Stage
```

### 8️⃣ Conditional Deployment Using `when` Expressions

Implemented conditional workflow execution using Argo's `when` expressions.

Configured deployment logic to execute only when the required conditions are satisfied.

**Key Concepts:**
- Conditional task execution.
- `when` expressions.
- Dynamic workflow behavior.
- Branch-based execution logic.
- Conditional deployment.
- Skipping tasks when conditions are not met.

**Workflow Architecture:**

```text
           Start
             |
             ▼
        Run Tests
             |
             ▼
       Evaluate Condition
             |
        ┌────┴────┐
        ▼         ▼
      Passed    Failed
        |         |
        ▼         ▼
     Deploy     Skip
        |         |
        └────┬────┘
             |
             ▼
          Complete
```

---

## 📊 Key Technical Achievements

| Achievement | Description |
|---|---|
| Kubernetes Setup | Created a local kind Kubernetes cluster. |
| Argo Installation | Installed and configured Argo Workflows. |
| Node.js Development | Built a real application for CI/CD automation. |
| Docker Containerization | Created a custom application image. |
| DAG-Based Pipeline | Automated checkout, testing, building, and deployment. |
| Manifest Consistency | Maintained correct ports and image references. |
| WorkflowTemplates | Extracted reusable pipeline components. |
| Parallel Execution | Implemented concurrent testing tasks. |
| Conditional Execution | Configured deployment using `when` expressions. |
| Pipeline Validation | Verified parallelism and conditional task behavior. |

---

## 🏗️ Overall Architecture

```text
             Local kind Cluster
                     |
                     ▼
              Argo Workflows
                     |
                     ▼
               CI/CD Pipeline
                     |
          ┌──────────┴──────────┐
          ▼                     ▼
     Main Workflow        WorkflowTemplate
          |                     |
          ▼                     ▼
    Source Checkout       Reusable Tasks
          |                     |
          ▼                     |
     Application Tests          |
          |                     |
          ▼                     |
     Docker Image Build         |
          |                     |
          ▼                     |
    Kubernetes Deployment ◄─────┘
          |
          ▼
     Running Application
```

---

## 📈 Key Argo Workflow Concepts Learned

| Concept | Description |
|---|---|
| DAG | Defines task dependencies and execution order. |
| Workflow | Defines an executable workflow. |
| WorkflowTemplate | Provides reusable workflow components. |
| Parallelism | Executes independent tasks concurrently. |
| `when` Expressions | Control conditional task execution. |
| Dependencies | Define relationships between workflow tasks. |
| Kubernetes Integration | Executes workflows inside Kubernetes. |

---

## 🚀 Future Enhancements

Potential improvements to extend this project include:

- Integrate Argo Events for event-driven workflow triggers.
- Implement Argo CD for GitOps-based application delivery.
- Configure automated Git repository triggers.
- Integrate S3-compatible artifact repositories.
- Implement artifact passing between workflow steps.
- Add container image security scanning using Trivy.
- Integrate SonarQube for code quality analysis.
- Configure automated rollback workflows.
- Implement Prometheus and Grafana monitoring.
- Add automated application health checks.
- Implement reusable WorkflowTemplates across multiple applications.
- Integrate private container registries.

---

## 🎓 Skills Gained

By completing this lab, I strengthened my practical knowledge of:

- Kubernetes Administration
- kind Kubernetes
- Argo Workflows
- CI/CD Pipeline Automation
- Node.js Application Development
- Docker Containerization
- DAG-Based Workflow Design
- WorkflowTemplate Reusability
- Parallel Task Execution
- Conditional Workflow Execution
- Kubernetes Deployments
- YAML Configuration
- GitOps Fundamentals
- Cloud-Native DevOps Engineering

---

## 🏆 Conclusion

Successfully completed an end-to-end Kubernetes-native CI/CD automation lab using Argo Workflows.

Deployed Argo Workflows on a local kind Kubernetes cluster, developed and containerized a Node.js application, and implemented advanced workflow pipelines for automated source checkout, application testing, Docker image building, and Kubernetes deployment.

Additionally, created reusable WorkflowTemplates, implemented parallel test execution, and configured conditional deployment logic using `when` expressions.

This project demonstrates practical experience in designing reusable, scalable, and automated Kubernetes-native CI/CD pipelines and establishes a strong foundation for production-grade GitOps and DevOps engineering.

**Continuous Learning | Kubernetes | Argo Workflows | Docker | CI/CD | DevOps Automation**

---

## 👨‍💻 Author

**Hafiz Muhammad Salman**

- GitHub: [@msalman199](https://github.com/msalman199)
- Specialization: Cloud DevOps Engineering | Linux Administration | Kubernetes | Cloud Infrastructure

⭐ If you find this repository useful, don't forget to star it!
