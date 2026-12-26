#!/usr/bin/env python3
"""Build single-file index.html from src/template.html and src/data/*.json."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEMPLATE_PATH = ROOT / "src" / "template.html"
ITEMS_PATH = ROOT / "src" / "data" / "items.json"
BUILDS_PATH = ROOT / "src" / "data" / "builds.json"
OUTPUT_PATH = ROOT / "index.html"

PLACEHOLDER = "/*__DATA_JSON__*/"
EXPECTED_STORAGE_KEY = "mcd2_owned_v1"


def validate_data(items: list[dict], builds: list[dict], template: str) -> None:
    if template.count(PLACEHOLDER) != 1:
        raise ValueError(
            f"Expected exactly 1 occurrence of {PLACEHOLDER!r} in {TEMPLATE_PATH}, "
            f"found {template.count(PLACEHOLDER)}."
        )
    if EXPECTED_STORAGE_KEY not in template:
        raise ValueError(
            f"Required localStorage key {EXPECTED_STORAGE_KEY!r} not found in {TEMPLATE_PATH}."
        )
    if not isinstance(items, list) or not items:
        raise ValueError("items.json must be a non-empty JSON array.")
    if not isinstance(builds, list):
        raise ValueError("builds.json must be a JSON array.")

    seen_ids: set[str] = set()
    for idx, item in enumerate(items):
        item_id = item.get("id")
        if not item_id or not isinstance(item_id, str):
            raise ValueError(f"Item at index {idx} is missing a valid string 'id'.")
        if item_id in seen_ids:
            raise ValueError(f"Duplicate item id detected: {item_id!r}.")
        seen_ids.add(item_id)


def build() -> int:
    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    items = json.loads(ITEMS_PATH.read_text(encoding="utf-8"))
    builds = json.loads(BUILDS_PATH.read_text(encoding="utf-8"))

    validate_data(items, builds, template)

    data = {"items": items, "builds": builds}
    data_json = json.dumps(data, ensure_ascii=False)
    # Prevent accidental script tag termination if raw "</script" ever appears in data.
    if "</script" in data_json.lower():
        data_json = data_json.replace("</", "<\\/")

    output = template.replace(PLACEHOLDER, data_json, 1)
    OUTPUT_PATH.write_text(output, encoding="utf-8")

    byte_size = OUTPUT_PATH.stat().st_size
    print(
        f"Built {OUTPUT_PATH.name}: {len(items)} items, {len(builds)} builds "
        f"({byte_size:,} bytes)"
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(build())
    except Exception as exc:
        print(f"Build failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
