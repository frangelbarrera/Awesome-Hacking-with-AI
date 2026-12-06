#!/usr/bin/env python3
"""Export the unified Markdown resource catalog to its JSON artifact."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = [
    ROOT / "docs" / "RESOURCE_CATALOG.md",
    ROOT / "docs" / "RESOURCE_CATALOG_SUPPLEMENT.md",
]
OUTPUT = ROOT / "docs" / "resource-catalog.json"
HEADERS = [
    "Resource",
    "Type",
    "Maintainer / source",
    "Maturity",
    "License / conditions",
    "Status",
    "Last reviewed",
    "Effects",
    "Evidence",
    "Usage limits",
]
FIELDS = [
    "type",
    "maintainer_source",
    "maturity",
    "license_conditions",
    "status",
    "last_reviewed",
    "effects",
    "evidence",
    "usage_limits",
]
LINK = __import__("re").compile(r"\[([^\]]+)\]\((https?://[^)]+)\)")


def parse_cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().split("|")[1:-1]]


def parse_table(source: Path, heading: str, header: list[str], rows: list[str]) -> list[dict]:
    if header != HEADERS:
        raise ValueError(
            f"{source.relative_to(ROOT)} / {heading}: unexpected catalog header: "
            + " | ".join(header)
        )

    entries = []
    for row_number, row in enumerate(rows, start=1):
        cells = parse_cells(row)
        if len(cells) != len(HEADERS):
            raise ValueError(
                f"{source.relative_to(ROOT)} / {heading}: row {row_number} "
                f"has {len(cells)} cells; expected {len(HEADERS)}"
            )
        match = LINK.search(cells[0])
        if not match:
            raise ValueError(
                f"{source.relative_to(ROOT)} / {heading}: row {row_number} "
                "does not begin with a canonical Resource link"
            )
        entry = {
            "name": match.group(1),
            "canonical_url": match.group(2),
            "catalog_source": str(source.relative_to(ROOT)),
            "catalog_section": heading,
        }
        entry.update(dict(zip(FIELDS, cells[1:], strict=True)))
        entries.append(entry)
    return entries


def collect(source: Path) -> list[dict]:
    lines = source.read_text(encoding="utf-8").splitlines()
    heading = ""
    output = []
    index = 0
    while index < len(lines):
        line = lines[index]
        if line.startswith("## "):
            heading = line[3:].strip()
        if line.startswith("| Resource |") and index + 1 < len(lines) and lines[index + 1].startswith("|---"):
            header = parse_cells(line)
            rows = []
            index += 2
            while index < len(lines) and lines[index].startswith("|"):
                rows.append(lines[index])
                index += 1
            output.extend(parse_table(source, heading, header, rows))
            continue
        index += 1
    return output


def render() -> str:
    entries = []
    for source in SOURCES:
        entries.extend(collect(source))

    urls = [entry["canonical_url"] for entry in entries]
    if len(entries) != 156:
        raise ValueError(f"Expected 156 canonical resource records; found {len(entries)}")
    if len(set(urls)) != len(urls):
        raise ValueError("Duplicate canonical resource URLs found in Markdown sources")

    document = {
        "schema_version": "2.0",
        "generated_from": [str(source.relative_to(ROOT)) for source in SOURCES],
        "entry_count": len(entries),
        "entries": entries,
    }
    return json.dumps(document, indent=2, ensure_ascii=False) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Fail if the committed JSON is stale.")
    args = parser.parse_args()
    try:
        rendered = render()
    except (OSError, ValueError) as error:
        print(f"Catalog export failed: {error}")
        sys.exit(1)

    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_text(encoding="utf-8") != rendered:
            print("resource-catalog.json is missing or out of date; run scripts/export_catalog.py")
            sys.exit(1)
        print("Machine-readable catalog is current.")
    else:
        OUTPUT.write_text(rendered, encoding="utf-8")
        print(f"Wrote {OUTPUT.relative_to(ROOT)} with 156 unified records.")
