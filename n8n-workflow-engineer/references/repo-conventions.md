# Cross-Repo Conventions for n8n Work

## Discovery Checklist

1. Read canonical repo-local codex files.
- `codex/SCRATCHPAD.md`: active breadcrumbs and in-progress context.
- `codex/LESSONS.md`: durable failure-prevention and quirks.
- `codex/RULES.md`: hard constraints.
- `codex/PROJECT_MAP.md`: directory map.
2. Read the curated workflow library and credential profile.
- `docs/workflow-library/credential-profiles.md`
- `docs/workflow-library/catalog.md`
- Internal goldens live in `automations/workflow-library/internal/`.
- Official fallback references live in `automations/workflow-library/official/`.
3. Find workflow export locations.
- Run `rg --files | rg '\.json$'`.
- Group files by project/domain before editing.
4. Find local n8n policy files.
- Read project `README.md`, `docs/`, and workflow-specific notes.
5. Find runtime integration settings.
- Check `.env.example`, ops docs, and workflow notes for credential/variable names.

## Hard Rules

- Set `ignoreCase: false` on legacy If-node condition options.
- Set `caseSensitive: true` on newer If-node condition options.
- Prefer credential-backed integrations over raw API keys in code.
- For new workflows in this repo, default to the owner profile marked as default in `docs/workflow-library/credential-profiles.md`.
- Preserve credential names already present in trusted internal workflows unless the task explicitly asks for normalization.
- Keep Slack URL verification handling before signature verification in gateway flows unless local docs explicitly require another proven order.
- Keep workflow JSON valid and importable after every edit.

## Edit Guardrails

- Preserve node names referenced from expressions.
- Quote paths with spaces when using shell commands on workflow files.
- Prefer `jq` validation plus focused `jq`/`rg` re-checks after patching.
- Prefer curated internal goldens before official templates when choosing a design reference.
- Treat official templates as pattern references, not direct copies.
- Treat standalone and gateway variants as different artifacts unless the user explicitly asks to merge them.

## Validation Checklist

1. Run `jq empty` on each changed workflow export.
2. Run `scripts/check_if_case_policy.py` on changed workflows.
3. Confirm required credentials and variables are explicitly listed in handoff notes.
4. Confirm import order and trigger wiring when gateway processor architecture is involved.
