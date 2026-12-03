# Architecture blueprint

```mermaid
flowchart TD
 H[Human governance] --> O[Orchestrator / Temporal]
 O --> A[Specialized agents / LangGraph]
 A --> M[MCP gateway and policy]
 A --> L[LLM gateway]
 A --> K[Knowledge and memory]
 M --> T[Git / CI / sandboxes / platform]
 L --> V[vLLM / external APIs]
 K --> P[PostgreSQL / pgvector / object storage]
 T --> C[OpenShift / Kubernetes]
 V --> C
 P --> C
```

## Operating model
Discovery → classification → architecture → planning → implementation → independent review → acceptance → release → operations → continuous improvement. Use a dependency DAG, scoped workspaces and checkpoints; exchange artifacts rather than full transcripts. Human approval for production and destructive actions.

| Layer | Preferred | Alternatives |
|---|---|---|
| OS/platform | RHEL, OpenShift, OpenShift AI | Kubernetes, Kubeflow |
| Inference | vLLM, KServe | SGLang |
| Gateway | LiteLLM, Kuadrant | Kong |
| Orchestration | LangGraph, Temporal | CrewAI, Argo Workflows |
| Communication | MCP, A2A, Kafka | NATS |
| State and knowledge | PostgreSQL, pgvector, Valkey | Qdrant, Milvus, Neo4j |
| Storage | ODF/Ceph | S3 |
| Delivery | GitHub/GitLab, Tekton, Argo CD, Quay | Jenkins, Flux, Harbor |
| Automation | Ansible/AAP | Terraform/OpenTofu |
| Developer experience | Developer Hub, Dev Spaces | Backstage, Eclipse Che |
| Identity and policy | Keycloak, Vault, OPA | Kyverno, External Secrets |
| Observability | OpenTelemetry, Prometheus, Grafana, Loki | Langfuse, Phoenix |
| Security | Semgrep, SonarQube, Trivy, Cosign | Grype |
| Backup | OADP | Velero |

## Model routing
Tier 1: 3–8B lightweight; Tier 2: 14–32B coding; Tier 3: 70B+ reasoning; Tier 4: external frontier APIs if permitted; Tier 5: embeddings, reranking, vision. Illustrative token split 30/45/15/5/5%. Evaluate correctness, tool calling, latency and cost before selection.

## Agent contract
Versioned identity, skills, model route, budgets, MCP candidates, authorization, workspace, memory, output schema, quality gates and escalation. Catalog JSON is a design format, not a Kubernetes CRD. Enforce policy outside the model.
