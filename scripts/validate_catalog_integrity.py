#!/usr/bin/env python3
"""Validate schema, completeness, dates, evidence, and uniqueness of the catalog."""
from __future__ import annotations

import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "docs" / "resource-catalog.json"
EXPECTED_SOURCES = {
    "docs/RESOURCE_CATALOG.md",
    "docs/RESOURCE_CATALOG_SUPPLEMENT.md",
}
REQUIRED_FIELDS = {
    "name",
    "canonical_url",
    "catalog_source",
    "catalog_section",
    "taxonomy_id",
    "taxonomy_label",
    "type",
    "maintainer_source",
    "maturity",
    "license_conditions",
    "status",
    "last_reviewed",
    "effects",
    "evidence",
    "usage_limits",
}
TAXONOMY_IDS = {
    "foundations",
    "ai-system-security",
    "authorized-security",
    "mcp",
    "models-data",
    "benchmarks",
    "safe-labs",
    "application-security",
    "security-operations",
    "research-learning",
    "community",
}
MATURITY_VALUES = {
    "Established guidance",
    "Stable",
    "Research artifact",
    "Training environment",
    "Experimental",
    "Archived",
    "Historical",
    "Not assessed",
}
EVIDENCE_LINK = re.compile(r"\[[^\]]+\]\((https?://[^)]+)\)")


def fail(message: str) -> None:
    print(f"Catalog integrity failed: {message}")
    raise SystemExit(1)


if not CATALOG.exists():
    fail("docs/resource-catalog.json is missing; run scripts/export_catalog.py")

try:
    document = json.loads(CATALOG.read_text(encoding="utf-8"))
except json.JSONDecodeError as error:
    fail(f"invalid JSON: {error}")

if document.get("schema_version") != "2.1":
    fail("unsupported schema_version; expected 2.1")
if set(document.get("generated_from", [])) != EXPECTED_SOURCES:
    fail("generated_from does not list the canonical catalog Markdown sources")

entries = document.get("entries")
if not isinstance(entries, list):
    fail("entries must be an array")
if document.get("entry_count") != len(entries):
    fail(f"entry_count={document.get('entry_count')} does not match entries={len(entries)}")
taxonomy_counts = document.get("taxonomy_counts")
if not isinstance(taxonomy_counts, dict):
    fail("taxonomy_counts must be an object")

seen_urls: set[str] = set()
seen_names: set[str] = set()
for index, entry in enumerate(entries, start=1):
    if not isinstance(entry, dict):
        fail(f"entry {index} is not an object")
    if set(entry) != REQUIRED_FIELDS:
        missing = sorted(REQUIRED_FIELDS - entry.keys())
        unexpected = sorted(entry.keys() - REQUIRED_FIELDS)
        detail = []
        if missing:
            detail.append("missing: " + ", ".join(missing))
        if unexpected:
            detail.append("unexpected: " + ", ".join(unexpected))
        fail(f"entry {index} has a non-uniform schema ({'; '.join(detail)})")

    for field in REQUIRED_FIELDS:
        value = entry[field]
        if not isinstance(value, str) or not value.strip():
            fail(f"entry {index} has an empty or non-string {field}")

    if entry["catalog_source"] not in EXPECTED_SOURCES:
        fail(f"entry {index} has an unknown catalog_source")
    if entry["taxonomy_id"] not in TAXONOMY_IDS:
        fail(f"entry {index} has unsupported taxonomy_id: {entry['taxonomy_id']!r}")
    if entry["maturity"] not in MATURITY_VALUES:
        fail(f"entry {index} has unsupported maturity: {entry['maturity']!r}")

    try:
        date.fromisoformat(entry["last_reviewed"])
    except ValueError:
        fail(f"entry {index} has an invalid last_reviewed date: {entry['last_reviewed']!r}")

    url = entry["canonical_url"]
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        fail(f"entry {index} has an invalid canonical_url: {url!r}")
    if url in seen_urls:
        fail(f"duplicate canonical_url: {url}")
    seen_urls.add(url)

    name = entry["name"].casefold()
    if name in seen_names:
        fail(f"duplicate resource name: {entry['name']}")
    seen_names.add(name)

    evidence_urls = EVIDENCE_LINK.findall(entry["evidence"])
    if not evidence_urls:
        fail(f"entry {index} has no linked evidence source")
    for evidence_url in evidence_urls:
        evidence_parsed = urlparse(evidence_url)
        if evidence_parsed.scheme not in {"http", "https"} or not evidence_parsed.netloc:
            fail(f"entry {index} has an invalid evidence URL: {evidence_url!r}")

actual_taxonomy_counts: dict[str, int] = {}
for entry in entries:
    actual_taxonomy_counts[entry["taxonomy_id"]] = actual_taxonomy_counts.get(entry["taxonomy_id"], 0) + 1
if taxonomy_counts != dict(sorted(actual_taxonomy_counts.items())):
    fail("taxonomy_counts does not match entry classifications")

print(
    f"Catalog integrity passed: {len(entries)} records; "
    "uniform metadata schema, dates, evidence, maturity labels, and canonical URLs verified."
)
