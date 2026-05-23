# Safety Model

OpenAPI specs often describe APIs for humans, SDKs, and web apps. Agents need a different view.

## Risk classes

| Risk | Examples | Default behavior |
| --- | --- | --- |
| Read-only | list, get, search | Generate normally. |
| Writes data | create, update, patch | Require confirmation wrapper. |
| Deletes data | delete, remove, revoke | Exclude unless explicitly allowed. |
| Sends messages | email, post, comment, notify | Require confirmation and preview. |
| Moves money | charge, refund, transfer | Exclude by default. |
| Exposes private data | export, download, list users | Require explicit scope and warning. |

## Pruning modes

### `read-only`

Only generate `GET` operations unless an allowlist is provided.

### `read-mostly`

Generate `GET` operations and low-risk `POST` operations that are semantically search, validate, preview, or estimate.

### `custom`

Use a local policy file:

```json
{
  "allow": ["GET /repos/{owner}/{repo}", "GET /search/issues"],
  "confirm": ["POST /repos/{owner}/{repo}/issues"],
  "deny": ["DELETE *"]
}
```

## Non-goals

- This is not a sandbox.
- This is not a proof of API safety.
- This does not replace API permission design.
- This does not guarantee that a model will use tools correctly.

