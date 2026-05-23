# MCP Tool Quality Rubric

Generated MCP tools should be safe, small, and obvious to use.

## Scoring dimensions

| Dimension | Question | Score |
| --- | --- | --- |
| Naming | Can the agent infer the action from the tool name? | 0-2 |
| Description | Does the description say when to use and not use it? | 0-2 |
| Inputs | Are required parameters obvious and typed? | 0-2 |
| Safety | Are destructive actions marked and guarded? | 0-2 |
| Testability | Can the tool be tested without real credentials? | 0-2 |

## Risk tags

- `read_only`
- `writes_data`
- `deletes_data`
- `sends_message`
- `moves_money`
- `exposes_private_data`
- `requires_confirmation`

## Generation rule

If a generated tool scores below 7 out of 10, the CLI should warn before writing the server.

