#!/usr/bin/env python3
"""Run lightweight, deterministic quality gates over the README catalogue surface."""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
URL_RE = re.compile(r"https?://[^\s)<>]+")
HEADING_RE = re.compile(r"^#{2,6}\s+(.+?)\s*$", re.MULTILINE)
PROMOTIONAL = re.compile(
    r"\b(the best|#1|number one|fully autonomous|production-ready|guaranteed secure)\b",
    re.I,
)


def main() -> int:
    text = README.read_text(encoding="utf-8")
    errors: list[str] = []

    if not text.startswith("\n# Awesome Hacking with AI"):
        errors.append("README must begin with the project title and no unrelated preamble")
    if "## Reference Map" not in text:
        errors.append("README is missing the primary Reference Map")
    if "## Responsible Use" not in text:
        errors.append("README is missing the Responsible Use section")

    headings = [match.group(1).lower() for match in HEADING_RE.finditer(text)]
    duplicates = sorted({heading for heading in headings if headings.count(heading) > 1})
    if duplicates:
        errors.append("duplicate headings: " + ", ".join(duplicates))

    for match in URL_RE.finditer(text):
        host = urlparse(match.group(0).rstrip(".,")).netloc.lower()
        if not host:
            errors.append(f"malformed URL: {match.group(0)}")

    prose = "\n".join(
        line
        for line in text.splitlines()
        if not line.startswith("|") and not line.startswith("[")
    )
    promotional = sorted({match.group(0) for match in PROMOTIONAL.finditer(prose)})
    if promotional:
        errors.append(
            "unsupported promotional language requires evidence or neutral wording: "
            + ", ".join(promotional)
        )

    if errors:
        print("README quality failed:")
        print("\n".join(f"- {error}" for error in errors))
        return 1

    print(
        f"README quality passed: {len(headings)} headings and "
        f"{len(URL_RE.findall(text))} URLs inspected."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
