# Slack Events Gateway Pattern

## Architecture Roles

- One gateway workflow that receives Slack Events API requests.
- One or more callable processor workflows for domain logic (examples: bug intake, invoice intake).
- Optional standalone variants for teams not using centralized ingress.

## Expected Behavior

- Verify Slack signature with `SLACK_SIGNING_SECRET`.
- Handle `url_verification` challenge.
- Return HTTP 200 quickly for callbacks.
- Route events:
- `bug`: channel message in `SLACK_CHANNEL_ID`
- `payroll`: DM with PDF attachment
- `ignore`: everything else
- Drop Slack retries and duplicate `event_id` values.

## Canonical URL Verification Order

1. `Slack Events Webhook`
2. `Is URL Verification?`
3. True -> `Respond URL Verification`
4. False -> `Verify Slack Signature`
5. Continue to route/ack

Use these expressions:
- URL verification type:
`={{ $('Slack Events Webhook').first().json.body.type }}`
- Challenge response:
`={{ $('Slack Events Webhook').first().json.body.challenge }}`

## Typical Variables

- `SLACK_SIGNING_SECRET`
- Route-specific selectors (example: channel/user IDs)
- Workflow IDs or names for downstream processors
- Bot/API tokens only when a credential abstraction is unavailable

## Acceptance Tests

1. `url_verification` returns challenge text with HTTP 200.
2. Channel message matching route criteria reaches the expected processor.
3. DM with attachment matching route criteria reaches the expected processor.
4. Slack retry replay is dropped.
5. Unmatched events route to `ignore`.
