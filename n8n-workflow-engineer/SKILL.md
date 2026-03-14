---
name: n8n-workflow-engineer
description: Build, modify, review, and troubleshoot n8n workflow exports (`.json`) across repositories, with emphasis on Slack event ingestion, gateway routing, file-processing automations, and policy-safe changes. Use when Codex must add or rewire nodes, migrate standalone flows to gateway processors, enforce credential-first and If-node case policies, validate import-ready workflow JSON, or diagnose execution issues.
---

# N8n Workflow Engineer

## Overview

Implement and harden n8n workflow JSON with repository-aware conventions and guardrails.
Minimize regressions by validating structure, expression references, and policy compliance before handoff.

## Execution Workflow

1. Load repo-local memory and rules first.
- If the repo already has `codex/`, read `codex/SCRATCHPAD.md`, `codex/LESSONS.md`, `codex/RULES.md`, and `codex/PROJECT_MAP.md`.
- If the repo does not have `codex/`, create the standard files before doing substantial workflow work.
- Use `codex/tmp/` only for temporary helper files and delete them after task completion.

2. Load the repo-local workflow library before planning edits.
- Read `docs/workflow-library/credential-profiles.md`.
- Read `docs/workflow-library/catalog.md`.
- Find the closest internal curated workflow JSON under `automations/workflow-library/internal/`.
- Read the paired note in `docs/workflow-library/` before copying patterns.
- For new workflows in this repo, use the owner profile marked as default in `docs/workflow-library/credential-profiles.md`.
- If the user explicitly names another documented owner profile, switch to that profile.
- If editing a trusted existing workflow, preserve the credential names already present unless the user explicitly asks for normalization.

3. Discover local conventions around the target workflow.
- Locate workflow exports with `rg --files | rg '\.json$'`.
- Read n8n project docs and workflow notes for runtime conventions.
- Identify credential and variable names from local docs or `.env.example` files.

4. Use curated official references only to fill gaps.
- If no strong internal match exists, consult `automations/workflow-library/official/`.
- Read the paired official note in `docs/workflow-library/`.
- Treat official templates as pattern references, not direct templates to clone blindly.

5. Pick the architecture mode before edits.
- Prefer gateway-processor architecture for Slack Events flows unless the user requests standalone ingestion.
- Use `references/slack-events-gateway.md` for canonical order and routing behavior.

6. Apply safe editing patterns.
- Preserve node names referenced by expressions to avoid runtime lookup failures.
- Prefer credential-backed integrations over inline API keys.
- Prefer the selected owner profile credential names from `docs/workflow-library/credential-profiles.md` when creating new workflows in this repo.
- For Slack private files, use dedicated HTTP download nodes and keep binary handoff explicit.

7. Validate every changed workflow export before finishing.
- Run `jq empty <workflow.json>` on each modified JSON file.
- Run `scripts/check_if_case_policy.py <workflow-or-dir>` after editing If-node logic.
- Re-open affected nodes with `jq` or `rg` and verify key expressions verbatim.

8. Provide operational handoff details.
- List required variables and credentials for any new/changed route.
- Note which curated internal or official references informed the implementation.
- Provide a short acceptance test matrix for the updated behavior.

## Reference Files

- `references/repo-conventions.md`
Use for cross-repo discovery, standards, and edit guardrails.

- `references/workflow-library.md`
Use for library precedence, default credential-profile behavior, and v1 exclusions.

- `references/slack-events-gateway.md`
Use when editing Slack Events ingress/gateway routing and URL verification.

- `references/payroll-patterns.md`
Use when editing invoice-intake/payroll notification style workflows.

- `codex/SCRATCHPAD.md`
Read/write during work; keep concise and move permanent insights out after completion.

- `codex/LESSONS.md`
Append failures with cause/prevention and successful non-obvious patterns.

- `codex/RULES.md`
Treat as non-negotiable implementation constraints.

- `codex/PROJECT_MAP.md`
Use for fast directory orientation before changes.

- `docs/workflow-library/catalog.md`
Use to find the closest internal or official workflow reference before editing.

- `docs/workflow-library/credential-profiles.md`
Use to select canonical credential and variable names; default to the repo's documented default owner profile unless the task explicitly targets another documented owner profile.

Load only the reference needed for the active task.

## Script Tools

- `scripts/check_if_case_policy.py`
Scan n8n workflow exports and fail when an If node does not follow policy:
- Legacy format: `ignoreCase` must be `false`.
- Newer format: `caseSensitive` must be `true`.
