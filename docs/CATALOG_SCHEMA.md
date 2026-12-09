# Catalogue Schema and Controlled Vocabulary

This document defines the minimum metadata expected for a resource promoted in the README. It is an implementation companion to the [Curation Policy](CURATION_POLICY.md), not a second public catalogue. The README remains the primary user-facing discovery surface; the normalized Markdown tables remain the source for the generated JSON artifact.

## Required record fields

| Field | Required meaning |
|---|---|
| `name` | Reader-facing resource name, matching the canonical link text. |
| `canonical_url` | Official project, publisher, DOI, model card, dataset, or author-controlled URL. |
| `type` | Controlled resource kind such as guidance, framework, tool, agent, MCP server, model, dataset, benchmark, lab, incident, course, book, or community. |
| `taxonomy_id` / `taxonomy_label` | Stable primary category derived from the catalog section; see [Repository Taxonomy](TAXONOMY.md). |
| `maintainer_source` | Owner, maintainer, publisher, author, or organization responsible for the source. |
| `maturity` | Conservative evidence label; never a substitute for a security assessment. |
| `license_conditions` | Published license, terms, access restrictions, or an explicit statement that they require review. |
| `status` | Lifecycle/access state bounded to the stated review date. Reachability alone is not proof of maintenance. |
| `last_reviewed` | ISO `YYYY-MM-DD` date for the source and metadata review. |
| `effects` | Capability/effect class exposed by the resource. |
| `evidence` | Canonical or primary material supporting material claims. |
| `usage_limits` | Authorization, isolation, data-handling, scope, and operational boundaries. |

## Controlled vocabulary

### Maturity

Use one of: `Established guidance`, `Stable`, `Research artifact`, `Training environment`, `Experimental`, `Archived`, `Historical`, or `Not assessed`. Add a short qualification when the source provides important context, such as a draft standard, alpha release, or benchmark under development.

### Effects

Use one or more of: `Knowledge`, `Read`, `External query`, `Write`, `Execution`, or `Configuration-dependent`. Effects describe what a connected tool, agent, server, model workflow, or lab can do—not whether it is safe to deploy.

### Status

Prefer precise, bounded language: `Active at review time`, `Versioned`, `Research benchmark`, `Training resource`, `Archived`, `Historical research context`, `Review Required`, or an equivalent source-supported statement. Do not use “best”, “secure”, “production-ready”, “fully autonomous”, or similar promotional claims without independent, reproducible evidence.

## README promotion rule

Every external URL promoted in the README must have exactly one canonical record in `docs/RESOURCE_CATALOG.md` or `docs/RESOURCE_CATALOG_SUPPLEMENT.md`. Run:

```bash
python3 scripts/export_catalog.py --check
python3 scripts/validate_catalog_integrity.py
python3 scripts/validate_catalog_coverage.py
python3 scripts/validate_readme_quality.py
```

Entries with execution, write, network, credential, sensitive-data, or third-party service effects require a meaningful usage boundary and a completed [Pre-Adoption Review](PRE_ADOPTION_REVIEW.md) before operational adoption. Unknown license or lifecycle data must remain explicitly unknown; do not infer it from repository popularity or URL reachability.

## Source-of-truth rule

The Markdown tables are edited deliberately and reviewed as human-readable records. `docs/resource-catalog.json` is generated output with schema version `2.1` and must never be hand-edited. A generated artifact is current only when `scripts/export_catalog.py --check` passes.
