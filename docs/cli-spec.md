# CLI Spec

`mcp-safegen` should start as a small generator with one strong promise:

Generate a small, reviewed MCP tool catalog instead of blindly exposing every API endpoint.

## Commands

### `mcp-safegen init`

```bash
mcp-safegen init ./openapi.json --name github-lite --out ./mcp-github-lite
```

Creates a project from an OpenAPI spec.

Options:

| Option | Purpose |
| --- | --- |
| `--name` | Generated server name. |
| `--out` | Output directory. |
| `--transport` | `stdio` first, HTTP later. |
| `--auth` | `none`, `token`, or `oauth`. |
| `--prune` | `none`, `read-only`, `read-mostly`, or `custom`. |
| `--dry-run` | Print planned tools without writing files. |

### `mcp-safegen inspect`

```bash
mcp-safegen inspect ./openapi.json
```

Prints endpoint inventory:

- method
- path
- operation id
- risk tag
- generated tool name
- required auth
- generated description score

### `mcp-safegen score`

```bash
mcp-safegen score ./generated-server/tool-report.json
```

Scores tool catalog quality using the rubric in [tool-quality-rubric.md](tool-quality-rubric.md).

## First release rule

Only support `stdio` and TypeScript output at first. Make the small path excellent before adding more transports.

