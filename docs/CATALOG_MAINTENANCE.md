# Catalog Maintenance Guide

The Markdown catalogs are the human-readable source of truth for promoted resources. `docs/resource-catalog.json` is a generated artifact for tools and checks; do not edit it by hand.

> **Goal:** every promoted resource remains traceable to a canonical source and carries enough context for readers to assess its status, effects, and safe adoption boundary.



## Canonical Record Schema

Both Markdown source files use one identical ten-column schema:

`Resource`, `Type`, `Maintainer / source`, `Maturity`, `License / conditions`, `Status`, `Last reviewed`, `Effects`, `Evidence`, and `Usage limits`. The generated JSON additionally records one stable `taxonomy_id` and `taxonomy_label` derived from the source section; see the [Repository Taxonomy](TAXONOMY.md).

- **Maturity** is a controlled, conservative label: `Established guidance`, `Stable`, `Research artifact`, `Training environment`, `Experimental`, `Archived`, `Historical`, or `Not assessed`. It must not be inferred from popularity or stars.
- **License / conditions** records the actual published license or applicable site, publisher, model-card, dataset-card, and access conditions. Unknown terms must say they are not independently verified; do not use “no license” unless the source explicitly says so.
- **Status** records the upstream lifecycle or access state at the review date. Distinguish “reachable” from “actively maintained”; do not infer the latter from a successful link check.
- **Last reviewed** is an ISO date for the last documented source/metadata review. Preserve the source-specific historical date when normalizing rows; the date of a schema-only edit must not be substituted for a source review.
- **Evidence** must contain at least one canonical or primary-source link. Keep specific license, documentation, or paper links when they support the record. Performance and security claims require evidence beyond a generic project homepage.
- **Usage limits** state the key authorization, scope, isolation, data-handling, or adoption boundary. A generic “use responsibly” is insufficient.

The catalog records correspond one-to-one with the canonical resource URLs promoted in the README. The current total is derived from the source tables and is not hard-coded in the exporter or validators. Evidence links are supporting references, not additional resource records. Supplement-only context links are kept outside the canonical tables until promoted into the README.

## 1. Update Procedure

When adding, changing, or retiring a resource, update the applicable row in `docs/RESOURCE_CATALOG.md` or `docs/RESOURCE_CATALOG_SUPPLEMENT.md` first. Then regenerate and validate the JSON artifact from the repository root.

```shell
python3 scripts/export_catalog.py
python3 scripts/export_catalog.py --check
python3 scripts/validate_catalog_integrity.py
python3 scripts/validate_catalog_coverage.py
python3 scripts/validate_readme_quality.py
```

The first command regenerates `docs/resource-catalog.json`. The remaining commands verify that the committed JSON exactly matches the Markdown source tables, that every record has the same complete metadata schema and taxonomy, that the canonical resource URLs match the promoted README resource URLs, and that required fields, dates, maturity labels, evidence links, and URL uniqueness are valid.

| Source artifact | Role | Editing rule |
|---|---|---|
| `docs/RESOURCE_CATALOG.md` | Canonical metadata for primary and high-impact resources. | Use the shared ten-column schema; update directly when an entry is promoted, materially revised, or retired. |
| `docs/RESOURCE_CATALOG_SUPPLEMENT.md` | Canonical metadata for the remaining README discovery resources. | Use exactly the same ten-column schema and controlled maturity labels as the main catalog. |
| `docs/resource-catalog.json` | Machine-readable export of the two Markdown catalogs. | Regenerate only with `scripts/export_catalog.py`; never hand-edit. |
| `README.md` | Discovery and navigation layer. | Promote a resource only after an appropriate catalog row exists. |

## 2. Who May Mark a Resource as Verified

Only a repository maintainer with review authority may change an entry from an unverified/review-required condition to **Verified** or an equivalent positive assertion about license, maintenance, provenance, or a security property. The reviewer must preserve the date and a link to the supporting canonical source in the pull request or linked issue.

| Claim being made | Minimum evidence |
|---|---|
| Canonical source or maintainer | Official project, publisher, organization, or repository ownership record. |
| License or terms | License file, package metadata, model/dataset card, or other canonical terms page. |
| Current maintenance status | Recent release/commit history plus maintainer statement or a formal archive/deprecation notice. |
| Security property or performance claim | Primary paper, official technical documentation, reproducible evaluation, or an explicitly labeled vendor result. |
| Safe operational use | Permission inventory, data-flow review, isolated test result, and an authorized adoption decision for the local environment. |

A positive metadata change should never be inferred from popularity, stars, a package name, a search result, or an unaudited third-party directory.

## 3. Status and Review Rules

Use cautious labels when evidence is incomplete. **Review Required** means the resource may still be useful for research or discovery, but the repository does not attest to its current terms, maintenance, or operational suitability. **Experimental**, **Historical**, **Archived**, and **Superseded** should remain visible when they provide unique context, with their limitation stated plainly.

| Change event | Required action |
|---|---|
| New README resource | Add a complete ten-field catalog row before or in the same change; promote the README entry only with its matching row and regenerated JSON. Run all four commands above. |
| License/status evidence found | Update the row, retain the evidence link, identify the review date in the change record, and regenerate JSON. |
| Upstream archive, transfer, or major release | Update status and canonical URL; check dependent documentation and links. |
| Security concern or dual-use issue | Follow `SECURITY.md`; avoid publishing sensitive details before responsible review. |
| Repeated 429, redirect, or link failure | Record the check date and outcome in an issue or pull request; replace, retain with note, or retire the link. |

## 4. Review Record

Use the existing issue and pull-request templates. A review record must identify the reviewer, date, resources changed, sources consulted, validation commands run, decision, and any follow-up date. The [Maintenance Register](../MAINTENANCE.md) defines the recurring review cadence; this guide defines the reproducible implementation of the catalog portion of that cadence.
