# Software Factory

AI-driven multi-agent software factory for S/M/L/XL applications. OpenShift-first, hybrid inference, provider-neutral interfaces.

> Design baseline, not a running autonomous factory. No production infrastructure or model server is deployed. No license selected. Capacity numbers are planning assumptions.

## What it is

A design blueprint for building software with a factory of specialized AI agents instead of a single assistant: agents are organized by role, equipped with skills by language and technology, and connected through planned MCP capabilities, all under human governance.

- **60 specialized agents** (AG-01–AG-60) in 7 departments — architecture, engineering, governance, intelligence, operations, quality, security — from Factory Orchestrator and Product Owner to FinOps Manager and Governance Auditor. See the [agent–skill–MCP matrix](agents/README.md).
- **219 skills** by language and technology (Python, Java, JavaScript/TypeScript, Go, Rust, C#, Kotlin, Swift, React, Angular, Spring Boot, Quarkus, FastAPI, OpenShift, Kubernetes, RHEL, and more), grouped into 7 ready-made bundles. See the [skill registry](skills/README.md).
- **50 planned MCP capabilities** (MCP-01–MCP-50) — project management, documentation, Git, sandbox, code intelligence, testing, security, observability, model registry, FinOps — deny by default, grouped by trust boundary. See the [MCP registry](mcp-servers/README.md).
- **S/M/L/XL sizing** for applications and for the factory itself (agents, GPUs, tokens, CAPEX), with a 10-stage delivery workflow per size: discovery → classification → architecture → planning → implementation → independent review → acceptance → release → operations → continuous improvement.
- **Offline planning tooling**: `scripts/factory.py` generates a deterministic plan (or a sample application scaffold) for a given size and skill bundle — no LLM or MCP execution involved.
- **Bilingual hands-on workshop** (English / Español): 5 labs, ~5 hours, no GPU or API key required. See [workshop](workshop/README.md).

## Contents

| Path | What it holds |
|---|---|
| [docs/architecture.md](docs/architecture.md) | Architecture blueprint: operating model, preferred/alternative stack, model routing tiers |
| [docs/sizing.md](docs/sizing.md) | Application and factory sizing tables (S/M/L/XL), token and cost equations |
| [docs/calculators.html](docs/calculators.html) | Interactive sizing calculators (open in a browser) |
| [docs/security.md](docs/security.md) | Security and quality gates per size, reference frameworks |
| [docs/roadmap.md](docs/roadmap.md) | Phased roadmap (weeks 1–52) and success metrics |
| [agents/](agents/README.md) | 60 agents + `catalog.json` and the agent–skill–MCP matrix |
| [skills/](skills/README.md) | 219 skills + `catalog.json` and bundle definitions (`profiles.json`) |
| [mcp-servers/](mcp-servers/README.md) | 50 planned MCP capabilities + `catalog.json` |
| [workflows/](workflows/) | Delivery workflow per size (`small`, `medium`, `large`, `extra-large`) |
| [scripts/](scripts/) | `factory.py` (offline planner/scaffolder), `validate.py` (catalog consistency checks) |
| [workshop/](workshop/README.md) | Bilingual workshop: labs, slides, prerequisites, reference material |

## Requirements

- Python 3 (for `scripts/validate.py`, `scripts/factory.py`, and serving the workshop locally).
- No GPU, no API key, and no model server are needed to explore the design or run the workshop.

## Quick start

```bash
python3 scripts/validate.py
python3 -m http.server 8000 --bind 127.0.0.1
```

Open http://localhost:8000/workshop/ or http://localhost:8000/docs/calculators.html.
The workshop is also published via GitHub Pages (once enabled): https://psehgaft.github.io/psehgaft-software-factory/

## Usage — planning with `factory.py`

Generate an offline plan for an application of a given size with a given skill bundle:

```bash
python3 scripts/factory.py plan --size medium --bundle python-ai --output plan.json
```

Or scaffold a deterministic sample application (a small HTTP service with a `/healthz` endpoint and a unit test):

```bash
python3 scripts/factory.py init --size small --bundle typescript-web --output ./sample-app
```

Sizes: `small`, `medium`, `large`, `extra-large`.
Bundles: `java-enterprise`, `python-ai`, `typescript-web`, `go-cloud-native`, `openshift-platform`, `dotnet`, `mobile`.

Validate that the catalogs stay consistent (60 agents, 219 skills, 50 MCP capabilities; every agent skill and MCP reference resolves; every skill file exists):

```bash
python3 scripts/validate.py
```

## Workshop

Five hands-on modules (~5 hours), English / Español, based on the navigation and CSS of [Unified Workload Migration](https://github.com/psehgaft/UnifiedWorkloadMigration-Kubevirt):

| Module | Time | Lab |
|---|---|---|
| Initialize the factory | 30–45 min | [labs/01-initialize.md](workshop/labs/01-initialize.md) |
| Architecture and sizing | 60 min | [labs/02-architecture.md](workshop/labs/02-architecture.md) |
| Agents and skill bundles | 60 min | [labs/03-agents-skills.md](workshop/labs/03-agents-skills.md) |
| MCP and security | 60 min | [labs/04-mcp-security.md](workshop/labs/04-mcp-security.md) |
| Capstone: initialize a sample application | 90 min | [labs/05-capstone.md](workshop/labs/05-capstone.md) |

Each lab has a Spanish version (`.es.md`). See [workshop/prerequisites.md](workshop/prerequisites.md) before starting.

## Architecture

Operating model: discovery → classification → architecture → planning → implementation → independent review → acceptance → release → operations → continuous improvement. Work is exchanged as artifacts through a dependency DAG with scoped workspaces and checkpoints. Human approval is required for production and destructive actions.

Preferred stack (alternatives in [docs/architecture.md](docs/architecture.md)):

| Layer | Preferred |
|---|---|
| OS / platform | RHEL, OpenShift, OpenShift AI |
| Inference | vLLM, KServe |
| Gateway | LiteLLM, Kuadrant |
| Orchestration | LangGraph, Temporal |
| Communication | MCP, A2A, Kafka |
| State and knowledge | PostgreSQL, pgvector, Valkey |
| Storage | ODF / Ceph |
| Delivery | GitHub / GitLab, Tekton, Argo CD, Quay |
| Automation | Ansible / AAP |
| Identity and policy | Keycloak, Vault, OPA |
| Observability | OpenTelemetry, Prometheus, Grafana, Loki |
| Security | Semgrep, SonarQube, Trivy, Cosign |

Model routing: Tier 1 (3–8B lightweight) → Tier 2 (14–32B coding) → Tier 3 (70B+ reasoning) → Tier 4 (external frontier APIs if permitted) → Tier 5 (embeddings, reranking, vision).

## Sizing at a glance

| Metric | S | M | L | XL |
|---|---:|---:|---:|---:|
| LOC (indicative) | ≤10K | 10–50K | 50–250K | 250K–1M+ |
| Components | 1–3 | 3–10 | 10–40 | 40–150+ |
| Active agents | 3–5 | 6–12 | 12–25 | 25–60 |
| Enabled profiles | 12 | 25 | 40 | 60 |
| GPUs | 1–2 | 2–4 | 4–8 | 16–32 |
| CAPEX (USD) | 5–15K | 25–80K | 150–500K | 750K–2.5M |

Classify by risk, domains, interfaces, criticality and non-functional requirements — LOC alone is insufficient. Factory scale is independent of application size. Full tables, token budgets and cost equations: [docs/sizing.md](docs/sizing.md).

## Security and quality gates

Deny by default; workload identity; project-scoped tools; isolated ephemeral sandboxes; egress allowlists; short-lived secrets kept outside prompts; tool output treated as untrusted; independent review; human production approval; quotas, kill switch, audit, tenant isolation, backup and recovery.

| Gate | S | M | L | XL |
|---|---|---|---|---|
| Unit / independent review / integration / SAST / SCA / secrets / SBOM | Required | Required | Required | Required |
| Coverage target | 70% | 80% | 85% | 90% |
| E2E | Basic | Required | Required | Required |
| DAST / performance | Risk-based | Basic / required | Required | Required |
| Threat model | Basic | Required | Required | Required |
| Production approval | Human | Human | Human | Human |

Reference frameworks: ISO/IEC/IEEE 12207, 42010; ISO/IEC 25010, 27001, 42001, 23894; NIST AI RMF and SSDF; OWASP ASVS and LLM Top 10; SLSA, SPDX, CycloneDX, OpenAPI, AsyncAPI, OpenTelemetry. Verify applicable versions before claiming compliance.

## Roadmap

| Phase | Weeks | Deliverable |
|---|---|---|
| 0 | 1–4 | Architecture, classification, threat model |
| 1 | 5–12 | 12 agents, Git, sandbox, CI, S pilot |
| 2 | 13–24 | 25 agents, RAG, durable workflows, M pilot |
| 3 | 25–36 | 40 agents, HA, L pilot |
| 4 | 37–52 | 60 profiles, multi-tenancy, XL pilot |

Targets: task success ≥90%, first-pass CI ≥80%, retry <15%, zero unauthorized tool executions, 100% required gates and requirements traceability, change failure <10%, GPU utilization 60–85%. Provisional goals, not measured results.

## Status and license

Design baseline: the agents, skills, MCP servers and workflows are definitions and plans, not a running autonomous factory. The sample produced by `factory.py init` is offline and deterministic; no AI runtime and no actual MCP servers are implemented.

No license selected yet.
