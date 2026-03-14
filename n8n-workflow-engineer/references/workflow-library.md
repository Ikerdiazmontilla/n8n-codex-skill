# Workflow Library Usage

## Precedence

1. Read `docs/workflow-library/credential-profiles.md`.
2. Read `docs/workflow-library/catalog.md`.
3. Match the task to a curated internal snapshot in `automations/workflow-library/internal/`.
4. Read the paired note in `docs/workflow-library/`.
5. Only if there is no strong internal match, consult `automations/workflow-library/official/`.

## Credential-profile behavior

- Default to the owner profile marked as default in `credential-profiles.md`.
- If the task explicitly targets another documented owner profile, use that profile instead.
- Preserve credential names already present in trusted internal workflows unless the user explicitly asks for normalization.
- Prefer credential-backed nodes over raw API key variables.

## Internal v1 goldens

- Slack ingress or gateway routing flows
- File intake, validation, and archive flows
- Notification and digest flows
- Owner-specific domain flows such as payroll, marketing, or bug intake

## Explicit exclusions

- Exclude workflows that are non-functional, deprecated, or unclear duplicates.
- Keep deprecated or compatibility-only exports out of the curated goldens unless there is a specific reason to preserve them as references.

## Official reference policy

- Official templates are fallback pattern references only.
- Do not copy AI-heavy official templates blindly into deterministic webhook routing.
- Snapshot updates are manual; do not browse for fresh templates during normal workflow-building tasks unless the user explicitly asks to refresh the corpus.
