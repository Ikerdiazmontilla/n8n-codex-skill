# n8n Codex Skill

Portable Codex skill for building, reviewing, and troubleshooting n8n workflow JSON with a repo-local workflow library and owner-specific credential profiles.

## Contents

- `n8n-workflow-engineer/`: the installable Codex skill
- `README.md`: install and setup instructions

## Install in Codex

Clone the repo:

```bash
git clone git@github.com:Ikerdiazmontilla/n8n-codex-skill.git
cd n8n-codex-skill
```

Install the skill into Codex:

```bash
cp -R n8n-workflow-engineer ~/.codex/skills/
```

Validate the installed skill:

```bash
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py \
  ~/.codex/skills/n8n-workflow-engineer
```

## How Nathan should set it up in his repo

The skill is portable, but Nathan's repo needs the repo-local files that the skill expects.

Create this structure in Nathan's repo:

```text
codex/
codex/tmp/
automations/workflow-library/internal/
automations/workflow-library/official/
docs/workflow-library/
```

Add the standard Codex memory files:

- `codex/SCRATCHPAD.md`
- `codex/LESSONS.md`
- `codex/RULES.md`
- `codex/PROJECT_MAP.md`

Add these workflow-library docs:

- `docs/workflow-library/credential-profiles.md`
- `docs/workflow-library/catalog.md`

## Minimal Nathan setup

In `docs/workflow-library/credential-profiles.md`, Nathan should:

1. Set `Nathan` as the default owner profile.
2. Replace the placeholder credential names with his real credential names.
3. Add only the variables his workflows actually use.

In `docs/workflow-library/catalog.md`, Nathan should:

1. List his curated internal workflows.
2. Add one paired note per workflow in `docs/workflow-library/`.
3. Keep only working, trusted workflows as goldens.

Then Nathan should copy his working marketing workflows into:

- `automations/workflow-library/internal/`

And add one paired note per workflow in:

- `docs/workflow-library/`

## Minimal starter example for Nathan

`docs/workflow-library/credential-profiles.md`

```md
# Credential Profiles

Default owner profile: Nathan

## Nathan profile mappings

| Canonical slot | Preferred `Nathan` credential name | Legacy aliases | Current usage references |
| --- | --- | --- | --- |
| `slack_http_header_auth` | `Nathan Slack` | none documented | add workflow paths here |
| `google_sheets_oauth2` | `Nathan Sheets` | none documented | add workflow paths here |
```

`docs/workflow-library/catalog.md`

```md
# Workflow Library Catalog

- Default owner profile: Nathan
- Internal goldens below are Nathan marketing workflows.

## Internal goldens

| Problem shape | JSON snapshot | Paired note |
| --- | --- | --- |
| Campaign reporting | `automations/workflow-library/internal/marketing-campaign-report.json` | `docs/workflow-library/marketing-campaign-report.md` |
```

## Using the skill

In Codex, invoke:

```text
$n8n-workflow-engineer
```

Good prompts:

- `Use $n8n-workflow-engineer to review this Slack gateway workflow`
- `Use $n8n-workflow-engineer to build a Nathan marketing workflow from scratch`
- `Use $n8n-workflow-engineer to normalize this workflow to Nathan credentials`

## Update flow

Pull the repo and copy the skill again:

```bash
git pull
rsync -a n8n-workflow-engineer/ ~/.codex/skills/n8n-workflow-engineer/
```
