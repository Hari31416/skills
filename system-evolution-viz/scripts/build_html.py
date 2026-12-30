#!/usr/bin/env python3
"""Bundle an evolution data.json and HTML template into a standalone single-file index.html."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="Build standalone evolution observatory HTML.")
    parser.add_argument("--data", type=Path, required=True, help="Path to extracted data.json")
    parser.add_argument(
        "--template",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "assets" / "observatory-template.html",
        help="Path to HTML template containing __DATA_JSON__",
    )
    parser.add_argument("--out", type=Path, required=True, help="Output HTML file path")
    args = parser.parse_args()

    raw = args.data.read_text(encoding="utf-8")
    # Validate JSON before embedding
    parsed = json.loads(raw)
    if "nodes" not in parsed or "snapshots" not in parsed or "chapters" not in parsed:
        raise SystemExit("data.json must include 'nodes', 'snapshots', and 'chapters'.")

    safe_json = json.dumps(parsed, separators=(",", ":")).replace("</", "<\\/")
    template = args.template.read_text(encoding="utf-8")
    if "__DATA_JSON__" not in template:
        raise SystemExit("Template is missing __DATA_JSON__ placeholder.")

    html = template.replace("__DATA_JSON__", safe_json)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(html, encoding="utf-8")
    print(f"Built {args.out} ({len(html) / 1024:.1f} KiB)")


if __name__ == "__main__":
    main()
