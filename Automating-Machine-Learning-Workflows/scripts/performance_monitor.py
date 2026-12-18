#!/usr/bin/env python3
import subprocess
import json
import time
import sys
from datetime import datetime

class WorkflowPerformanceMonitor:
    def __init__(self, namespace="argo"):
        self.namespace = namespace

    def get_workflow_list(self):
        """Return a list of workflow names currently known to Argo"""
        try:
            result = subprocess.run(
                ["argo", "list", "-n", self.namespace, "--output", "name"],
                capture_output=True, text=True, check=True
            )
            names = [line.strip() for line in result.stdout.splitlines() if line.strip()]
            return names
        except subprocess.CalledProcessError as e:
            print(f"Error listing workflows: {e.stderr}")
            return []

    def get_workflow_status(self, workflow_name):
        """Get full workflow status as a parsed JSON object"""
        try:
            result = subprocess.run(
                ["argo", "get", workflow_name, "-n", self.namespace, "-o", "json"],
                capture_output=True, text=True, check=True
            )
            return json.loads(result.stdout)
        except subprocess.CalledProcessError as e:
            print(f"Error getting workflow status: {e.stderr}")
            return None
        except json.JSONDecodeError as e:
            print(f"Error parsing workflow JSON: {e}")
            return None

    def parse_timestamp(self, ts_string):
        """Parse an RFC3339 timestamp string returned by the Kubernetes API"""
        if not ts_string:
            return None
        try:
            return datetime.strptime(ts_string, "%Y-%m-%dT%H:%M:%SZ")
        except ValueError:
            return None

    def calculate_duration(self, started_at, finished_at):
        """Calculate duration in seconds between two RFC3339 timestamps"""
        start = self.parse_timestamp(started_at)
        end = self.parse_timestamp(finished_at)
        if start and end:
            return (end - start).total_seconds()
        return None

    def collect_metrics(self, workflow_data):
        """Extract per-step and overall metrics from a workflow status object"""
        status = workflow_data.get("status", {})
        metadata = workflow_data.get("metadata", {})

        overall_duration = self.calculate_duration(
            status.get("startedAt"), status.get("finishedAt")
        )

        step_metrics = []
        nodes = status.get("nodes", {})
        for node_id, node in nodes.items():
            node_type = node.get("type", "")
            if node_type != "Pod":
                continue
            step_duration = self.calculate_duration(
                node.get("startedAt"), node.get("finishedAt")
            )
            step_metrics.append({
                "name": node.get("displayName", node.get("name", "unknown")),
                "phase": node.get("phase", "Unknown"),
                "started_at": node.get("startedAt"),
                "finished_at": node.get("finishedAt"),
                "duration_seconds": step_duration
            })

        metrics = {
            "workflow_name": metadata.get("name", "unknown"),
            "overall_phase": status.get("phase", "Unknown"),
            "overall_duration_seconds": overall_duration,
            "steps": step_metrics
        }
        return metrics

    def print_metrics(self, metrics):
        """Print a human-readable summary of collected metrics"""
        print("=" * 60)
        print(f"Workflow: {metrics['workflow_name']}")
        print(f"Overall Phase: {metrics['overall_phase']}")
        duration = metrics["overall_duration_seconds"]
        if duration is not None:
            print(f"Overall Duration: {duration:.2f} seconds")
        else:
            print("Overall Duration: in progress")
        print("-" * 60)
        print("Step Details:")
        for step in metrics["steps"]:
            duration_str = (
                f"{step['duration_seconds']:.2f}s"
                if step["duration_seconds"] is not None
                else "in progress"
            )
            print(f"  - {step['name']}: {step['phase']} ({duration_str})")
        print("=" * 60)

    def save_metrics(self, metrics, output_file="workflow_metrics.json"):
        """Persist collected metrics to a JSON file"""
        with open(output_file, "w") as f:
            json.dump(metrics, f, indent=2)
        print(f"Metrics saved to {output_file}")

    def monitor_until_complete(self, workflow_name, poll_interval=10, timeout=600):
        """Poll a workflow until it reaches a terminal phase or timeout is hit"""
        terminal_phases = {"Succeeded", "Failed", "Error"}
        elapsed = 0

        while elapsed <= timeout:
            workflow_data = self.get_workflow_status(workflow_name)
            if not workflow_data:
                print("Unable to retrieve workflow status; retrying...")
                time.sleep(poll_interval)
                elapsed += poll_interval
                continue

            metrics = self.collect_metrics(workflow_data)
            self.print_metrics(metrics)

            if metrics["overall_phase"] in terminal_phases:
                self.save_metrics(metrics)
                return metrics

            time.sleep(poll_interval)
            elapsed += poll_interval

        print(f"Timed out after {timeout} seconds waiting for workflow completion")
        return None


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 performance_monitor.py <workflow_name> [--list]")
        print("       python3 performance_monitor.py --list")
        sys.exit(1)

    monitor = WorkflowPerformanceMonitor(namespace="argo")

    if sys.argv[1] == "--list":
        workflows = monitor.get_workflow_list()
        print("Known workflows:")
        for name in workflows:
            print(f"  - {name}")
        sys.exit(0)

    workflow_name = sys.argv[1]
    result = monitor.monitor_until_complete(workflow_name, poll_interval=10, timeout=300)

    if result is None:
        sys.exit(1)
    elif result["overall_phase"] != "Succeeded":
        sys.exit(1)
    else:
        sys.exit(0)


if __name__ == "__main__":
    main()
