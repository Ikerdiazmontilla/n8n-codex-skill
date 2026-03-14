# Invoice/Payroll Workflow Patterns

## Typical Workflow Roles

- Reminder workflow (collect missing invoices/documents).
- Intake + validation workflow (often Slack/file-triggered).
- Status notification workflow (payment/result communications).
- Owner/operator digest workflow.

## Reliability Patterns

- Use a dedicated `HTTP Request` node for Slack private file download.
- Use Slack credential auth (`httpHeaderAuth`) for file calls.
- Return file response as binary field `invoice_pdf`.
- Avoid manual PDF binary assembly in Code nodes when possible.

## Parsing and Validation Patterns

- Parse Gemini output defensively; tolerate markdown code fences.
- Keep JSON extraction fallback when model output drifts.
- Fail clearly when invoice file content is not valid PDF.

## Notification and Idempotency Patterns

- In payment notifier flow, update `last_payment_status_notified` only after confirmed Slack API success (`ok=true`).
- Do not mark notification state on failed outbound API responses.

## Time and Config Patterns

- Use `ops_timezone` (or `OPS_TIMEZONE`) for month fallback logic.
- Avoid pure UTC default behavior when local month boundaries matter.
- Keep config-sheet keys and variable names aligned with workflow expectations.

## Credentials and Variables

- Prefer credentials for Slack, Google, and Gemini integrations.
- Keep variable requirements explicit in handoff notes when changing workflow behavior.
