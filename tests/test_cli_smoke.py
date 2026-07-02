from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_inspect_weather_example() -> None:
    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "src" / "mcp_safegen" / "cli.py"),
            "inspect",
            "examples/weather-lite.openapi.json",
            "--name",
            "weather-lite",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=True,
    )
    report = json.loads(result.stdout)
    assert report["server"] == "weather-lite"
    assert report["generated_tools"][0]["name"] == "get_forecast"
    assert report["generated_tools"][0]["risk"] == "read_only"
    assert report["generated_tools"][1]["decision"] == "generate_with_confirmation"


def test_inspect_xquik_social_example() -> None:
    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "src" / "mcp_safegen" / "cli.py"),
            "inspect",
            "examples/xquik-social.openapi.json",
            "--name",
            "xquik-social",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=True,
    )
    report = json.loads(result.stdout)
    assert report["server"] == "xquik-social"
    assert report["generated_tools"][0]["name"] == "search_tweets"
    assert report["generated_tools"][0]["risk"] == "read_only"
    assert report["generated_tools"][0]["decision"] == "generate"
    assert report["generated_tools"][1]["name"] == "compose_tweet"
    assert report["generated_tools"][1]["risk"] == "writes_data"
    assert report["generated_tools"][1]["decision"] == "generate_with_confirmation"
