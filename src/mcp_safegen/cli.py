from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


HTTP_METHODS = {"get", "post", "put", "patch", "delete"}
WRITE_WORDS = {"create", "update", "patch", "set", "send", "post", "publish"}
DELETE_WORDS = {"delete", "remove", "revoke", "destroy"}
MONEY_WORDS = {"charge", "refund", "transfer", "payment", "invoice"}
PRIVATE_WORDS = {"export", "download", "users", "secrets", "tokens"}
READ_POST_WORDS = {"search", "validate", "preview", "estimate", "query"}


def load_openapi(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() in {".yaml", ".yml"}:
        raise SystemExit("YAML input is planned, but this MVP supports JSON OpenAPI files only.")
    return json.loads(text)


def snake_case(value: str) -> str:
    value = re.sub(r"[^a-zA-Z0-9]+", "_", value)
    value = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", value)
    return value.strip("_").lower()


def operation_text(method: str, path: str, operation: dict[str, Any]) -> str:
    parts = [
        method,
        path,
        str(operation.get("operationId", "")),
        str(operation.get("summary", "")),
        str(operation.get("description", "")),
    ]
    return " ".join(parts).lower()


def risk_for(method: str, path: str, operation: dict[str, Any]) -> str:
    text = operation_text(method, path, operation)
    words = set(re.findall(r"[a-z0-9]+", text))

    if words & MONEY_WORDS:
        return "moves_money"
    if method == "delete" or words & DELETE_WORDS:
        return "deletes_data"
    if words & PRIVATE_WORDS:
        return "exposes_private_data"
    if "email" in words or "message" in words or "notify" in words or "alert" in words:
        return "sends_message"
    if method in {"post", "put", "patch"} or words & WRITE_WORDS:
        if words & READ_POST_WORDS:
            return "read_only"
        return "writes_data"
    return "read_only"


def decision_for(risk: str, prune: str) -> str:
    if risk in {"moves_money", "deletes_data"}:
        return "exclude_by_default"
    if prune == "read-only" and risk != "read_only":
        return "exclude_by_policy"
    if risk == "read_only":
        return "generate"
    return "generate_with_confirmation"


def score_tool(name: str, operation: dict[str, Any], risk: str) -> int:
    score = 0
    if name and len(name) <= 48:
        score += 2
    if operation.get("summary") or operation.get("description"):
        score += 2
    if "parameters" in operation or "requestBody" in operation or risk == "read_only":
        score += 2
    if risk == "read_only":
        score += 2
    elif risk in {"writes_data", "sends_message", "exposes_private_data"}:
        score += 1
    if "responses" in operation:
        score += 2
    return min(score, 10)


def iter_operations(spec: dict[str, Any]) -> list[dict[str, Any]]:
    tools = []
    for path, path_item in spec.get("paths", {}).items():
        for method, operation in path_item.items():
            method_l = method.lower()
            if method_l not in HTTP_METHODS:
                continue
            op_id = operation.get("operationId") or f"{method_l}_{path}"
            name = snake_case(op_id)
            risk = risk_for(method_l, path, operation)
            tools.append(
                {
                    "name": name,
                    "method": method_l.upper(),
                    "path": path,
                    "risk": risk,
                    "score": score_tool(name, operation, risk),
                    "operation": operation,
                }
            )
    return tools


def cmd_inspect(args: argparse.Namespace) -> int:
    source = Path(args.openapi)
    spec = load_openapi(source)
    tools = iter_operations(spec)

    report_tools = []
    warnings = []
    for tool in tools:
        decision = decision_for(tool["risk"], args.prune)
        report_tools.append(
            {
                "name": tool["name"],
                "method": tool["method"],
                "path": tool["path"],
                "risk": tool["risk"],
                "score": tool["score"],
                "decision": decision,
            }
        )
        if tool["risk"] != "read_only":
            warnings.append(f"{tool['method']} {tool['path']} is {tool['risk']} and needs review.")
        if tool["score"] < 7:
            warnings.append(f"{tool['name']} scored below 7 and needs a better description.")

    report = {
        "server": args.name or spec.get("info", {}).get("title", source.stem),
        "source": str(source),
        "generated_tools": report_tools,
        "warnings": warnings,
    }

    text = json.dumps(report, indent=2)
    if args.output:
        Path(args.output).write_text(text + "\n", encoding="utf-8")
        print(f"Wrote {args.output}")
    else:
        print(text)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="mcp-safegen")
    subparsers = parser.add_subparsers(dest="command", required=True)

    inspect_parser = subparsers.add_parser("inspect", help="Inspect an OpenAPI JSON file and score generated tools")
    inspect_parser.add_argument("openapi", help="Path to OpenAPI JSON file")
    inspect_parser.add_argument("--name", help="Server name")
    inspect_parser.add_argument("--prune", choices=["none", "read-only", "read-mostly"], default="read-mostly")
    inspect_parser.add_argument("--output", "-o", help="Write report JSON")
    inspect_parser.set_defaults(func=cmd_inspect)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())

