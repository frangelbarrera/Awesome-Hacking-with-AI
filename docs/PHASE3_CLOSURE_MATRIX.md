# Phase 3 closure matrix

This matrix records the minimum evidence and operating controls for the Phase 3 areas. It is a maintenance gate for the catalogue, not a certification of any listed resource.

A record can remain in the README when a field is unknown, but the unknown must be stated. A resource with execution, write, network, identity, or sensitive-data effects requires an explicit authorization boundary and a local pre-adoption review before use.

| Area | Minimum evidence to record | Reproducibility and safety controls | Phase 3 closure state |
|---|---|---|---|
| Models | Exact model name and tag or commit; publisher and provenance; model card; license and use restrictions; inference runtime; quantization or adapter; telemetry and retention; security evaluation and known limitations. | Pin the model and tokenizer. Record prompts, system instructions, decoding settings, hardware, dependencies, and network policy. Separate capability, refusal, privacy, injection, and tool-use tests. | Catalogue and [Models, Data, and Evaluation Guide](MODELS_DATA_AND_EVALUATION.md) define the required fields. Entries with missing fields remain qualified rather than silently promoted. |
| Datasets | Source lineage; collection date; creator; license; consent or access basis; PII and secrets review; bias and representativeness; splits; duplication and contamination checks; retention and removal contact. | Keep an immutable manifest and dataset card. Remove credentials and unnecessary personal data. Preserve train, validation, and test boundaries. Record transformations and permitted redistribution. | Dataset guidance and catalogue metadata require provenance, license, sensitivity, temporal context, quality, and documentation. |
| Benchmarks | Version; task definition; model; scaffold; tools; target environment; budget; hints; trial count; metrics; failure handling; safety boundary; source data and contamination notes. | Pin versions and configs. Publish enough information to rerun the evaluation. Report false positives, false negatives, cost, time, and confidence. Use isolated targets and synthetic or approved credentials. | [Benchmarking and Evidence Guide](BENCHMARKING_AND_EVIDENCE.md) requires evaluation cards and prevents unsupported superiority claims. |
| Safe labs | Local or hosted status; isolation boundary; synthetic credentials; reset and snapshot process; network exposure; egress rules; vulnerable target provenance; logging; instructor or owner contact. | Use intentionally vulnerable targets only. Default to local, isolated, or explicitly scoped environments. Deny unnecessary egress. Reset after runs and never reuse real credentials or production data. | README lab sections and the pre-adoption policy describe authorized practice, bounded scope, and isolation. |
| SecOps and DFIR | Telemetry schema and version; collection source; timestamp and clock assumptions; playbook version; analyst role; chain of custody; retention; alert threshold; false-positive and false-negative context. | Preserve raw evidence immutably. Record transformations, access, hashes, and time zones. Test detections against representative benign and malicious cases. Keep response actions reversible where possible. | Security-operations entries are framed as defensive workflows and require local data-handling, evidence, and authorization review. |
| AppSec and software supply chain | Repository and release; dependency inventory or SBOM; provenance; signatures or checksums; build and release process; SLSA level where claimed; secrets handling; skill, prompt, and extension sources. | Pin dependencies and model/tool versions. Verify signatures and hashes. Run code and agent components with least privilege, isolated workspaces, bounded egress, secret scanning, and human approval for writes. | Application-security entries carry license, permission, execution, network, and authorization limits. Claims from vendors are labeled as vendor documentation. |
| OT/ICS | Asset and safety case; protocol and vendor constraints; test owner; maintenance window; passive or simulated mode; isolated range design; rollback plan; emergency stop; monitoring and incident route. | Passive or simulated operation is the default. Do not actively test physical systems, safety controllers, or live operational networks without written owner approval, an approved change plan, and a safety review. Prefer protocol emulators and digital twins. | CISA OT guidance is included. The repository policy sets passive or isolated testing as the default boundary. |
| Learning and community | Prerequisites; learning objectives; assessable evidence; source type; maintainer or instructor; update date; independence of claims; funding or sponsorship disclosure; moderation and conduct policy. | Label vendor training, community material, research, and independent education separately. Preserve course version and completion evidence. Do not treat popularity, sponsorship, or a certificate as proof of technical validity. | README learning and community sections distinguish source types and require context before adoption or attribution. |

## Release and review gate

Before promoting a resource or claim, maintainers should be able to answer these questions:

1. What exact version, publication, tag, or review date does the entry describe?
2. Which canonical source supports the description, license, status, and material capability claims?
3. What permissions and external effects can occur during normal use?
4. What authorization, isolation, data-handling, approval, logging, and reset controls are required?
5. Which result could a reader reproduce, and which result remains a project or vendor claim?
6. What evidence would cause the entry to be downgraded, qualified, archived, or removed?

A missing answer is recorded as an evidence gap. It is not filled with an assumption based on repository popularity, model size, marketing language, or link reachability.

## Maintenance cadence

High-risk and rapidly changing entries receive a monthly status review. Standards, models, datasets, benchmarks, MCP integrations, and OT/ICS guidance receive a quarterly review. The complete collection receives a semiannual audit for stale claims, duplicate canonical URLs, license changes, dual-use drift, and missing safety metadata.
