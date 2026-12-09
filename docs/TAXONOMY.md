# Repository Taxonomy

The README is the user-facing catalogue. This taxonomy gives its sections stable machine-readable identifiers so that exports, counts, search tools, and future maintenance work do not depend on display wording alone.

## Stable categories

| ID | Label | Reader-facing scope |
|---|---|---|
| `foundations` | Foundations and threat knowledge | Governance, standards, threat taxonomies, incident knowledge, and security vocabulary. |
| `ai-system-security` | Security for AI systems | LLM, RAG, agent, memory, skill, model, and AI-application security evaluation. |
| `authorized-security` | Authorized AI for security | Security agents, application-security automation, vulnerability research, and controlled offensive workflows. |
| `mcp` | MCP and agent protocols | MCP specifications, security guidance, servers, registries, and protocol integrations. |
| `models-data` | Models, data, and adaptation | Models, model cards, datasets, adaptation methods, and security research artifacts. |
| `benchmarks` | Benchmarks and evaluation | Benchmarks, cyber ranges, controlled experiments, metrics, and reproducibility guidance. |
| `safe-labs` | Safe labs and learning environments | Intentionally vulnerable applications, CTFs, practice arenas, and disposable training environments. |
| `application-security` | Application and vulnerability security | Code analysis, fuzzing, secure repair, vulnerability localization, and related evidence. |
| `security-operations` | Threat intelligence and security operations | CTI, SOC, DFIR, detection engineering, malware analysis, and operational security workflows. |
| `research-learning` | Research and learning | Research reports, architecture case studies, technical documentation, courses, and books. |
| `community` | Articles, books, courses, and communities | Practitioner coverage, newsletters, communities, talks, and continuing field updates. |

## Mapping rule

The exporter maps every catalog table's `##` heading to exactly one category. A new catalog section is not valid until it is added to the mapping in `scripts/export_catalog.py` and documented here. This deliberate failure mode prevents silent uncategorized growth.

The generated JSON exposes `taxonomy_id` and `taxonomy_label` on every entry and provides `taxonomy_counts` at document level. Consumers should use the ID for filtering and the label for display.

## Facets versus categories

A resource has one primary category in the generated artifact, but it may appear in more than one reader path in the README. Cross-cutting concepts such as `defensive`, `authorized offensive`, `MCP`, `agent`, `model`, `dataset`, `incident`, `benchmark`, and `community` are treated as facets in descriptions and navigation rather than duplicated canonical records. This preserves one canonical URL and one metadata record while keeping discovery broad.

## Change control

When a resource changes scope, update its human-readable catalog section, verify its usage limits and maturity, regenerate the JSON, and run the complete validation suite. Renaming a display heading is a taxonomy change: update the exporter mapping, this document, generated output, and any consumers in the same change.
