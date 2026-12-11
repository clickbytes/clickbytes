"""Print the self-contained assignment for one graph-plan node."""

import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("node", help="Task ID, for example P00.01.1.spec")
    args = parser.parse_args()
    path = Path(__file__).with_name("graph-plan.json")
    graph = json.loads(path.read_text(encoding="utf-8"))
    nodes = {node["id"]: node for node in graph["nodes"]}
    if args.node not in nodes:
        parser.error(f"Unknown task ID: {args.node}")
    task = nodes[args.node]
    packet = {
        "assignment": task,
        "model_ceiling": graph["model_ceiling"],
        "source": graph["source"],
        "source_sections": graph["phase_reading"][task["id"].split(".")[0]],
        "dispatch": graph["dispatch"],
        "inputs": {key: nodes[key]["output"] for key in task["depends_on"]},
    }
    if "condition" in task:
        packet["execution_rule"] = graph["conditional_execution"][task["condition"]]
    if task["id"].endswith(".spec"):
        work = nodes[task["id"].removesuffix(".spec") + ".work"]
        packet["planned_measurement"] = {
            "task": work["task"],
            "required_result": work["accept"],
        }
    if task["id"].endswith(".check"):
        group = task["id"].removesuffix(".check")
        spec = nodes[group + ".spec"]
        work = nodes[group + ".work"]
        packet["review_against"] = {
            "frozen_specification": spec["output"],
            "required_result": work["accept"],
            "worker_report": work["output"],
        }
    print(json.dumps(packet, indent=2))


if __name__ == "__main__":
    main()
