#!/usr/bin/env python3
"""
Check n8n If-node case policy in workflow JSON exports.

Policy:
- Legacy option key `ignoreCase` must be false.
- Newer option key `caseSensitive` must be true.
"""

import argparse
import json
from pathlib import Path
from typing import Iterable, List, Tuple


Violation = Tuple[Path, str, str]


def iter_json_files(paths: Iterable[str]) -> List[Path]:
    found: List[Path] = []
    for raw_path in paths:
        path = Path(raw_path)
        if path.is_file() and path.suffix.lower() == ".json":
            found.append(path)
            continue
        if path.is_dir():
            found.extend(sorted(path.rglob("*.json")))
    return found


def check_workflow(path: Path) -> List[Violation]:
    violations: List[Violation] = []
    try:
        content = json.loads(path.read_text())
    except Exception as exc:
        return [(path, "<file>", f"invalid_json: {exc}")]

    nodes = content.get("nodes")
    if not isinstance(nodes, list):
        return []

    for node in nodes:
        if not isinstance(node, dict):
            continue
        if node.get("type") != "n8n-nodes-base.if":
            continue

        node_name = str(node.get("name", "<unnamed-if>"))
        parameters = node.get("parameters") or {}
        conditions = parameters.get("conditions") or {}
        options = conditions.get("options") or {}

        if not isinstance(options, dict):
            violations.append((path, node_name, "missing_conditions_options"))
            continue

        if "ignoreCase" in options:
            if options["ignoreCase"] is not False:
                violations.append((path, node_name, f"ignoreCase={options['ignoreCase']!r}"))
            continue

        if "caseSensitive" in options:
            if options["caseSensitive"] is not True:
                violations.append((path, node_name, f"caseSensitive={options['caseSensitive']!r}"))
            continue

        violations.append((path, node_name, "missing_ignoreCase_or_caseSensitive"))

    return violations


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate n8n If-node case policy.")
    parser.add_argument(
        "paths",
        nargs="+",
        help="Workflow JSON file(s) and/or directories to scan",
    )
    args = parser.parse_args()

    json_files = iter_json_files(args.paths)
    if not json_files:
        print("No JSON files found in provided paths.")
        return 1

    all_violations: List[Violation] = []
    for workflow_path in json_files:
        all_violations.extend(check_workflow(workflow_path))

    if not all_violations:
        print(f"Policy check passed across {len(json_files)} JSON file(s).")
        return 0

    print(f"Policy violations found: {len(all_violations)}")
    for file_path, node_name, detail in all_violations:
        print(f"- {file_path}: node='{node_name}' detail={detail}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
