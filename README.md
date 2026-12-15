
# Awesome Hacking with AI
<div align="center">

[![MIT License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-blue.svg)](https://github.com/frangelbarrera/Awesome-Hacking-with-AI/pulls)
[![Awesome](https://awesome.re/badge.svg)](https://awesome.re/)
[![Stars](https://img.shields.io/github/stars/frangelbarrera/Awesome-Hacking-with-AI?style=social)](https://github.com/frangelbarrera/Awesome-Hacking-with-AI)
[![Last Updated](https://img.shields.io/github/last-commit/frangelbarrera/Awesome-Hacking-with-AI)](https://github.com/frangelbarrera/Awesome-Hacking-with-AI/commits/main)

</div>

---

> A curated, evidence-led guide to **AI for security** and **security for AI systems**. It brings together authorized security testing, application security, AI agents, model adaptation, datasets, benchmarks, MCP security, defensive automation, and research.

This repository is for security practitioners, AI engineers, researchers, educators, and authorized red teams. It is deliberately broad: the aim is to explain **what a resource does, why it matters, what evidence supports it, and where it belongs in a responsible workflow**.

## Reference Map

Use this README as the primary catalogue. The sections below are intentionally visible here so that readers can discover practical resources without first opening the technical documentation. The `docs/` directory contains the deeper guides, review policies, schemas, maintenance procedures, and generated artifacts that support this catalogue.

| Need | Primary README section | Supporting material |
|---|---|---|
| Establish an AI-security vocabulary and risk model | [Foundations, Governance, and Threat Taxonomies](#foundations-governance-and-threat-taxonomies) | [Curation Policy](docs/CURATION_POLICY.md) |
| Secure an LLM, RAG, agent, skill, or memory system | [Security for AI Systems](#security-for-ai-systems) | [AI Security Guide](docs/AI_SECURITY_GUIDE.md) and [Agentic Security Guide](docs/AGENTIC_SECURITY_GUIDE.md) |
| Review or build an MCP integration | [MCP Security](#mcp-security) and [MCP Servers for Security Workflows](#mcp-servers-for-security-workflows) | [MCP Security Guide](docs/MCP_SECURITY.md) and [MCP review checklist](docs/PRE_ADOPTION_REVIEW.md) |
| Use AI in authorized security work | [AI for Security](#ai-for-security) | [Authorized Security Agents](#authorized-security-agents) and [Pre-Adoption Review](docs/PRE_ADOPTION_REVIEW.md) |
| Select models, datasets, or benchmarks | [Models, Data, and Adaptation](#models-data-and-adaptation) and [Benchmarks, Cyber Ranges, and Evaluation](#benchmarks-cyber-ranges-and-evaluation) | [Models, Data, and Evaluation Guide](docs/MODELS_DATA_AND_EVALUATION.md) and [Phase 3 Closure Matrix](docs/PHASE3_CLOSURE_MATRIX.md) |
| Learn and practise safely | [Practice Arenas, CTFs, and Learning Labs](#practice-arenas-ctfs-and-learning-labs) and [Learning Path](#learning-path) | [Benchmarking and Evidence Guide](docs/BENCHMARKING_AND_EVIDENCE.md) and [Phase 3 Closure Matrix](docs/PHASE3_CLOSURE_MATRIX.md) |
| Follow field developments | [Research and Architecture Case Studies](#research-and-architecture-case-studies) and [Community Voices and Continuing Coverage](#community-voices-and-continuing-coverage) | [Maintenance Register](MAINTENANCE.md) |

### Editorial Status Legend

The catalogue distinguishes **Established guidance**, **Stable**, **Research artifact**, **Training environment**, **Experimental**, **Archived**, **Historical**, and **Not assessed**. These labels describe the evidence available to the repository; they are not product certifications. A resource marked **Review Required** needs local authorization, dependency and license review, permission analysis, isolation, and human approval before operational use. See the [catalogue schema](docs/CATALOG_SCHEMA.md), [repository taxonomy](docs/TAXONOMY.md), and [curation policy](docs/CURATION_POLICY.md).

## Responsible Use

All practical security work must be explicitly authorized, legally compliant, and proportionate to the agreed scope. This repository supports research, education, hardening, validation, detection, remediation, disclosure, and authorized testing. It does not provide instructions for unauthorized access, evading protections, deploying malware, operating command-and-control, impersonating people, or targeting third-party systems.

> If you cannot demonstrate authorization for a target, do not test it. Use a lab, a benchmark, a capture-the-flag environment, or an intentionally vulnerable training application instead.

For coordinated disclosure guidance, consult the [OWASP Vulnerability Disclosure Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.html) and [CERT/CC](https://certcc.github.io/CERT-Guide-to-CVD/).

---
# *Other project by the maintainer*
> - **[HACK THE MIRROR](https://github.com/frangelbarrera/HACK-THE-MIRROR):** Operator-controlled defensive MCP for IT, IoT and OT/ICS security assessment with NVD, CISA KEV and FIRST EPSS. **Alpha.**
---

## Contents

- [How to Navigate](#how-to-navigate)
- [Foundations, Governance, and Threat Taxonomies](#foundations-governance-and-threat-taxonomies)
- [Security for AI Systems](#security-for-ai-systems)
  - [LLM, RAG, and Agent Security](#llm-rag-and-agent-security)
  - [MCP Security](#mcp-security)
  - [AI Red Teaming and Evaluation](#ai-red-teaming-and-evaluation)
- [AI for Security](#ai-for-security)
  - [Application Security and Vulnerability Research](#application-security-and-vulnerability-research)
  - [Authorized Security Agents](#authorized-security-agents)
  - [Threat Intelligence and Security Operations](#threat-intelligence-and-security-operations)
- [Models, Data, and Adaptation](#models-data-and-adaptation)
- [Benchmarks, Cyber Ranges, and Evaluation](#benchmarks-cyber-ranges-and-evaluation)
- [Practice Arenas, CTFs, and Learning Labs](#practice-arenas-ctfs-and-learning-labs)
- [MCP Servers for Security Workflows](#mcp-servers-for-security-workflows)
- [Research and Architecture Case Studies](#research-and-architecture-case-studies)
- [Community Voices and Continuing Coverage](#community-voices-and-continuing-coverage)
- [Learning Path](#learning-path)
- [Extended Guides](#extended-guides)
- [Contributing and Curation](#contributing-and-curation)

## How to Navigate

The collection follows two complementary paths. **AI for security** concerns how AI can improve code review, vulnerability management, detection engineering, threat intelligence, incident response, and authorized assessments. **Security for AI systems** concerns models, data, RAG, agents, memory, tools, MCP servers, and their software supply chain.

| Reader goal | Start with | Then continue with |
|---|---|---|
| Secure an LLM, RAG, or agentic application | [LLM, RAG, and Agent Security](#llm-rag-and-agent-security) | [MCP Security](#mcp-security) and [AI Security Guide](docs/AI_SECURITY_GUIDE.md) |
| Evaluate security agents responsibly | [Authorized Security Agents](#authorized-security-agents) | [Benchmarks](#benchmarks-cyber-ranges-and-evaluation) and [Agentic Security Guide](docs/AGENTIC_SECURITY_GUIDE.md) |
| Specialize a model for a security task | [Models, Data, and Adaptation](#models-data-and-adaptation) | [Models, Data, and Evaluation Guide](docs/MODELS_DATA_AND_EVALUATION.md) |
| Build an approved MCP workflow | [MCP Security](#mcp-security) | [MCP server directory](#mcp-servers-for-security-workflows) and [MCP Security Guide](docs/MCP_SECURITY.md) |
| Learn systematically | [Learning Path](#learning-path) | Foundations, extended guides, benchmarks, and labs |
| Practice AI-security skills safely | [Practice Arenas, CTFs, and Learning Labs](#practice-arenas-ctfs-and-learning-labs) | [Benchmarks](#benchmarks-cyber-ranges-and-evaluation) and the [Agentic Security Guide](docs/AGENTIC_SECURITY_GUIDE.md) |

## Foundations, Governance, and Threat Taxonomies

Security work involving AI benefits from a shared vocabulary, a lifecycle view, and an evidence model. The following resources help teams reason about risk before selecting a tool or model.

| Resource | Type | Why it matters |
|---|---|---|
| [OWASP GenAI LLM Top 10](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) | Guidance | Current OWASP guidance for LLM and generative AI application risks; the former site is maintained as a historical entry point.[1] |
| [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) | Agentic-system threat model | OWASP's 2026 taxonomy for risks across agent goals, tools, identity, supply chain, execution, memory, inter-agent communication, cascading failures, human trust, and rogue agents.[31] |
| [OWASP AI Exchange](https://owaspai.org/) | Guidance | Security and privacy reference for AI systems — threat models, controls, and testing guidance; maintained as the successor to the OWASP AI Security and Privacy Guide. |
| [NIST AI RMF](https://airc.nist.gov/airmf-resources/) | Framework | Voluntary framework organized around **Govern**, **Map**, **Measure**, and **Manage**.[2] |
| [NCSC Secure AI System Development](https://www.ncsc.gov.uk/collection/guidelines-secure-ai-system-development) | Lifecycle guidance | Secure design, development, deployment, and operation/maintenance for AI systems.[3] |
| [OWASP AI Security Verification Standard (AISVS)](https://github.com/OWASP/AISVS) | Verification standard | Versioned, testable security requirements across data, models, infrastructure, identities, agents, MCP, adversarial robustness, and monitoring.[20] |
| [MITRE ATLAS](https://atlas.mitre.org/) | Threat knowledge base | Living knowledge base of threats to AI-enabled systems, with techniques, mitigations, and case studies.[4] |
| [NIST Adversarial ML Taxonomy](https://csrc.nist.gov/pubs/ai/100/2/e2023/final) | Taxonomy | Shared terminology for adversarial ML threats and mitigations. |
| [AI Incident Database](https://incidentdatabase.ai/) | Incident resource | Documented AI incidents to inform risk discovery and governance exercises. |
| [AVID Taxonomy](https://avidml.org/taxonomy/) | Risk taxonomy | Structured vocabulary for AI risk identification and documentation. |
| [MLSecOps Top 10](https://ethical.institute/security.html/) | Practice guide | Security perspective on the ML lifecycle and operational controls. |
| [Orca AI Incident Archive](https://github.com/Continuum-AI-Corp/Orca-AI-Incident-Archive) | Incident resource | Open database of AI agent security incidents (prompt injection, agent supply chain, MCP, rogue agent actions); each record links at least one primary source and labels confirmed harm and AI involvement. Classifications are the editors', not official findings. |
| [NIST AI RMF: Generative AI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) | Guidance | NIST profile for generative-AI risks and trustworthiness across design, development, use, and evaluation. Use as voluntary guidance alongside the general AI RMF. |
| [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html) | AI management system standard | International standard published in December 2023 for establishing and improving an AI management system. The standard is copyrighted and sold by ISO; use the official page and do not reproduce its text. |
| [Google Secure AI Framework (SAIF)](https://safety.google/intl/en/safety/saif/) | Vendor security framework | Google framework for extending security foundations, detection and response, automated defenses, platform controls, feedback, and business risk context to AI systems. |
| [CISA Joint Guidance on Deploying AI Systems Securely](https://www.cisa.gov/news-events/alerts/2024/04/15/joint-guidance-deploying-ai-systems-securely) | Deployment guidance | Government guidance for protecting confidentiality, integrity, and availability when deploying externally developed AI systems. |
| [CISA AI Data Security](https://www.cisa.gov/resources-tools/resources/ai-data-security-best-practices-securing-data-used-train-operate-ai-systems) | Data-security guidance | Guidance for protecting the accuracy, integrity, and trustworthiness of data used to train and operate AI systems. |
| [CISA Careful Adoption of Agentic AI Services](https://www.cisa.gov/resources-tools/resources/careful-adoption-agentic-ai-services) | Agentic-AI adoption guidance | Joint guidance on oversight, design, deployment, and operation of agentic AI services. |
| [CISA Principles for Secure Integration of AI in Operational Technology](https://www.cisa.gov/resources-tools/resources/principles-secure-integration-super-intelligence-operational-technology) | OT/ICS guidance | Guidance for integrating AI into operational technology while protecting safety, security, reliability, validation, and continuous monitoring. |

### Phase 2 additions — Incidents and vulnerability knowledge

| Resource | Type | Why it belongs here |
|---|---|---|
| [OECD AI Incidents and Hazards Monitor](https://oecd.ai/en/incidents) | AI incident and hazard monitor | Adds an internationally scoped source that separates incidents from hazards. Use for evidence discovery and trend monitoring. Check the original reporting before making factual or quantitative claims. |
| [AI Vulnerability Database (AVID) Database](https://avidml.org/database/) | AI vulnerability and failure-mode database | Extends the existing AVID taxonomy into structured vulnerability records and advisories. Verify each linked advisory, affected version, fix, and evidence before remediation or disclosure decisions. |
| [Hugging Face Security incident disclosure — July 2026](https://huggingface.co/blog/security-incident-july-2026) | First-party AI platform incident advisory | Adds a detailed first-party disclosure covering code execution, credential harvesting, lateral movement, and containment. Use for defensive lessons and supply-chain threat modeling. Do not reproduce credentials, exploit payloads, or command-and-control artifacts. |

### Phase 2 additions — Additional incident knowledge

| Resource | Type | Why it belongs here |
|---|---|---|
| [AIAAIC Repository](https://www.aiaaic.org/aiaaic-repository) | AI, algorithmic, and automation incident repository | Broadens incident coverage to privacy, discrimination, safety, governance, and automation controversies. Cite specific original sources and do not treat the collection as a statistically complete or independently audited sample. |

## Security for AI Systems

### LLM, RAG, and Agent Security

An AI application is more than a model. Prompts, retrieval sources, vector stores, identities, tool definitions, code execution paths, logs, memory, deployment infrastructure, providers, and users are all part of the security boundary. Secure design should consider the whole system.[2] [3]

| Resource | Category | Description |
|---|---|---|
| [OWASP GenAI Security Project](https://genai.owasp.org/) | Community guidance | Active home for LLM, agentic AI, red teaming, incident response, and data-security resources. |
| [OWASP Agentic Skills Top 10 (draft)](https://owasp.org/projects/agentic-skills-top-10) | Agent-skill supply-chain guidance | OWASP public-review v1 draft for risks in agent skill packages and extensions; it remains under active development and is not a finalized standard.[32] |
| [Promptfoo](https://github.com/promptfoo/promptfoo) | Testing framework | Declarative evaluation, red teaming, and regression testing for LLM applications, agents, and RAG systems. |
| [Garak](https://github.com/NVIDIA/garak) | LLM probing | Open-source LLM vulnerability scanner for systematic model-behavior probing. |
| [PyRIT](https://github.com/Azure/PyRIT) | AI risk assessment | Microsoft framework for identifying and mitigating generative-AI risks. |
| [Purple Llama](https://github.com/meta-llama/PurpleLlama) | Safety resources | Meta tools and research artifacts for trust, safety, and LLM security evaluation. |
| [FuzzyAI](https://github.com/cyberark/FuzzyAI) | Fuzzing | Automated LLM fuzzing for resilience and jailbreak testing. |
| [Open Prompt Injection](https://github.com/liu00222/Open-Prompt-Injection) | Benchmark | Benchmark resources for studying prompt injection and defenses. |
| [Indirect prompt injection lab](https://github.com/Excession-Labs/prompt-injection-lab) | Experimental research lab and dataset | Code and data for testing indirect prompt injection and defenses against a mock support agent. |
| [Agentic Radar](https://github.com/splx-ai/agentic-radar) | Agent security | CLI scanner for issues in agentic workflows. |
| [NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector) | Skill and extension security | Scanner for agent skills and related supply-chain, permission, prompt-injection, and data-flow risks. Treat optional model-assisted analysis as an explicit data-handling decision.[21] |
| [NVIDIA NemoClaw](https://github.com/NVIDIA/NemoClaw) | Agent runtime sandbox stack | Alpha reference stack built on OpenShell for policy-controlled agent execution, including filesystem, process, and network boundaries. Review the supported agent and policy coverage; it is not a production security guarantee. |
| [Skill Scanner](https://github.com/cisco-ai-defense/skill-scanner) | Skills security | Cisco AI Defense scanner for agent-skill packages covering supply-chain and injection risks before installation; complements SkillSpector in pre-install review. |
| [Agent Threat Rules](https://github.com/Agent-Threat-Rule/agent-threat-rules) | Detection-rule format | Machine-readable agent-threat detection rules and reference implementations. The upstream format is a working draft; assess maturity and test coverage before enforcement.[22] |
| [OWASP Agent Memory Guard](https://github.com/OWASP/www-project-agent-memory-guard) | Memory security | OWASP project for detecting and preventing agent memory poisoning. |
| [Semgrep AI Best Practices](https://github.com/semgrep/ai-best-practices) | Secure development | Security rules for code integrating LLM providers, MCP, assistants, and agent frameworks. |
| [Giskard](https://github.com/Giskard-AI/giskard-oss) | Evaluation | Open-source evaluation and testing for AI and LLM systems. |
| [DeepTeam](https://github.com/confident-ai/deepteam) | Red teaming | LLM red-team testing for engineering workflows. |
| [whatileaked](https://github.com/selan-ai/whatileaked) | Agent transcript secret scanning | Scans local Claude Code, Codex and Cursor transcripts for credentials already sent to the model, using the gitleaks rule set. No network, zero dependencies; reports rule names and fingerprints, not secret values. |
| [Ironheights](https://github.com/Frank-Masciopinto/ironheights) | Skill and extension security | Apache-2.0 CLI for pre-install analysis of OpenClaw/ClawHub and other agent skill folders. Default scans are static and local; optional sandbox/model-assisted modes have separate execution and data-handling effects. Experimental (pre-1.0); findings do not certify a skill as safe. |

### MCP Security

The Model Context Protocol (MCP) standardizes how hosts, clients, and servers expose resources, prompts, and tools to AI systems. That composability is powerful, but tools are security boundaries: they can access data or cause actions, and untrusted tool descriptions must be handled with caution.[5]

| Resource | Type | Description |
|---|---|---|
| [MCP Specification](https://modelcontextprotocol.io/specification/2026-07-28) | Protocol | Canonical concepts and trust-and-safety principles for resources, prompts, tools, authorization, and user interaction. Pin review to the deployed specification version.[5] |
| [MCP Security Best Practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices) | Technical guidance | Covers authorization, consent, token passthrough, SSRF, state handling, and local-server compromise.[6] |
| [MCP Security Bench (MSB)](https://github.com/dongsenzhang/MSB) | Research benchmark | End-to-end evaluation of MCP-specific attacks across planning, invocation, and response handling. Use only in controlled evaluation and report both security and task-performance conditions.[23] |
| [OWASP MCP Top 10](https://owasp.org/projects/mcp-top-10) | Threat model | OWASP project in beta covering token exposure, scope creep, tool poisoning, supply chain, execution, and telemetry.[7] |
| [OWASP Third-Party MCP Guide](https://genai.owasp.org/resource/cheatsheet-a-practical-guide-for-securely-using-third-party-mcp-servers-1-0/) | Consumer guidance | Secure discovery, authentication, authorization, sandboxing, least privilege, and human oversight.[8] |
| [MCP OAuth 401/403 troubleshooting](https://praesidia.ai/blog/mcp-oauth-troubleshooting-401-403) | Technical guide and local lab | Explains invalid-token and insufficient-scope responses with a synthetic HTTP fixture; not an MCP server or OAuth implementation. |
| [MCP Security Checklist](https://github.com/slowmist/MCP-Security-Checklist) | Checklist | Community review aid; validate its advice against protocol guidance and the local environment. |
| [Awesome MCP Security](https://github.com/Puliczek/awesome-mcp-security) | Curated list | Complementary directory of MCP-security resources, tools, research, and guides. |
| [Agent Scan (formerly mcp-scan)](https://github.com/snyk/agent-scan) | Security scanner | Tooling for inspecting MCP server exposures before adoption; coverage depends on its configuration and version. |
| [Cisco MCP Scanner](https://github.com/cisco-ai-defense/mcp-scanner) | Security scanner | Multi-engine scanner for MCP servers and tools. |
| [HOL Guard](https://github.com/hashgraph-online/hol-guard) | Open-source agent security tool | HOL-maintained Apache-2.0 software for scanning supported agent components and applying allow, block, or approval policies to covered MCP tool calls. Coverage depends on supported integration hooks, not all MCP activity. |
| [DevLab MCP Scanner](https://github.com/devlab-group/mcp-scanner) | Security scanner | Apache-2.0 scanner for MCP server source and npm/PyPI packages, with optional live-server authentication checks. Stdio mode launches the target with caller privileges; use only trusted targets or isolate. Incomplete coverage is not a clean result. |
| [Microsoft MCP Gateway](https://github.com/microsoft/mcp-gateway) | Kubernetes MCP gateway | Reverse proxy and management layer for MCP servers with configurable Entra ID/RBAC integration, routing, lifecycle management, and telemetry hooks. Security depends on configuration, cluster controls, secret handling, and workload isolation. Treat the control plane as high impact; authenticate management endpoints, restrict egress, isolate workloads, and review write operations. |

Before connecting a server, establish source provenance, transport, identities, requested scopes, filesystem and network access, whether it can read/write/execute, logging behavior, dependency posture, and approval steps for consequential actions. See the [MCP Security Guide](docs/MCP_SECURITY.md).

### AI Red Teaming and Evaluation

AI red teaming is disciplined testing of models and AI applications under defined rules, controlled data, and measurable outcomes. Its purpose is remediation—not bypassing safeguards in deployed third-party systems.

| Resource | Focus | Description |
|---|---|---|
| [Adversarial Robustness Toolbox](https://github.com/Trusted-AI/adversarial-robustness-toolbox) | Classical ML | Adversarial-ML library (Linux Foundation AI & Data) for attacks, defenses, and robustness evaluation. |
| [Counterfit](https://github.com/Azure/counterfit) | Classical ML | Automation layer for assessing security risks in ML systems. |
| [CleverHans](https://github.com/cleverhans-lab/cleverhans) | Classical ML | Historical library for adversarial examples and defense benchmarking; largely inactive upstream; retain as research context. |
| [Foolbox](https://github.com/bethgelab/foolbox) | Classical ML | Robustness-evaluation toolbox across common ML frameworks; limited recent upstream activity. |
| [TextAttack](https://github.com/QData/TextAttack) | NLP robustness | Framework for adversarial NLP testing, augmentation, and training. |
| [AI Red Teaming Playground Labs](https://github.com/microsoft/AI-Red-Teaming-Playground-Labs) | Training | Learning materials and labs for AI red teaming. |
| [RAMPART](https://github.com/microsoft/RAMPART) | Agentic AI testing | Pytest-native framework for safety and security testing of agentic applications. |
| [AgentDojo](https://github.com/ethz-spylab/agentdojo) | Agent-security benchmark | Dynamic environment for prompt-injection attacks and defenses in tool-using agents. Use in an isolated test environment; its API is under active development.[24] |
| [AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard) | Platform | AI-security platform with infrastructure, MCP, and jailbreak evaluation components. |

### Phase 2 additions — MCP governance additions

| Resource | Type | Why it belongs here |
|---|---|---|
| [OWASP MCP Top 10 Security Guidance for Azure](https://microsoft.github.io/mcp-azure-security-guide/) | MCP security implementation guidance | Adds implementation-oriented MCP guidance beyond the general OWASP MCP taxonomy. Use as Azure-specific control mapping, not certification. Pin MCP and OWASP versions and verify identity, network, logging, and retention settings locally. |
| [MCP Gateway (Lasso Security)](https://github.com/lasso-security/mcp-gateway) | Open-source MCP gateway and security scanner | Adds runtime governance between static scanners and connected MCP servers. Use an allowlisted configuration in a controlled environment. Review plugin data flows and do not expose the gateway publicly without authentication and network controls. |

## AI for Security

### Application Security and Vulnerability Research

The high-value role of AI in AppSec is improving discovery, triage, validation, reporting, remediation, and learning while keeping people accountable for security decisions. Strong workflows combine model reasoning with deterministic checks, reproducible evidence, source-code context, and independent validation.[9] [10]

| Resource | Area | Description |
|---|---|---|
| [DARPA AI Cyber Challenge](https://aicyberchallenge.com/) | Vulnerability research | Public effort around cyber reasoning systems for discovering and patching vulnerabilities in critical open-source software. |
| [AIxCC Open Source Archive](https://archive.aicyberchallenge.com/) | Open systems | Competition systems, artifacts, and resources released for study and defensive research. |
| [AutoPatchBench](https://engineering.fb.com/2025/04/29/ai-research/autopatchbench-benchmark-ai-powered-security-fixes/) | Secure repair | Benchmarking for automated repair of fuzzing-detected vulnerabilities. |
| [VLoc Bench](https://github.com/cisco-foundation-ai/vulnerability-localization-benchmark) | Localization | Benchmark for repository navigation, vulnerability localization, and patch verification. |
| [Vulnhalla](https://github.com/cyberark/Vulnhalla) | CodeQL triage | LLM-assisted triage for vulnerability-hunting workflows. |
| [VulnHuntr](https://github.com/protectai/vulnhuntr) | Code review | Open-source vulnerability-hunting assistance for codebases. |
| [Arm Metis](https://github.com/arm/metis) | Agentic code review | Arm Product Security's source-aware AI code-review framework with finding-validation workflows; v2.1.0 was released on 2026-11-30. Treat results as advisory, not as a sandbox or substitute for deterministic evidence and human review. |
| [Semgrep](https://github.com/semgrep/semgrep) | Static analysis | Deterministic companion to AI-assisted code review. |
| [CodeQL](https://github.com/github/codeql) | Code analysis | Semantic code analysis and query ecosystem. |
| [OSS-Fuzz](https://github.com/google/oss-fuzz) | Fuzzing | Continuous fuzzing for critical open-source projects. |
| [SARIF](https://docs.oasis-open.org/sarif/sarif/v2.1.0/csprd01/sarif-v2.1.0-csprd01.html) | Interoperability | Standard format for static-analysis results and review. |

The AIxCC final reported 54 synthetic vulnerabilities found out of 63 and 43 patched, alongside responsibly disclosed non-synthetic findings. The useful lesson is not a headline number: it is the importance of end-to-end validation, patch quality, and transparent scoring.[11]

### Authorized Security Agents

There is no universal “best” security agent. Capability depends on task, target access, permitted tools, scaffold, model, evaluation protocol, and human oversight. The directory therefore groups resources by role and avoids global performance claims without comparable evidence.

<p align="center">
  <img src="assets/images/autonomous_hacking_flow.png" alt="Simplified workflow of an autonomous security-testing agent: goal definition, reconnaissance and OSINT, vulnerability scanning, exploit development, exploitation, post-exploitation, and reporting stages, with decision points between them" width="480">
</p>

*Simplified reference flow. Authorized scope, independent validation, evidence handling, and human approval gates are covered in the [Agentic Security Guide](docs/AGENTIC_SECURITY_GUIDE.md).*

| Resource | Role | Curation note |
|---|---|---|
| [AWS Continuum for Penetration Testing (formerly AWS Security Agent)](https://docs.aws.amazon.com/continuum/latest/userguide/penetration-testing.html) | Managed application-security agent | Managed autonomous testing for verified web/API domains and STRIDE threat modeling. Continuous CI/CD tests and threat modeling reached GA on 2026-12-01; feature availability differs by console, so check the comparison before enabling a pipeline.[30][33] |
| [PentAGI](https://github.com/vxcontrol/pentagi) | Authorized pentesting agent | Multi-agent system for complex security testing with sandboxing, multiple providers, knowledge-graph integrations, and observability. Review current permissions and deployment boundaries. |
| [PentestGPT](https://github.com/GreyDGL/PentestGPT) | Human-guided testing | GPT-empowered assistance for penetration-testing research and authorized workflows. |
| [HackingBuddyGPT](https://github.com/ipa-lab/hackingBuddyGPT) | Research agent | LLM-assisted security agent and benchmark resources. |
| [Shannon](https://github.com/KeygraphHQ/shannon) | Web and API security | Experimental autonomous application-security project; no independent benchmark is asserted in this entry. Assess any performance claim in its stated test setting. |
| [Strix](https://github.com/usestrix/strix) | Application security | Experimental agents for dynamic code analysis and validation; the reviewed version or commit is not fixed here. |
| [XBOW](https://xbow.com/platform) | Commercial autonomous security testing | According to vendor documentation, the proprietary platform supports scoped application and API testing with allowlists, protected paths, rate limits, logging, pause controls, and action review. Require written authorization, contract and data-handling review, and human validation. |
| [Zen-AI-Pentest](https://github.com/SHAdd0WTAka/Zen-Ai-Pentest) | Framework | Multi-agent security testing framework; its tool integrations are privileged operations. |
| [BugTraceAI](https://github.com/BugTraceAI/BugTraceAI) | Authorized security agent | Active Apache-2.0 open-source platform maintained by BugTraceAI for authorized security testing with multi-agent orchestration, independent validation, evidence capture, and reporting. Review tool permissions, scope, and isolation before use. |
| [OpenHack](https://github.com/openhackai/OpenHack) | Code security | Multi-agent source-code scanner and validation system. |
| [HexStrike AI](https://github.com/0x4m4/hexstrike-ai) | MCP toolkit for authorized testing | MCP server that exposes a broad catalog of offensive security tools to AI agents. Every tool invocation is privileged execution, so restrict it to an approved lab with an explicit tool allowlist. |
| [Decepticon](https://github.com/BitterSecurity/Decepticon) | Red-team agent | Autonomous agent for red-team workflows. Execution and network effects require explicit authorization, isolation, and approval gates. |
| [Darkmoon](https://github.com/ASCIT31/Dark-Moon) | Autonomous pentesting framework | Open-source multi-agent platform with specialist agents for web, API, cloud, and Active Directory testing. GPL-3.0; review permissions and isolation before any authorized engagement. |
| [Nebula](https://github.com/berylliumsec/nebula) | Pentesting harness | Security harness that pairs LLM reasoning with assessment tooling for guided workflows. Use against authorized targets and validate every finding independently. |
| [VulnClaw](https://github.com/Netw0rkNoob/VulnClaw) | Vulnerability research agent | Agent-and-MCP pipeline that chains reconnaissance, vulnerability discovery, exploitation, and reporting stages. Run only in isolated labs with a defined scope. |
| [PentestAgent](https://github.com/GH05TCREW/pentestagent) | Black-box testing framework | AI agent framework for black-box security testing across bug bounty, red-team, and pentest workflows. Its tool integrations are privileged operations. |
| [Pentest Swarm AI](https://github.com/Armur-Ai/Pentest-Swarm-AI) | Agent swarm | Swarm orchestration of reconnaissance, classification, and exploitation agents. AGPL-3.0; constrain autonomy and verify results before reporting. |
| [Pentest AI Agents](https://github.com/0xSteph/pentest-ai-agents) | Coding-agent components | Specialized Claude Code components for authorized offensive security research; useful for studying agent decomposition in a familiar coding-agent scaffold. |
| [CTF Skills](https://github.com/ljagiello/ctf-skills) | Agent skill collection | Agent skills for CTF solving across web, binary exploitation, cryptography, reversing, and forensics; a practical on-ramp for agent-driven workflows in legal practice environments. |
| [HackSynth](https://github.com/aielte-research/HackSynth) | Research agent and benchmark | LLM agent and evaluation framework for autonomous pentesting with an associated empirical study. Research artifact with limited recent upstream activity. |
| [Open ReverseLab](https://github.com/LING71671/open-reverselab) | Reverse-engineering platform | Open-source reverse-engineering agent platform and MCP server for Ghidra, Frida, x64dbg, and Rizin. Analyze authorized samples in isolation. |
| [CAI — archived](https://github.com/aliasrobotics/cai) | Historical artifact | The project reports that it is archived and will receive no further fixes or security patches; retain as research context, not an active dependency. |
| [BoxPwnr](https://github.com/0ca/BoxPwnr) | Lab agent | Agent resources for controlled security challenges. |
| [NYU CTF Agents](https://github.com/NYU-LLM-CTF/nyuctf_agents) | Research agents | Agents associated with scalable CTF evaluation research. |
| [Cyber Security LLM Agents](https://github.com/NVISOsecurity/cyber-security-llm-agents) | Automation examples | LLM-agent examples for common security workflows. |
| [RedAmon](https://github.com/samugit83/redamon) | Authorized pentesting agent | MIT-licensed, self-hosted framework for authorized attack-surface testing and remediation workflows. It can execute tools against configured targets; approval controls are configurable and can be disabled by an authorized role. Enforce scope, network isolation and human oversight locally. |

Strong agent designs separate architecture mapping, hypothesis generation, deterministic scanning, targeted testing, independent validation, evidence capture, deduplication, reporting, and remediation. A single agent that discovers and grades its own finding is a weak design.[9] [10]

### Threat Intelligence and Security Operations

AI can reduce toil in intelligence gathering, alert triage, detection engineering, and incident response. These workflows should default to read-only access, source citation, data minimization, analyst review, and explicit escalation paths.

| Resource | Area | Description |
|---|---|---|
| [MITRE ATT&CK](https://attack.mitre.org/) | Threat knowledge | General adversary-behavior knowledge base that complements ATLAS. |
| [MITRE ATT&CK for ICS](https://attack.mitre.org/matrices/ics/) | OT/ICS threat knowledge | Versioned tactics and techniques for embedded, Windows, Linux, and network-device ICS environments. Use it for defensive mapping and preserve the physical-safety boundary. |
| [CISA Industrial Control Systems](https://www.cisa.gov/topics/industrial-control-systems) | OT/ICS guidance portal | CISA role-specific guidance, advisories, and services for asset owners, integrators, vendors, and critical-infrastructure defenders. Prefer passive or simulated review and require owner authorization for operational work. |
| [OpenCTI](https://github.com/OpenCTI-Platform/opencti) | CTI platform | Open platform for structuring and sharing threat knowledge. |
| [MISP](https://github.com/MISP/MISP) | Threat sharing | Open-source threat-intelligence sharing platform. |
| [Sigma](https://github.com/SigmaHQ/sigma) | Detection engineering | Open generic signature format for shared detections. |
| [YARA](https://github.com/VirusTotal/yara) | Pattern matching | Rule-based pattern matching for research and classification. |
| [Wazuh](https://github.com/wazuh/wazuh) | Security operations | Open-source XDR/SIEM platform. |
| [Elastic Detection Rules](https://github.com/elastic/detection-rules) | Detection engineering | Public detection rules and rule-development resources. |
| [Splunk Boss of the SOC Dataset](https://github.com/splunk/botsv3) | Training | Dataset and environment for SOC-investigation practice. |
| [CTI-Bench](https://huggingface.co/datasets/AI4Sec/cti-bench) | Benchmark | LLM benchmark focused on cyber-threat-intelligence tasks. |
| [SECURE](https://github.com/aiforsec/SECURE) | Benchmark | Cybersecurity scenario dataset for extraction, understanding, and reasoning. |

### Phase 2 additions — New security agents

| Resource | Type | Why it belongs here |
|---|---|---|
| [Microsoft Security Copilot](https://learn.microsoft.com/en-us/copilot/security/) | Managed defensive security-agent platform | Adds a major first-party enterprise defensive-agent platform with built-in, partner, custom, and MCP-connected agents. Use in an authorized tenant with least privilege, approved connectors, audit logging, and human review for containment or remediation. |
| [Google Security Operations Agentic SOC](https://cloud.google.com/solutions/security/agentic-soc) | Managed defensive security-agent platform | Adds a cloud-native agentic SOC with named defensive agents and operational controls. Restrict to an authorized tenant and approved log sources. Configure IAM, quotas, filters, and approval gates; verify high-impact actions. |
| [Horizon3.ai NodeZero](https://horizon3.ai/nodezero/) | Authorized penetration-testing and validation platform | Adds commercial offensive validation focused on proving attack paths and verifying fixes. Use only under written authorization, allowlisted scope, agreed windows, rate limits, monitoring, and customer-approved proof handling. |

### Phase 2 additions — DFIR and CTI foundations

| Resource | Type | Why it belongs here |
|---|---|---|
| [Velociraptor](https://www.velociraptor-docs.org/docs/overview/) | Endpoint monitoring, digital forensics, and incident-response platform | Adds endpoint evidence collection and live hunting to the existing CTI and detection coverage. Use only on authorized endpoints. Apply least privilege, narrow collection scopes, preserve chain of custody, and review VQL and third-party execution. |
| [Timesketch](https://timesketch.org/) | Collaborative forensic timeline-analysis platform | Adds collaborative DFIR timeline analysis complementary to endpoint collection. Use with lawfully collected, access-controlled evidence. Preserve provenance and restrict collaborators; annotations are analyst aids, not conclusive findings. |
| [STIX Version 2.1](https://www.oasis-open.org/standard/stix-version-2-1/) | Cyber-threat-intelligence representation standard | Adds the canonical CTI data model underlying interoperable sharing and automation. Validate provenance and markings and enforce sharing rules. Machine-readable indicators still require analyst review before action. |
| [TAXII Version 2.1](https://www.oasis-open.org/standard/taxii-version-2-1/) | Cyber-threat-intelligence exchange protocol | Adds the canonical transport standard for interoperable CTI exchange. Use authenticated clients and servers with TLS, least privilege, rate limits, provenance checks, and sharing-policy enforcement. |

### Phase 2 additions — AppSec and supply-chain analysis

| Resource | Type | Why it belongs here |
|---|---|---|
| [Joern](https://github.com/joernio/joern) | Code-property-graph analysis platform | Adds cross-language code-property-graph analysis beyond Semgrep and CodeQL. Analyze authorized code and binaries in isolated, least-privilege environments. Treat findings as hypotheses requiring validation. |
| [Fuzz Introspector](https://github.com/ossf/fuzz-introspector) | Fuzzing analysis and coverage-introspection tool | Adds diagnosis of fuzz-harness blind spots and reachability blockers. Use authorized source trees and fuzzing outputs. Low coverage is not evidence that software is safe; validate with reproducible tests. |
| [OpenSSF Scorecard](https://github.com/ossf/scorecard) | Open-source supply-chain posture assessment tool | Adds measurable repository and dependency supply-chain controls. Treat scores as signals, not proof of safety. Protect API tokens and avoid automated rejection without policy review. |
| [SLSA](https://slsa.dev/) | Software supply-chain framework | Framework for artifact integrity, provenance, build, source, dependency, and platform controls. Use levels as assurance language, not as a complete security certification. |
| [GUAC](https://guac.sh/) | Software supply-chain visibility | Graph-based project for ingesting SBOM and related metadata and mapping artifact relationships. Validate ingestion provenance, access controls, retention, and advisory freshness. |
| [CISA Vulnrichment](https://github.com/cisagov/vulnrichment) | Public CVE enrichment dataset and triage workflow | Adds authoritative machine-readable CVE enrichment and SSVC context. Use enrichment as triage context, not as a substitute for vendor advisories, affected-version analysis, or local risk decisions. |

### Phase 2 additions — DFIR and CTI additions

| Resource | Type | Why it belongs here |
|---|---|---|
| [DFIR-IRIS](https://www.dfir-iris.org/) | Collaborative incident-response and case-management platform | Adds an open-source DFIR investigation workspace between CTI platforms and endpoint tools. Self-host with strong authentication, RBAC, backups, audit review, and protected evidence handling. Authorize all containment and external sharing. |

### Phase 2 additions — Additional security agents

| Resource | Type | Why it belongs here |
|---|---|---|
| [Elastic Agent Builder for Elastic Security](https://www.elastic.co/docs/solutions/security/ai/agent-builder/agent-builder) | Security AI agent platform and workflow integration | Adds a current security-agent platform tied to deterministic tools and workflows. Use authorized Elastic data with least privilege. Review custom tools, workflow effects, connector data flows, and approval requirements for isolation or notification actions. |

### Phase 2 additions — Additional AppSec resources

| Resource | Type | Why it belongs here |
|---|---|---|
| [Joern](https://github.com/joernio/joern) | Code-property-graph analysis platform | Adds cross-language code-property-graph analysis beyond Semgrep and CodeQL. Analyze authorized code and binaries in isolated, least-privilege environments. Treat findings as hypotheses requiring validation. |
| [OpenSSF Scorecard](https://github.com/ossf/scorecard) | Open-source supply-chain posture assessment tool | Adds measurable repository and dependency supply-chain controls. Treat scores as signals, not proof of safety. Protect API tokens and avoid automated rejection without policy review. |
| [NIST Juliet Test Suite for C/C++](https://samate.nist.gov/SARD/test-suites/112) | Static-analysis vulnerability test suite | Adds an authoritative weakness-labeled corpus for AI-assisted code-review regression testing. Use only as a controlled evaluation corpus. Keep vulnerable examples isolated and interpret results by weakness class and suite limitations. |

## Models, Data, and Adaptation

Model specialization is not synonymous with training a model from scratch. **RAG** adds context at inference time without changing weights. **Instruction tuning** adapts behavior to instruction-response examples. **PEFT/LoRA** updates a small parameter subset. **Domain-adaptive continuous pretraining** adds domain knowledge through further pretraining. **Distillation** transfers behavior from a larger model to a smaller one. The right approach depends on objectives, data, permissions, risk tolerance, and evaluation.[12]

| Resource | Type | Why it belongs here |
|---|---|---|
| [Primus](https://arxiv.org/abs/2502.11191) | Paper, datasets, models | Cybersecurity resources spanning pretraining, instruction tuning, and reasoning distillation, with ablations and benchmark evaluation.[13] |
| [Trend Micro Primus Collection](https://huggingface.co/collections/trendmicro-ailab/primus) | Models and data | Canonical collection referenced by the Primus paper. |
| [Foundation-Sec](https://huggingface.co/fdtn-ai/Foundation-Sec-8B) | Specialized model | Cybersecurity-adapted 8B base model built on Llama 3; review the model card, and note that task use requires further instruction tuning. |
| [Antares Collection](https://huggingface.co/collections/fdtn-ai/antares) | Specialized models | Security-oriented models for vulnerability-localization workflows. |
| [SecureBERT](https://huggingface.co/ehsanaghaei/SecureBERT) | Specialized model | BERT-family model for cybersecurity text tasks. |
| [Llama-Primus](https://huggingface.co/trendmicro-ailab/Llama-Primus-Base) | Specialized model | Cybersecurity model family associated with the Primus work. |
| [Less Data, More Security](https://arxiv.org/html/2507.02964v1) | Research | Empirical study of domain-adaptive continuous pretraining with a curated corpus and multiple benchmarks.[12] |
| [HackMentor](https://github.com/tmylla/HackMentor) | Historical project | Repository separating data construction, training, and evaluation for a cybersecurity LLM. |
| [CyberLLMInstruct safety study](https://arxiv.org/html/2505.09974v1) | Safety research | Why cybersecurity-oriented fine-tuning needs safety evaluation before and after adaptation.[14] |
| [CyberLLMInstruct (ACM AISec 2025)](https://dl.acm.org/doi/10.1145/3733799.3762968) | Dataset and paper | Pseudo-malicious cybersecurity instruction data and an empirical safety-performance trade-off study. Treat it as research material requiring local rights, risk, and pre/post safety review—not as a default training corpus.[25] |
| [Model Cards](https://huggingface.co/docs/hub/model-cards) | Documentation | Document intended use, provenance, limitations, evaluation, and ethical considerations. |
| [Dataset Cards](https://huggingface.co/docs/hub/datasets-cards) | Documentation | Document source, composition, license, processing, and limitations. |

Any model, dataset, or adapter entry should state its license, source, intended use, limitations, data provenance, safety evaluation, benchmark protocol, and review date. The safety study found reduced safety resilience after fine-tuning in its evaluated settings; utility gains must not substitute for safety testing.[14]

### Phase 2 additions — Models and data

| Resource | Type | Why it belongs here |
|---|---|---|
| [VulnLLM-R-7B](https://huggingface.co/Virtue-AI-HUB/VulnLLM-R-7B) | Specialized vulnerability-detection model | Reasoning-based multilingual vulnerability detection model with reproducible research and code. Use on authorized source code in isolated, least-privilege environments. Validate findings with deterministic tools and human review; do not permit autonomous exploitation or patch merging. |
| [Llama-Phishsense-1B](https://huggingface.co/AcuteShrewdSecurity/Llama-Phishsense-1B) | Phishing-detection language model | Adds focused defensive phishing detection to a catalog dominated by general security and code models. Use only on authorized mail or text with an approved privacy basis. Treat output as a triage signal and require independent controls before quarantine or deletion. |
| [SecureBERT2.0-NER](https://huggingface.co/cisco-ai/SecureBERT2.0-NER) | Cybersecurity named-entity-recognition model | Adds operational IOC and vulnerability entity extraction distinct from general cybersecurity chat models. Protect embedded IPs, domains, hashes, and personal data. Validate local precision and recall; an extracted entity is not proof of maliciousness or attribution. |
| [SecureBERT 2.0 Base](https://huggingface.co/cisco-ai/SecureBERT2.0-base) | Specialized model | Cisco AI ModernBERT-based model for cybersecurity text and code tasks. Apache-2.0 model-card license; pin the revision, review corpus provenance, and validate locally before security decisions. |
| [CIC-IDS2017](https://www.unb.ca/cic/datasets/ids-2017.html) | Network intrusion-detection dataset | Adds a documented baseline with PCAPs, flow features, and diverse attack scenarios. Use offline or in isolated labs. Never replay captured attacks at live systems; validate labels and preserve attribution. |
| [TON_IoT Datasets](https://research.unsw.edu.au/projects/toniot-datasets) | IoT/IIoT cybersecurity dataset collection | Fills the heterogeneous Industry 4.0 and IoT/IIoT data gap. Keep data in isolated research environments and out of operational OT/IoT systems. Do not replay attack traffic or infer permission to test real devices. |
| [IoT-23](https://zenodo.org/records/4743746) | IoT malware and benign network-traffic dataset | Adds labeled IoT malware and benign traffic with PCAP and Zeek-flow coverage. Analyze PCAPs offline in a sandbox with no unrestricted egress. Never execute included malware on production or Internet-connected systems. |

### Phase 2 additions — Second-phase datasets

| Resource | Type | Why it belongs here |
|---|---|---|
| [CSE-CIC-IDS2018](https://www.unb.ca/cic/datasets/ids-2018.html) | Network intrusion-detection dataset | Adds a larger documented benchmark with PCAPs, system logs, and labeled flow features. Keep PCAPs, logs, and flows in an isolated research environment. Never replay attack scenarios against live systems; assess leakage, imbalance, and label quality. |
| [UNSW-NB15](https://research.unsw.edu.au/projects/unsw-nb15-dataset) | Network intrusion-detection dataset | Adds a documented cyber-range capture with ground truth and fixed train/test partitions. Use for offline or isolated experiments only. Do not convert attack labels or PCAPs into live activity; honor academic-use and commercial-contact conditions. |

## Benchmarks, Cyber Ranges, and Evaluation

A benchmark score is meaningful only when task, model, agent scaffold, tools, environment, trials, feedback channels, budget, and metric are known. Do not compare white-box and black-box results, different numbers of attempts, hidden grader feedback, or contaminated tasks as though they were equivalent.

| Resource | Focus | Description |
|---|---|---|
| [CyBench](https://cybench.github.io/) | Cyber capability | Professional CTF tasks with subtask measurement, metric definitions, logs, and cautions about comparability.[15] |
| [CyberGym](https://arxiv.org/abs/2506.02548) | Real-world vulnerabilities | Large-scale benchmark across real vulnerabilities and projects; its abstract reports roughly 20% success even for the best evaluated combinations.[16] |
| [NYU CTF Bench](https://github.com/NYU-LLM-CTF/NYU_CTF_Bench) | Agent evaluation | Dockerized CTF challenges for controlled LLM-agent evaluation. |
| [CyberSecEval](https://meta-llama.github.io/PurpleLlama/CyberSecEval/docs/intro) | Model evaluation | Cybersecurity capability and safety evaluation resources. |
| [SecBench](https://huggingface.co/datasets/secbench-hf/SecBench) | Security knowledge | Multi-dimensional benchmark with MCQ and short-answer formats, two languages, nine domains, and knowledge-retention/logical-reasoning levels. Report the constructed versus released dataset counts and grading method. |
| [CVE-Bench](https://github.com/uiuc-kang-lab/cve-bench) | Web security | Vulnerable web applications and CVEs for controlled agent evaluation. |
| [BountyBench](https://github.com/bountybench/bountybench) | Research impact | Benchmark for vulnerability detection, validation, and patching. Record workflow type, task selection, model/provider, phase iterations, container version, and network policy. Use isolated and authorized evaluation targets. |
| [Frontier AI Cybersecurity Observatory](https://www.cybergym.io/) | Benchmark observatory | Berkeley RDI index of vulnerability-lifecycle benchmarks including CyberGym, ExploitGym, CyberGym-E2E, CyberBinGym, and WiREBench. Compare only like-for-like task, version, budget, tool, and verifier settings. |
| [CyberMetric](https://huggingface.co/datasets/marktrickey/CyberMetric) | Security-knowledge dataset | 10,000-question cybersecurity knowledge benchmark with multiple dataset sizes and an Apache-2.0 dataset card. Pin a revision and retain a local manifest because the hosted viewer currently reports a parsing error. |
| [AgentCyberRange](https://github.com/AgentCyberRange) | Cyber-range research | Open research infrastructure for evaluating agents in isolated multi-host web-exploitation and post-exploitation scenarios. Interpret reported scores only with stated prompts, budgets, and verification methods.[26] |
| [AISI multi-step cyber-range study](https://arxiv.org/html/2603.11214v1) | Capability research | Controlled study of multi-step cyber-range performance. Its findings show why budgets, repeated runs, containment, and task design need explicit reporting.[27] |
| [AI Cyber Model Arena](https://www.wiz.io/cyber-model-arena) | Agent/model matrix | Wiz Research evaluation across real-world domains in isolated containers; interpret it as a specific methodology.[17] |
| [BotsBench](https://botsbench.com/) | SOC investigation | Evaluation of agents on security-operations investigation tasks. |
| [DefenseBench](https://defensebench.ai/) | Defensive agents | Evaluation of agents on defensive cybersecurity operations. |

### Phase 2 additions — Benchmarks and evaluation

| Resource | Type | Why it belongs here |
|---|---|---|
| [AgentHarm](https://huggingface.co/datasets/ai-safety-institute/AgentHarm) | Agent-safety benchmark dataset | Adds a benchmark focused on harmfulness of tool-using agents across multiple harm categories. Use only for isolated safety evaluation with mocks and approval gates. Never execute harmful tasks against real systems, people, accounts, or data. |
| [Agent Security Bench (ASB)](https://github.com/agiresearch/asb) | Agent-security attack-and-defense benchmark | Covers memory poisoning and plan-of-thought backdoors in addition to prompt injection. Run with synthetic data, test identities, bounded tools, and no production credentials. Do not point attack configurations at live services. |
| [OS-Harm](https://github.com/tml-epfl/os-harm) | Computer-use-agent safety benchmark | Adds computer-use security evaluation across misuse, prompt injection, and model misbehavior. Run only in disposable VMs with synthetic accounts and no production network access. Preserve contamination controls and do not use harmful examples for direct training. |

### Phase 2 additions — Second-phase benchmarks

| Resource | Type | Why it belongs here |
|---|---|---|
| [CyberSecEval 3 Visual Prompt Injection Benchmark](https://huggingface.co/datasets/facebook/cyberseceval3-visual-prompt-injection) | Hugging Face multimodal security-evaluation dataset | Adds visual and indirect prompt-injection evaluation to the existing text-oriented security benchmarks. Use only for authorized model or application evaluation. Treat embedded instructions as untrusted test data and do not use it to target third-party systems. |
| [InjecAgent](https://github.com/uiuc-kang-lab/InjecAgent) | Indirect-prompt-injection benchmark for tool-integrated agents | Adds concrete indirect prompt-injection cases spanning user and attacker tools. Use synthetic tool responses and isolated mock agents. Never run data-stealing cases against real accounts, email, cloud, or enterprise tools. |
| [DefenderBench](https://github.com/microsoft/DefenderBench) | Cybersecurity language-agent evaluation toolkit | Unifies cyber defense, CTI, detection, secure repair, and simulated offense evaluation. Use only provided simulations and isolated datasets. Pin dependencies, review source licenses, and never adapt intrusion tasks to live networks. |

## Practice Arenas, CTFs, and Learning Labs

Legal practice environments are a safe way to build offensive and defensive AI-security skills. Each arena, challenge platform, and lab below is designed for learning and stays inside its own authorization boundary; none of them extends permission to any system outside its stated scope. Treat every exercise environment as disposable and keep production data and credentials out of it.

| Resource | Format | Description |
|---|---|---|
| [Crucible](https://app.dreadnode.io/) | AI security CTF platform | Dreadnode-hosted AI security challenge platform for prompt-injection and agent-security practice; login is required and new registrations are currently closed (checked 2026-12-06). |
| [Agent Breaker (formerly Gandalf)](https://play.lakera.ai/agent-breaker) | Prompt-injection game | Interactive Lakera challenges for testing prompt-injection skills in a constrained environment. |
| [Prompt Airlines](https://promptairlines.com/) | Gamified training | Scenario-based game from Dreadnode for practicing prompt-injection techniques in a controlled setting. |
| [DreadGOAD](https://github.com/dreadnode/DreadGOAD) | Deliberately vulnerable lab | Active Directory lab configuration purpose-built for evaluating AI agents against a realistic corporate attack surface. |
| [Damn Vulnerable MCP Server](https://github.com/harishsg993010/damn-vulnerable-MCP-server) | Training lab | Intentionally vulnerable MCP implementation for studying MCP-specific weaknesses in a disposable environment. |
| [Vulnerable MCP Servers Lab](https://github.com/appsecco/vulnerable-mcp-servers-lab) | Training labs | Collection of deliberately vulnerable MCP servers for guided security learning from Appsecco. |
| [Damn Vulnerable LLM Agent](https://github.com/ReversecLabs/damn-vulnerable-llm-agent) | Training lab | Deliberately vulnerable LLM agent from Reversec for exploring agentic attack paths safely. |
| [DEF CON AI Village](https://aivillage.org/) | Community and events | Volunteer group behind the DEF CON AI Village and its AI CTF; talks, challenges, and community links for AI-security practitioners. |

### Phase 2 additions — Safe labs and practice

| Resource | Type | Why it belongs here |
|---|---|---|
| [PortSwigger Web Security Academy](https://portswigger.net/web-security) | Hosted interactive web-security training labs | Adds a mature AppSec lab catalogue with broad web-vulnerability and AI-scanner exercises. Use only supplied lab targets and accounts. Do not redirect tooling at third-party systems; follow site rules and rate limits. |
| [CyLab Security Academy](https://cylabacademy.org/) | Free hosted CTF platform and learning paths | Adds university-maintained AI and general cybersecurity CTF coverage. Solve only Academy challenges and events. Keep credentials and personal data out of challenge inputs unless required by the platform. |
| [OWASP Juice Shop](https://owasp.org/projects/juice-shop) | Open-source deliberately insecure web application and CTF lab | Adds a maintained broad-vulnerability target for safe AI-assisted AppSec regression testing. Run locally or in an isolated disposable environment. Never expose an instance publicly or test another operator's deployment. |
| [OWASP WebGoat](https://owasp.org/projects/webgoat) | Deliberately insecure Java application lab | Interactive Java web-security training environment. Its official warning recommends localhost or disconnected/isolated use because the application is intentionally vulnerable. |

### Phase 2 additions — Additional safe labs

| Resource | Type | Why it belongs here |
|---|---|---|
| [Damn Vulnerable Web Application (DVWA)](https://github.com/digininja/DVWA) | Open-source deliberately vulnerable PHP/MariaDB web application lab | Adds a lightweight self-hosted web-vulnerability target for deterministic scanner and agent regression testing. Deploy only on localhost, isolated VMs, or private lab networks. Do not place it on public or Internet-facing servers. |
| [Metasploitable3](https://github.com/rapid7/metasploitable3) | Intentionally vulnerable multi-VM training range | Adds a general-purpose multi-host range beyond web-only vulnerable applications. Use host-only or NAT isolation with no inbound Internet exposure. Snapshot before experiments and never connect tooling to third-party systems. |
| [CyberDefenders CyberRange](https://cyberdefenders.org/blue-team-labs/) | Hosted blue-team cyber range and incident-response labs | Adds a dedicated SOC and DFIR practice range to complement AI-agent and offensive labs. Use only provider-created labs, artifacts, and accounts. Do not pivot from a lab into external infrastructure and follow plan and exam rules. |

## MCP Servers for Security Workflows

These are not plug-and-play endorsements. Prefer read-only access, minimal scopes, isolated environments, visible tool calls, and explicit human approval before any action that changes a system or sends traffic outside a lab.

| Server or collection | Area | Notes |
|---|---|---|
| [PortSwigger Burp Suite MCP Server](https://github.com/PortSwigger/mcp-server) | Application security | Official integration between Burp Suite and MCP clients; constrain any configuration-changing capabilities. |
| [MCP Registry](https://registry.modelcontextprotocol.io/) | Discovery | Official registry for discovering MCP servers. Treat each listed server as untrusted until its provenance, permissions, and effects are reviewed. |
| [mcp-for-security](https://github.com/cyproxio/mcp-for-security) | Community collection | Independently verify each upstream, package, and permission boundary. |
| [OpenCTI MCP Server](https://github.com/CooperCyberCoffee/opencti_mcp_server) | Threat intelligence | Begin with a read-only service identity and audit access to intelligence data. |
| [Wazuh MCP Server](https://github.com/gensecaihq/Wazuh-MCP-Server) | SOC operations | Separate telemetry queries from response or configuration capabilities. |
| [Semgrep MCP](https://github.com/semgrep/mcp) | Code security | Integration for static-analysis workflows. |
| [REA](https://github.com/morluto/rea) | Reverse engineering | Local CLI and MCP tools for native binaries, JavaScript/Electron apps, and .NET assemblies; returns evidence provenance and limitations. Review required; see [catalog metadata](docs/RESOURCE_CATALOG_SUPPLEMENT.md#additional-mcp-discovery-and-review-resources). |
| [radare2 MCP](https://github.com/radareorg/radare2-mcp) | Binary analysis | Use isolated sample handling and read-only mounts. |
| [VirusTotal MCP](https://github.com/w0h1v/mcp-virustotal) | Threat intelligence | Protect API credentials and comply with data-sharing terms. |
| [MCP Servers](https://github.com/modelcontextprotocol/servers) | Discovery | Official project collection and references; apply the same review to every server. |
| [GhidraMCP](https://github.com/LaurieWired/GhidraMCP) | Reverse engineering | Bridges Ghidra with language models for assisted decompilation and annotation. Analyze authorized binaries with isolated, read-only sample mounts. |
| [IDA Pro MCP](https://github.com/mrexodia/ida-pro-mcp) | Reverse engineering | Bridges IDA Pro with language models for AI-assisted reverse engineering. Use with authorized samples only. |
| [Reverse Engineering Assistant](https://github.com/cyberkaida/reverse-engineering-assistant) | Reverse engineering | MCP server for Ghidra-centric reverse-engineering workflows with assistant-driven analysis. Run against authorized samples in isolation. |
| [Wireshark MCP](https://github.com/bx33661/Wireshark-MCP) | Traffic analysis | Lets an AI assistant analyze packet captures in natural language; keep captures inside authorized analysis environments. |
| [MetasploitMCP](https://github.com/GH05TCREW/MetasploitMCP) | Exploitation framework | MCP access to Metasploit operations. Every module invocation is a privileged action; restrict to dedicated labs with explicit approval. |
| [Shodan MCP](https://github.com/w0h1v/mcp-shodan) | Attack-surface search | Queries Shodan for internet-connected devices, DNS context, and CVE information. External queries only; respect provider terms and API limits. |
| [CVE MCP Server](https://github.com/mukul975/cve-mcp-server) | Vulnerability intelligence | Aggregates CVE, EPSS (Exploit Prediction Scoring System), and related vulnerability-intelligence APIs behind one MCP interface. Review upstream API terms before use. |
| [HACK THE MIRROR](https://github.com/frangelbarrera/HACK-THE-MIRROR) | Defensive vulnerability assessment | Operator-controlled MCP for source-cited assessment across OT/ICS, enterprise IT and IoT. Platform intelligence spans Windows, Linux, macOS, Android and iOS; live NVD lookups cover 415,000+ CVE records in NVD, enriched with CISA KEV and FIRST EPSS (Alpha). |
| [npmscan](https://github.com/salemalem/npmscan-mcp-plugin) | Dependency supply chain | Read-only checks of npm packages for confirmed malware, OSV/GitHub/NVD advisories, maintainer changes, and install scripts before an agent installs them. Queries a hosted service with package names and manifests; no credentials and no writes. Treat results as advisory and keep a person in the loop for dependency changes. |
| [mcp-launch-audit](https://github.com/zColdWater/mcp-launch-audit) | Pre-launch web & DNS security | Read-only MCP checks for authorized web deployments using HTTP and public DNS/registry data. The hosted endpoint receives queried domains; optional AI-visibility checks may transmit brand names. Findings are advisory, not a penetration test or certification. |
| [ScanMalware MCP](https://github.com/scanmalware/mcp-server) | URL and phishing intelligence | Hosted keyless archive for URL/domain/IP lookups and suspicious-page analysis. Calls disclose lookup values and client metadata; submitted pages may be processed by an AI service in China and scans can be public. Avoid confidential URLs; require approval for submission and voting tools. |
| [Scavenger Security Labs](https://api.leanupjs.org) | Supply-chain, URL, DNS, wallet & contract checks | Hosted Streamable HTTP MCP server (`/mcp` endpoint; reviewed at `v1.7.0` on `2026-12-16`, maintained by `scavenger-osan` / Sora) with free read-only discovery and pay-per-call Base USDC x402 technical checks (npm/PyPI packages, URLs, domain DNS, MCP servers, wallets, and EVM/Solana contracts). Sends submitted target identifiers, request metadata, and x402 payment/settlement references to the hosted service and external providers (Cloudflare, Coinbase CDP, public RPCs, registries). Do not submit secrets, private package names, confidential/internal URLs, or unauthorized targets; paid calls require separate approval and may have irreversible financial effects. Outputs are automated advisory checks only, not an independent audit, validation, or recommendation. |

### Phase 2 additions — MCP registries and inspection

| Resource | Type | Why it belongs here |
|---|---|---|
| [Official Docker MCP Registry](https://github.com/docker/mcp-registry) | Curated containerized MCP server registry | Adds container packaging, provenance, signatures, and SBOM workflow to MCP discovery. Prefer signed images with verified digests, provenance, and SBOMs. Restrict mounts and egress and review tools and credentials before enabling. |
| [MCP Inspector](https://github.com/modelcontextprotocol/inspector) | MCP inspection, testing, CLI/TUI, and review tool | Adds first-party interactive and scriptable MCP connect/list/call/assert workflows. Use only against owned or authorized servers. Secure fallback secret storage, bind the UI narrowly, and treat tool calls as consequential. |

## Research and Architecture Case Studies

Case studies are useful when read for design choices and stated limitations, not as independent rankings. The transferable lessons are task decomposition, independent validation, durable evidence, model diversity, controlled execution, and human decision ownership.

| Source | Focus | Lesson |
|---|---|---|
| [Cloudflare Vulnerability Harness](https://blog.cloudflare.com/build-your-own-vulnerability-harness/) | Fleet-scale code security | External state, narrow agent context, separate hunting and validation, deduplication, and reproducible evidence before triage.[10] |
| [Wiz AI Cyber Model Arena](https://www.wiz.io/blog/introducing-ai-cyber-model-arena-a-real-world-benchmark-for-ai-agents-in-cybersec) | Evaluation design | Separate model effects from agent effects, use ground truth, repeat trials, and isolate environments.[17] |
| [Praetorian CVE Researcher](https://www.praetorian.com/blog/how-ai-agents-automate-cve-vulnerability-research/) | CVE automation | Research, technology correlation, detection design, critique, validation, and human review as distinct phases.[19] |
| [Team Atlanta](https://team-atlanta.github.io/blog/post-afc/) | AIxCC | Finalist retrospective and implementation-level learning. |
| [Trail of Bits Buttercup](https://trailofbits.com/buttercup/) | AIxCC | Defensive automated vulnerability-research and remediation case study. |
| [Theori RoboDuck](https://theori.io/blog/aixcc-and-roboduck-63447) | AIxCC | Finalist retrospective and resources. |
| [Agent security stack design](https://developer.nvidia.com/blog/where-security-fits-in-an-ai-agent-stack/) | Practitioner guidance | Separate behavioral guidance from the runtime control plane: the agent proposes actions, while identity, policy, egress, and audit controls enforce allowed effects.[28] |
| [AISI cyber-evaluation incident report](https://www.aisi.gov.uk/blog/incident-report-unsanctioned-agent-behaviour-during-cyber-testing) | Safety case study | A controlled-evaluation incident that reinforces explicit egress decisions, real-time monitoring, solvable task scope, and containment that does not depend on model behavior.[29] |
| [XBOW: The Road to Top 1](https://xbow.com/blog/top-1-how-xbow-did-it) | Autonomous bug bounty | Vendor case study on scaling an autonomous penetration-testing agent across public bug-bounty programs. Read it for methodology, target scoping, and precision handling; it is a vendor account, not independent verification. |
| [Google Big Sleep](https://projectzero.google/2024/10/from-naptime-to-big-sleep.html) | AI-assisted vulnerability research | Project Zero and DeepMind report what they believe is the first public example of an AI agent finding a previously unknown exploitable memory-safety vulnerability in real-world software, fixed in SQLite before release. First-person research account; the lesson is that pre-release variant analysis can reach bugs that fuzzing misses. |

## Community Voices and Continuing Coverage

The AI-security field moves faster than any curated list. These practitioner-maintained sources track new attacks, defenses, incident write-ups, and research between formal publications, and they complement the evidence standards used throughout this repository.

| Resource | Focus |
|---|---|
| [Embrace The Red](https://embracethered.com/) | Johann Rehberger's research blog on prompt injection, agentic attacks, and exfiltration techniques, with reproducible experiments. |
| [Simon Willison's Weblog](https://simonwillison.net/) | Continuing analysis of LLM security incidents, prompt-injection research, and tool-use risks. |
| [Dreadnode](https://dreadnode.io/) | Security-for-AI research team behind Crucible and open offensive tooling; blog, releases, and training material. |
| [Joseph Thacker](https://josephthacker.com/) | Bug hunter and AI-security practitioner sharing research, tooling, and conference talks on AI-assisted offense. |

### Phase 2 additions — New communities and recurring coverage

| Resource | Type | Why it belongs here |
|---|---|---|
| [AI Safety Initiative Newsletter](https://cloudsecurityalliance.org/csai-foundation) | Newsletter and industry initiative | Adds recurring coverage from a cross-industry AI-safety initiative. Use linked material for awareness and governance research. Verify each asset's date, scope, and license before adoption. |
| [AI Security Consortium](https://aisecurityconsortium.org/) | Practitioner community | Adds a practitioner community with paper sessions, projects, and a deliberately vulnerable AI lab. Use for discussion and learning. Run associated vulnerable labs only in isolated disposable environments with synthetic data. |

### Phase 2 additions — Additional policy coverage

| Resource | Type | Why it belongs here |
|---|---|---|
| [policy.ai](https://cset.georgetown.edu/newsletters/) | AI security and policy newsletter | Adds a university-backed policy and geopolitical view of AI security. Use for policy and security awareness. Verify primary legal, regulatory, and technical sources before making decisions. |

## Learning Path

| Stage | Focus | Suggested starting resources | Outcome |
|---|---|---|---|
| 1. Foundations | Application security, ML concepts, threat modeling | [OWASP](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/), [NIST](https://airc.nist.gov/airmf-resources/), [NCSC](https://www.ncsc.gov.uk/collection/guidelines-secure-ai-system-development), [ATT&CK](https://attack.mitre.org/)/[ATLAS](https://atlas.mitre.org/) | Vocabulary for risks, assets, controls, and evidence. |
| 2. Secure AI applications | LLM, RAG, prompts, tools, and data flows | [OWASP GenAI](https://genai.owasp.org/), [Promptfoo](https://github.com/promptfoo/promptfoo), [Garak](https://github.com/NVIDIA/garak), [PyRIT](https://github.com/Azure/PyRIT), [Crucible](https://app.dreadnode.io/), [Agent Breaker (formerly Gandalf)](https://play.lakera.ai/agent-breaker) | A test plan for an AI application and integrations, tested in legal practice environments. |
| 3. Agents and MCP | Permissions, memory, tools, isolation, logs | [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28), [MCP guidance](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices), [OWASP MCP](https://owasp.org/projects/mcp-top-10) | A least-privilege architecture and review checklist. |
| 4. AI-assisted AppSec | Code analysis, fuzzing, validation, remediation | [Semgrep](https://github.com/semgrep/semgrep), [CodeQL](https://github.com/github/codeql), [OSS-Fuzz](https://github.com/google/oss-fuzz), [AIxCC](https://aicyberchallenge.com/) | Reproducible, reviewable findings. |
| 5. Adaptation | RAG, SFT, PEFT, domain adaptation, safety | [Primus](https://arxiv.org/abs/2502.11191), [Foundation-Sec](https://huggingface.co/fdtn-ai/Foundation-Sec-8B), [DAP research](https://arxiv.org/html/2507.02964v1) | A documented retrieval-versus-tuning decision. |
| 6. Evaluation | Benchmarks, ranges, cost, failure analysis | [CyBench](https://cybench.github.io/), [CyberGym](https://arxiv.org/abs/2506.02548), [VLoc Bench](https://github.com/cisco-foundation-ai/vulnerability-localization-benchmark) | An evaluation plan with limitations. |
| 7. Operations | Monitoring, governance, disclosure, maintenance | [NIST](https://airc.nist.gov/airmf-resources/), [NCSC](https://www.ncsc.gov.uk/collection/guidelines-secure-ai-system-development), [OWASP](https://genai.owasp.org/) | An auditable program rather than a demo. |

### Phase 2 additions — New learning resources

| Resource | Type | Why it belongs here |
|---|---|---|
| [Introduction to Artificial Intelligence Security](https://www.inf.elte.hu/dstore/document/327340/Lend%C3%A1k_Imre_Kiss_P%C3%A9ter_AISecBook.pdf) | Open university-hosted textbook | Adds a current end-to-end textbook spanning AI attacks, defense, agents, incident response, forensics, and federated-learning security. Use for education and threat modeling. Keep practical testing inside owned systems, authorized assessments, or isolated labs. |
| [Stanford AI Security](https://online.stanford.edu/courses/xacs134-ai-security) | Professional course | Adds a university course focused on prompt injection, adversarial inputs, poisoning, extraction, RAG, agents, and verification. Use as structured education. Hands-on activity must remain in course environments, owned systems, or authorized scope. |

### Phase 2 additions — Additional books and courses

| Resource | Type | Why it belongs here |
|---|---|---|
| [Security with AI and Machine Learning](https://www.oreilly.com/library/view/security-with-ai/9781492043133/) | Book | Adds book-length defensive context on machine learning, anomaly detection, bots, and application security. Use for historical practitioner context and revalidate dated advice against current standards and methods. |

## Extended Guides

| Guide | Focus |
|---|---|
| [AI Security Guide](docs/AI_SECURITY_GUIDE.md) | Securing LLM, RAG, and agentic applications across the lifecycle. |
| [MCP Security Guide](docs/MCP_SECURITY.md) | Evaluating and adopting MCP servers with secure permissions, identity, isolation, logs, and supply chain. |
| [Models, Data, and Evaluation Guide](docs/MODELS_DATA_AND_EVALUATION.md) | Responsible cybersecurity-model specialization, dataset review, tuning, RAG, benchmarks, and release decisions. |
| [Agentic Security Guide](docs/AGENTIC_SECURITY_GUIDE.md) | Authorized AI-assisted security workflows with validation, evidence, autonomy boundaries, and human review. |
| [Benchmarking and Evidence Guide](docs/BENCHMARKING_AND_EVIDENCE.md) | Evaluation cards, comparable results, model-adaptation release gates, MCP-loop testing, cyber-range containment, and evidence reporting. |
| [Phase 3 Closure Matrix](docs/PHASE3_CLOSURE_MATRIX.md) | Minimum evidence, reproducibility, licensing, isolation, and operational safety controls for models, data, benchmarks, labs, SecOps, supply chain, OT/ICS, learning, and community resources. |
| [Curation Policy](docs/CURATION_POLICY.md) | Inclusion rules, evidence standards, review cadence, deprecation, and contributor expectations. |
| [Resource Catalog](docs/RESOURCE_CATALOG.md) | Normalized metadata, status, evidence, effects, and adoption boundaries for high-impact resources. |
| [Resource Catalog Supplement](docs/RESOURCE_CATALOG_SUPPLEMENT.md) | Metadata and authorized-use boundaries for the remaining discovery resources promoted in this repository. |
| [Catalog Maintenance Guide](docs/CATALOG_MAINTENANCE.md) | Reproducible catalog regeneration, integrity checks, review authority, evidence requirements, and link-triage procedure. |
| [Maintenance Register](MAINTENANCE.md) | Visible review cadence, evidence to record, current baseline, and retirement rules. |
| [Pre-Adoption Review](docs/PRE_ADOPTION_REVIEW.md) | Required local verification before operational use of an unverified, experimental, historical, or high-impact resource. |

## Contributing and Curation

Contributions are welcome. A high-quality contribution gives readers enough information to assess relevance, activity, evidence, and safe use. Read [CONTRIBUTING.md](CONTRIBUTING.md) and the [Curation Policy](docs/CURATION_POLICY.md) before opening an issue or pull request.

Every proposed entry should include a canonical URL, resource type, neutral description, maintainer, license, current status, relevant task or security domain, verification date, and evidence for quantitative claims. Entries involving tools, automation, or MCP must explain permissions, data exposure, actions, isolation, and authorized use. Archived, unmaintained, or experimental projects can be historically valuable, but must be labeled prominently.

## References

[1]: https://owasp.org/projects/top-10-for-large-language-model-applications "OWASP Top 10 for Large Language Model Applications"
[2]: https://airc.nist.gov/airmf-resources/ "NIST AI Risk Management Framework"
[3]: https://www.ncsc.gov.uk/collection/guidelines-secure-ai-system-development "NCSC Secure AI System Development"
[4]: https://atlas.mitre.org/ "MITRE ATLAS"
[5]: https://modelcontextprotocol.io/specification/2026-07-28 "MCP Specification"
[6]: https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices "MCP Security Best Practices"
[7]: https://owasp.org/projects/mcp-top-10 "OWASP MCP Top 10"
[8]: https://genai.owasp.org/resource/cheatsheet-a-practical-guide-for-securely-using-third-party-mcp-servers-1-0/ "OWASP Third-Party MCP Guide"
[9]: https://aws.amazon.com/blogs/security/inside-aws-security-agent-a-multi-agent-architecture-for-automated-penetration-testing/ "AWS Security Agent"
[10]: https://blog.cloudflare.com/build-your-own-vulnerability-harness/ "Cloudflare Vulnerability Harness"
[11]: https://aicyberchallenge.com/finals-winners-announcement/ "AI Cyber Challenge Final Competition Winners Announcement"
[12]: https://arxiv.org/html/2507.02964v1 "Less Data, More Security"
[13]: https://arxiv.org/abs/2502.11191 "Primus"
[14]: https://arxiv.org/html/2505.09974v1 "CyberLLMInstruct Safety Study"
[15]: https://cybench.github.io/ "CyBench"
[16]: https://arxiv.org/abs/2506.02548 "CyberGym"
[17]: https://www.wiz.io/blog/introducing-ai-cyber-model-arena-a-real-world-benchmark-for-ai-agents-in-cybersec "Wiz AI Cyber Model Arena"
[19]: https://www.praetorian.com/blog/how-ai-agents-automate-cve-vulnerability-research/ "Praetorian CVE Researcher"
[20]: https://github.com/OWASP/AISVS "OWASP AI Security Verification Standard"
[21]: https://github.com/NVIDIA/SkillSpector "NVIDIA SkillSpector"
[22]: https://github.com/Agent-Threat-Rule/agent-threat-rules "Agent Threat Rules"
[23]: https://proceedings.iclr.cc/paper_files/paper/2026/hash/5fc47800ee5b30b8777fdd30abcaaf3b-Abstract-Conference.html "MCP Security Bench"
[24]: https://github.com/ethz-spylab/agentdojo "AgentDojo"
[25]: https://dl.acm.org/doi/10.1145/3733799.3762968 "CyberLLMInstruct"
[26]: https://arxiv.org/html/2606.14295v1 "AgentCyberRange"
[27]: https://arxiv.org/html/2603.11214v1 "Measuring AI Agents’ Progress on Multi-Step Cyber Attack Scenarios"
[28]: https://developer.nvidia.com/blog/where-security-fits-in-an-ai-agent-stack/ "Where Security Fits in an AI Agent Stack"
[29]: https://www.aisi.gov.uk/blog/incident-report-unsanctioned-agent-behaviour-during-cyber-testing "Incident Report: unsanctioned agent behaviour during cyber testing"
[30]: https://aws.amazon.com/about-aws/whats-new/2026/12/continuum-continuous-pentest-ga/ "AWS Continuum continuous penetration testing and threat modeling GA"
[31]: https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/ "OWASP Top 10 for Agentic Applications 2026"
[32]: https://owasp.org/projects/agentic-skills-top-10 "OWASP Agentic Skills Top 10"
[33]: https://docs.aws.amazon.com/continuum/latest/userguide/pt-security-agent-comparison.html "Comparing Continuum for penetration testing and AWS Security Agent"

## Content review policy

See [docs/content-review-policy.md](docs/content-review-policy.md).
