# 🚀 Argo Workflows – Parameterization & Automated Validation

![Argo Workflows](https://img.shields.io/badge/Argo-Workflows-EF7B4D?style=for-the-badge&logo=argo)
![Kubernetes](https://img.shields.io/badge/Kubernetes-Orchestration-326CE5?style=for-the-badge&logo=kubernetes)
![Linux](https://img.shields.io/badge/Linux-Administration-FCC624?style=for-the-badge&logo=linux)
![Shell Script](https://img.shields.io/badge/Shell-Scripting-4EAA25?style=for-the-badge&logo=gnubash)
![CI/CD](https://img.shields.io/badge/CI%2FCD-Automation-orange?style=for-the-badge)

## 📌 Lab Overview

This lab focuses on implementing and validating parameterized workflows using **Argo Workflows** in a Kubernetes environment.

Starting from a bare Linux machine, a functional Argo Workflows environment was established to explore different parameterization techniques, automate workflow execution, and validate workflow behavior across multiple input combinations.

The lab demonstrates how dynamic parameters can control workflow execution, how dependent tasks exchange output values, and how conditional execution can be implemented in automated CI/CD pipelines.

## 🎯 Objectives

- ⚙️ Build a working Argo Workflows environment on Linux.
- 🔧 Understand workflow parameters and CLI-supplied inputs.
- 🔄 Implement output-to-input parameter passing.
- 🔀 Configure conditional execution using the `when` clause.
- 🧩 Build parameterized DAG workflows.
- 🤖 Automate workflow submissions using Bash scripting.
- 🧪 Validate workflow execution against expected results.
- 📊 Generate automated PASS/FAIL validation summaries.

## 🛠️ Technologies & Tools

| Technology | Purpose |
|---|---|
| Argo Workflows | Kubernetes-native workflow orchestration |
| Kubernetes | Container orchestration |
| Linux | Lab environment |
| Bash | Workflow automation |
| YAML | Workflow definitions |
| CLI | Workflow submission and monitoring |
| DAG | Task dependency management |

## 🔍 Key Lab Implementations

### 1️⃣ CLI-Supplied Workflow Parameters

Implemented simple workflow parameters that can be supplied through the Argo CLI when submitting a workflow.

**Key concepts:**
- Dynamic workflow inputs.
- Runtime parameter overrides.
- Reusable workflow templates.
- Controlling template behavior without modifying YAML definitions.

### 2️⃣ Output-to-Input Parameter Passing

Implemented parameter sharing between dependent DAG tasks.

**Key concepts:**
- Capturing task output parameters.
- Passing outputs to downstream tasks.
- Defining task dependencies.
- Building dynamic multi-step workflows.

**Workflow execution concept:**

```text
       Workflow Submission
               |
               ▼
       First DAG Task
               |
        Generate Output
               |
               ▼
       Output Parameter
               |
               ▼
      Dependent DAG Task
               |
        Receive Input
               |
               ▼
       Workflow Complete
```

### 3️⃣ Conditional Workflow Execution

Implemented conditional task execution using Argo Workflows' `when` clause.

**Key concepts:**
- Parameter-based conditions.
- Dynamic task execution.
- Conditional branching.
- Controlling workflow paths based on input values.

This allows workflows to execute different tasks depending on the supplied parameter values.

### 4️⃣ Automated Workflow Validation

Developed a centralized Bash automation script to validate multiple parameter combinations automatically.

The script performs the following operations:

1. Submits workflows with different parameter combinations.
2. Waits for each workflow to reach a terminal state.
3. Retrieves the workflow execution phase.
4. Compares the actual phase against the expected phase.
5. Identifies successful and unsuccessful test cases.
6. Generates a clear PASS/FAIL summary.

**Validation workflow:**

```text
       Bash Validation Script
                |
                ▼
      Submit Parameter Set
                |
                ▼
       Execute Argo Workflow
                |
                ▼
        Monitor Workflow
                |
                ▼
       Retrieve Final Phase
                |
                ▼
       Compare Expected Phase
                |
          ┌─────┴─────┐
          ▼           ▼
        PASS         FAIL
          |           |
          └─────┬─────┘
                |
                ▼
       Validation Summary
```

## 📊 Skills Acquired

| Category | Skills |
|---|---|
| Workflow Orchestration | Argo Workflows |
| Kubernetes | Workflow deployment and execution |
| Parameterization | CLI inputs and dynamic parameters |
| DAG Management | Task dependencies and output passing |
| Conditional Logic | `when` clause |
| Automation | Bash scripting |
| Testing | Automated workflow validation |
| Troubleshooting | Workflow phase monitoring |
| CI/CD | Parameterized pipeline validation |

## 💡 Real-World Applications

The concepts covered in this lab can be applied to:

- 🚀 Automated CI/CD pipeline execution.
- 🧪 Automated application testing.
- 🔄 Multi-stage deployment workflows.
- ☁️ Cloud infrastructure provisioning.
- 📦 Container image build and validation.
- 🤖 Parameter-driven DevOps automation.
- 📊 Automated workflow quality assurance.

## 🔮 Future Enhancements

Potential improvements to this lab include:

- Implementing log-content validation.
- Verifying specific output parameter values.
- Creating reusable `WorkflowTemplate` resources.
- Scheduling automated executions with `CronWorkflow`.
- Integrating workflow validation into CI/CD pipelines.
- Implementing automated failure notifications.
- Adding advanced DAG dependencies and conditional branching.

## 🏆 Conclusion

Successfully built a working Argo Workflows environment from a bare Linux machine and explored three essential parameterization patterns: CLI-supplied parameters, output-to-input parameter passing between dependent DAG tasks, and conditional execution using the `when` clause.

Developed an automated Bash validation script capable of submitting multiple parameter combinations, monitoring workflow completion, comparing actual execution phases against expected results, and generating clear PASS/FAIL summaries.

This lab strengthened practical understanding of Kubernetes-native workflow orchestration, dynamic parameter management, DAG execution, conditional logic, and automated CI/CD pipeline testing.

**The next step is to extend workflow validation with output verification, reusable WorkflowTemplates, and scheduled CronWorkflows to build more scalable and production-oriented automation pipelines.**

---

### 👨‍💻 Author

**Hafiz Muhammad Salman**

Cloud DevOps Engineer | Linux Administrator

🔗 **GitHub:** [msalman199](https://github.com/msalman199)

🔗 **LinkedIn:** [Hafiz Muhammad Salman](https://www.linkedin.com/in/hafiz-muhammad-salman-519359350/)

---

⭐ If you find this lab useful, consider giving the repository a star!

#ArgoWorkflows #Kubernetes #DevOps #CloudDevOps #Linux #BashScripting #Automation #CICD #WorkflowAutomation #DAG #CloudNative #DevOpsEngineering
