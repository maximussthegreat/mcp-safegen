# mcp-safegen

> Generate safer MCP servers from OpenAPI specs without flooding your agent with bad tools.

Most OpenAPI-to-MCP generators focus on "turn every endpoint into a tool." That is useful, but it can create noisy tool catalogs, unsafe defaults, and vague tool descriptions that confuse agents.

`mcp-safegen` is a planned CLI for generating MCP servers with:

- endpoint pruning
- safer auth templates
- explicit destructive-action guards
- tool description scoring
- generated tests
- MCP Registry metadata

## Planned demo

```bash
python -m pip install -e .
mcp-safegen inspect examples/weather-lite.openapi.json --name weather-lite
```

The examples also include `examples/xquik-social.openapi.json`, which exercises a read-only search endpoint and an authenticated compose endpoint from a real OpenAPI 3.1 spec.

Generated output:

```text
mcp-github-lite/
  src/server.ts
  src/tools/
  tests/
  Dockerfile
  server.json
  README.md
```

Example inspection output:

```json
{
  "server": "weather-lite",
  "generated_tools": [
    {
      "name": "get_forecast",
      "risk": "read_only",
      "score": 9,
      "decision": "generate"
    },
    {
      "name": "create_weather_alert",
      "risk": "sends_message",
      "score": 7,
      "decision": "generate_with_confirmation"
    }
  ]
}
```

## Differentiator

Agents do not need every endpoint. They need a small set of safe, well-described tools.

`mcp-safegen` should ask:

- Is this endpoint useful to an agent?
- Is it destructive?
- Does it need confirmation?
- Does the generated tool name make sense?
- Are required parameters obvious?
- Can the tool be tested without real credentials?

## Planned features

- OpenAPI 3.x input
- TypeScript MCP server output
- Python MCP server output later
- OAuth and token auth templates
- dry-run wrappers for risky endpoints
- generated test fixtures
- `server.json` generation for MCP Registry submission
- tool catalog quality report

## What this is not

- Not a general API SDK generator.
- Not a security guarantee.
- Not a reason to expose private APIs without review.
- Not a replacement for human permission design.

## License

MIT
