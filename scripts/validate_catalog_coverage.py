#!/usr/bin/env python3
"""Ensure every promoted README resource has one canonical catalog record."""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
CATALOGS = [
    ROOT / "docs" / "RESOURCE_CATALOG.md",
    ROOT / "docs" / "RESOURCE_CATALOG_SUPPLEMENT.md",
]
URL_RE = re.compile(r'https?://[^\s)"<>]+')
RESOURCE_LINK = re.compile(r"^\|\s*\[[^\]]+\]\((https?://[^)]+)\)\s*\|")
EXEMPT_HOSTS = {"img.shields.io", "awesome.re"}
EXEMPT_PREFIXES = (
    "https://github.com/frangelbarrera/Awesome-Hacking-with-AI",
    "https://cheatsheetseries.owasp.org/",
    "https://certcc.github.io/",
)


def readme_resource_urls() -> set[str]:
    body = README.read_text(encoding="utf-8").split("\n## References\n", 1)[0]
    found = {value.rstrip(".,") for value in URL_RE.findall(body)}
    return {
        url
        for url in found
        if urlparse(url).netloc not in EXEMPT_HOSTS
        and not url.startswith(EXEMPT_PREFIXES)
    }


def canonical_resource_urls(path: Path) -> set[str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    result: set[str] = set()
    index = 0
    while index < len(lines):
        if lines[index].startswith("| Resource |") and index + 1 < len(lines) and lines[index + 1].startswith("|---"):
            index += 2
            while index < len(lines) and lines[index].startswith("|"):
                match = RESOURCE_LINK.match(lines[index])
                if not match:
                    raise ValueError(
                        f"{path.relative_to(ROOT)} contains a catalog row without a canonical Resource link: "
                        f"{lines[index]}"
                    )
                result.add(match.group(1))
                index += 1
            continue
        index += 1
    return result


required = readme_resource_urls()
catalog_urls: set[str] = set()
for path in CATALOGS:
    catalog_urls.update(canonical_resource_urls(path))

missing = sorted(required - catalog_urls)
extra = sorted(catalog_urls - required)
if missing or extra:
    if missing:
        print("README resource URLs without canonical catalog records:")
        print("\n".join(f"- {url}" for url in missing))
    if extra:
        print("Canonical catalog records not promoted in README:")
        print("\n".join(f"- {url}" for url in extra))
    sys.exit(1)

if len(required) != 156 or len(catalog_urls) != 156:
    print(
        f"Catalog coverage failed: expected 156 README resources and 156 canonical records; "
        f"found {len(required)} and {len(catalog_urls)}."
    )
    sys.exit(1)

print("Catalog coverage passed: all 156 README resources have exactly one canonical catalog record.")
