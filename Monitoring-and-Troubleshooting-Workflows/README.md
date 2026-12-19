# 🚀 Argo Workflows – Observability, Monitoring, Logging & Alerting

![Argo Workflows](https://img.shields.io/badge/Argo-Workflows-EF7B4D?style=for-the-badge&logo=argo)
![Prometheus](https://img.shields.io/badge/Prometheus-Monitoring-E6522C?style=for-the-badge&logo=prometheus)
![Grafana](https://img.shields.io/badge/Grafana-Visualization-F46800?style=for-the-badge&logo=grafana)
![Fluent Bit](https://img.shields.io/badge/Fluent_Bit-Logging-49BDA5?style=for-the-badge)
![Kubernetes](https://img.shields.io/badge/Kubernetes-Orchestration-326CE5?style=for-the-badge&logo=kubernetes)
![DevOps](https://img.shields.io/badge/DevOps-Observability-orange?style=for-the-badge)

## 📌 Lab Overview

This lab focuses on implementing a complete observability pipeline for **Argo Workflows v3.5.2** by integrating Prometheus, Grafana, and Fluent Bit.

The objective was to establish reliable monitoring, visualization, centralized log collection, and automated alerting for Kubernetes-native workflow execution.

Prometheus was configured to collect workflow controller metrics, Grafana was introduced for metrics visualization, and Fluent Bit was deployed for centralized log tailing.

A major focus of this lab was verifying that metrics and scrape targets were genuinely available and being emitted by the Argo Workflows controller rather than relying on assumed configurations.

Additionally, three different workflow failure scenarios were deliberately created to practice systematic troubleshooting and validate Prometheus alerting.

## 🎯 Lab Objectives

- ⚙️ Deploy Argo Workflows v3.5.2.
- 📊 Integrate Prometheus for metrics collection.
- 📈 Configure Grafana for monitoring and visualization.
- 📝 Deploy Fluent Bit for centralized log collection.
- 🔍 Verify actual Argo controller metrics.
- 🎯 Configure and validate Prometheus scrape targets.
- 🧪 Simulate different workflow failure scenarios.
- 🚨 Create Prometheus alerting rules.
- 📡 Integrate Prometheus with Alertmanager.
- 🔧 Troubleshoot workflow failures using Argo CLI and kubectl.
- 📉 Monitor workflow execution and controller performance.

## 🛠️ Technologies & Tools

| Technology | Purpose |
|---|---|
| Argo Workflows v3.5.2 | Workflow orchestration |
| Kubernetes | Container orchestration |
| Prometheus | Metrics collection and monitoring |
| Grafana | Monitoring dashboards and visualization |
| Fluent Bit | Log collection and forwarding |
| Alertmanager | Alert management |
| kubectl | Kubernetes administration |
| Argo CLI | Workflow monitoring and troubleshooting |
| YAML | Configuration and deployment manifests |
| Linux | Lab infrastructure |

## 🏗️ Observability Architecture

The lab implements an integrated observability architecture combining metrics, logs, visualization, and alerting.

```text
              Kubernetes Cluster
                      |
                      ▼
               Argo Workflows
                v3.5.2
                      |
           ┌──────────┴──────────┐
           ▼                     ▼
      Controller              Workflow Pods
           |                     |
           ▼                     ▼
     Controller Metrics      Container Logs
           |                     |
           ▼                     ▼
       Prometheus            Fluent Bit
           |                     |
           ▼                     ▼
      Alert Rules          Centralized Logs
           |
      ┌────┴─────┐
      ▼          ▼
   Grafana   Alertmanager
      |          |
      ▼          ▼
  Dashboards  Notifications
```

## 🔍 Key Lab Implementations

### 1️⃣ Argo Workflows v3.5.2 Deployment

Deployed and configured Argo Workflows v3.5.2 within the Kubernetes environment.

**Key activities:**
- Installed Argo Workflows components.
- Configured the workflow controller.
- Verified controller availability.
- Executed sample workflows.
- Prepared the environment for monitoring integration.

### 2️⃣ Prometheus Metrics Collection

Integrated Prometheus to collect metrics from the Argo Workflows controller.

**Key activities:**
- Configured Prometheus scrape jobs.
- Identified actual controller metrics endpoints.
- Verified metric availability.
- Checked Prometheus scrape target health.
- Confirmed metrics were being emitted by the controller.

**Important monitoring concepts:**
- Metrics endpoints.
- Scrape intervals.
- Target discovery.
- Metric validation.
- Prometheus time-series data.

### 3️⃣ Grafana Monitoring & Visualization

Integrated Grafana to visualize workflow metrics collected by Prometheus.

**Key activities:**
- Configured Prometheus as a Grafana data source.
- Explored workflow monitoring metrics.
- Analyzed controller behavior.
- Prepared dashboards for observability.
- Connected metrics collection with visualization.

**Monitoring areas:**
- Workflow execution.
- Controller performance.
- Workflow failures.
- Execution trends.
- Resource and operational visibility.

### 4️⃣ Fluent Bit Centralized Logging

Deployed Fluent Bit to collect and tail Kubernetes workload logs.

**Key activities:**
- Configured Fluent Bit.
- Established log collection.
- Monitored workflow-related container logs.
- Explored centralized logging concepts.
- Investigated application and controller log output.

**Key learning outcomes:**
- Kubernetes container log collection.
- Log tailing.
- Log forwarding.
- Centralized log management.
- Troubleshooting through log analysis.

### 5️⃣ Workflow Failure Simulation & Troubleshooting

Created three different workflow failure scenarios to understand how Argo Workflows reports and handles execution failures.

#### 🔴 Scenario 1: Resource Exhaustion

Deliberately triggered a resource-related workflow failure.

**Troubleshooting focus:**
- Container resource requests and limits.
- Kubernetes resource availability.
- Pod execution status.
- Resource-related failure messages.

#### 🔴 Scenario 2: Upstream Step Failure

Created a workflow where an upstream step failed, affecting dependent workflow execution.

**Troubleshooting focus:**
- Workflow step dependencies.
- Upstream task execution.
- Downstream task behavior.
- Workflow failure propagation.

#### 🔴 Scenario 3: Deadline Timeout

Configured a workflow execution scenario that exceeded its allowed deadline.

**Troubleshooting focus:**
- Workflow deadlines.
- Execution duration.
- Timeout behavior.
- Workflow termination status.

### 6️⃣ Argo CLI & Kubernetes Troubleshooting

Used both Argo CLI and native Kubernetes commands to investigate workflow failures.

**Useful commands:**

```bash
# List workflows
argo list

# Get workflow details
argo get <workflow-name>

# Watch workflow execution
argo watch <workflow-name>

# View workflow logs
argo logs <workflow-name>

# Check Kubernetes pods
kubectl get pods -n argo

# Describe a pod
kubectl describe pod <pod-name> -n argo

# View pod logs
kubectl logs <pod-name> -n argo

# Check workflow controller
kubectl get deployments -n argo

# Check Prometheus pods
kubectl get pods -n monitoring

# Check monitoring services
kubectl get svc -n monitoring
```

### 7️⃣ Prometheus Alerting Rules

Created a Prometheus alerting rule using a confirmed Argo Workflows metric.

**Key activities:**
- Identified an actual available metric.
- Created a Prometheus alert rule.
- Configured the alert expression.
- Triggered the condition using real failing workflows.
- Verified alert activation in Prometheus.

**Key concepts:**
- PromQL expressions.
- Alert conditions.
- Alert evaluation.
- Firing states.
- Metric-based failure detection.

### 8️⃣ Alertmanager Integration & Validation

Integrated Alertmanager with Prometheus to manage triggered alerts.

**Key activities:**
- Configured Prometheus alert delivery.
- Connected Prometheus to Alertmanager.
- Generated real workflow failures.
- Verified alerts in Prometheus.
- Confirmed alert delivery to Alertmanager.

**Alerting workflow:**

```text
       Workflow Failure
              |
              ▼
       Argo Controller
              |
              ▼
       Prometheus Metrics
              |
              ▼
       Prometheus Rule
              |
              ▼
        Alert Triggered
              |
              ▼
         Alertmanager
              |
              ▼
       Alert Management
```

## 📊 Important Observability Concepts

| Component | Responsibility |
|---|---|
| Argo Workflows | Workflow execution |
| Prometheus | Metrics collection |
| Grafana | Metrics visualization |
| Fluent Bit | Log collection |
| Alert Rules | Failure detection |
| Alertmanager | Alert management |
| Argo CLI | Workflow diagnostics |
| kubectl | Kubernetes troubleshooting |

## 📈 Advanced Monitoring Opportunities

Additional Argo Workflows metrics worth exploring include:

- `argo_workflows_pods_count` – Useful for investigating workflow pod activity.
- Controller queue-depth metrics – Useful for understanding queued workflow processing and controller workload.

These metrics can help identify workflow bottlenecks, concurrency limitations, and controller performance issues. Verify their availability in the deployed version before building dashboards or alert rules.

## 🚨 Real-World Applications

The skills developed in this lab are valuable for:

- 🏢 Enterprise Kubernetes monitoring.
- 🚀 Production CI/CD pipeline observability.
- ☁️ Cloud-native workflow management.
- 🔍 Centralized application logging.
- 📊 Infrastructure performance monitoring.
- 🚨 Automated failure detection.
- 🔧 Production incident troubleshooting.
- 🤖 DevOps automation monitoring.
- 📦 Containerized application observability.

## 🔮 Future Enhancements

Potential improvements for this observability environment include:

- 📩 Integrating Alertmanager with Slack notifications.
- 📧 Configuring email-based alert notifications.
- 📊 Creating advanced Grafana dashboards.
- 📈 Monitoring workflow execution latency.
- 🔍 Exploring controller queue-depth metrics.
- 📦 Monitoring `argo_workflows_pods_count`.
- 🚨 Creating alerts for workflow failure rates.
- ⚡ Monitoring controller resource utilization.
- 📝 Enhancing centralized log analysis.
- 🔄 Integrating observability into CI/CD pipelines.

## 🏆 Conclusion

Successfully implemented a complete observability pipeline for Argo Workflows v3.5.2 by integrating Prometheus for metrics collection, Grafana for visualization, and Fluent Bit for centralized log collection.

Verified actual controller metrics and Prometheus scrape targets, ensuring that monitoring configurations were backed by real metric emission rather than assumptions.

Practiced systematic troubleshooting by creating three distinct workflow failure scenarios involving resource exhaustion, upstream step failure, and deadline timeout.

Finally, implemented and validated Prometheus alerting rules using confirmed metrics, triggered alerts through real failing workflows, and verified that alerts successfully reached both Prometheus and Alertmanager.

This lab strengthened practical skills in Kubernetes observability, metrics monitoring, centralized logging, alert management, workflow troubleshooting, and production DevOps operations.

**The next step is to connect Alertmanager to real notification channels, build advanced Grafana dashboards, and expand monitoring with controller queue-depth and workflow pod metrics to achieve deeper production-level observability.**

## 👨‍💻 Author

**Hafiz Muhammad Salman**

Cloud DevOps Engineer | Linux Administrator

🔗 **GitHub:** [msalman199](https://github.com/msalman199)

🔗 **LinkedIn:** [Hafiz Muhammad Salman](https://www.linkedin.com/in/hafiz-muhammad-salman-519359350/)

---

⭐ If you find this project useful, don't forget to star the repository!

### 🏷️ Tags

`Argo Workflows` `Prometheus` `Grafana` `Fluent Bit` `Alertmanager` `Kubernetes` `Observability` `Monitoring` `Centralized Logging` `DevOps` `Cloud DevOps` `Linux Administration` `PromQL` `Workflow Troubleshooting` `CI/CD` `Cloud Native`
