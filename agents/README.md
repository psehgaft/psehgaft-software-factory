# Agent–Skill–MCP matrix

Design profiles; no runtime yet.

| ID | Role | Skills | MCP candidates |
|---|---|---|---|
| AG-01 | Factory Orchestrator | ai/agent-orchestration, ai/temporal, ai/token-budgeting | MCP-47, MCP-46, MCP-45, MCP-48 |
| AG-02 | Product Owner | product/backlog-management, product/acceptance-criteria, product/user-journeys | MCP-01, MCP-08, MCP-02 |
| AG-03 | Project Manager | product/scrum, product/kanban, product/risk-management | MCP-01, MCP-47, MCP-48 |
| AG-04 | Business Analyst | architecture/bpmn, architecture/uml, product/requirements-traceability | MCP-08, MCP-02, MCP-04 |
| AG-05 | Scrum Master | product/scrum, product/kanban | MCP-01, MCP-07 |
| AG-06 | Technical Lead | architecture/clean-architecture, delivery/git, product/requirements-traceability | MCP-09, MCP-12, MCP-22 |
| AG-07 | FinOps Manager | operations/finops, ai/token-budgeting | MCP-45, MCP-49 |
| AG-08 | Governance Auditor | product/risk-management, security/iso-27001 | MCP-48, MCP-29 |
| AG-09 | Enterprise Architect | architecture/togaf, architecture/archimate, architecture/c4 | MCP-04, MCP-02 |
| AG-10 | Solution Architect | architecture/c4, architecture/adr, architecture/ddd | MCP-04, MCP-02, MCP-03 |
| AG-11 | Software Architect | architecture/solid, architecture/clean-architecture, architecture/hexagonal-architecture | MCP-04, MCP-12 |
| AG-12 | Cloud Architect | platform/openshift, platform/kubernetes, platform/aws | MCP-04, MCP-30 |
| AG-13 | Data Architect | data/data-modeling, data/postgresql, data/neo4j | MCP-04, MCP-13 |
| AG-14 | Integration Architect | architecture/openapi, architecture/asyncapi, data/kafka | MCP-04, MCP-14 |
| AG-15 | AI Architect | ai/rag, ai/mcp, ai/llm-routing | MCP-41, MCP-42, MCP-43 |
| AG-16 | UX Researcher | product/user-journeys, quality/wcag | MCP-05, MCP-08 |
| AG-17 | UI UX Designer | product/design-systems, product/figma, quality/wcag | MCP-05, MCP-18 |
| AG-18 | Frontend Engineer | languages/typescript, frameworks/react, frameworks/angular | MCP-09, MCP-10, MCP-11, MCP-12, MCP-19 |
| AG-19 | Backend Engineer | languages/java, languages/python, languages/go, frameworks/quarkus | MCP-09, MCP-10, MCP-11, MCP-12, MCP-19 |
| AG-20 | Full Stack Engineer | frameworks/react, frameworks/fastapi, data/postgresql | MCP-09, MCP-10, MCP-11, MCP-19 |
| AG-21 | Mobile Engineer | frameworks/flutter, languages/kotlin, languages/swift | MCP-09, MCP-10, MCP-11, MCP-19 |
| AG-22 | API Engineer | architecture/openapi, architecture/graphql, architecture/grpc | MCP-09, MCP-14, MCP-19 |
| AG-23 | Database Engineer | data/postgresql, data/mariadb, languages/sql | MCP-13, MCP-11 |
| AG-24 | Data Engineer | data/etl, data/kafka, data/spark | MCP-13, MCP-11 |
| AG-25 | AI ML Engineer | ai/pytorch, ai/transformers, ai/model-evaluation | MCP-41, MCP-42, MCP-11 |
| AG-26 | Agent Engineer | ai/langgraph, ai/mcp, ai/agent-orchestration | MCP-11, MCP-46, MCP-47 |
| AG-27 | Legacy Engineer | languages/cobol, frameworks/jakarta-ee, architecture/soap | MCP-09, MCP-12, MCP-11 |
| AG-28 | Modernization Engineer | architecture/strangler-fig, architecture/clean-architecture | MCP-09, MCP-12, MCP-19 |
| AG-29 | Code Reviewer | architecture/solid, security/secure-coding, security/semgrep | MCP-09, MCP-12, MCP-22 |
| AG-30 | Documentation Engineer | product/markdown, product/asciidoc, product/technical-writing | MCP-02, MCP-09 |
| AG-31 | QA Architect | quality/atp, product/requirements-traceability | MCP-19, MCP-20, MCP-48 |
| AG-32 | Unit Test Engineer | quality/junit, quality/pytest, quality/jest | MCP-19, MCP-11 |
| AG-33 | Integration Test Engineer | quality/testcontainers, quality/contract-testing | MCP-20, MCP-11 |
| AG-34 | E2E Test Engineer | quality/playwright, quality/cypress, quality/selenium | MCP-18, MCP-20 |
| AG-35 | Performance Engineer | quality/k6, quality/jmeter, quality/gatling | MCP-21, MCP-35 |
| AG-36 | Accessibility Engineer | quality/wcag, quality/axe | MCP-18, MCP-20 |
| AG-37 | Chaos Engineer | quality/chaos-testing, operations/slo | MCP-30, MCP-35 |
| AG-38 | Acceptance Test Engineer | quality/bdd, quality/gherkin, quality/atp, quality/uat | MCP-20, MCP-48 |
| AG-39 | Security Architect | security/stride, security/zero-trust, security/owasp | MCP-04, MCP-28 |
| AG-40 | Application Security Engineer | security/sast, security/dast, security/sca | MCP-22, MCP-23, MCP-24 |
| AG-41 | DevSecOps Engineer | security/sbom, security/cosign, security/slsa | MCP-25, MCP-27, MCP-33 |
| AG-42 | Penetration Testing Agent | security/owasp, security/dast | MCP-24, MCP-11 |
| AG-43 | IAM Engineer | security/oauth2, security/oidc, security/saml, security/rbac | MCP-28, MCP-30 |
| AG-44 | Compliance Engineer | security/iso-27001, security/iso-42001, security/nist-ssdf | MCP-29, MCP-48 |
| AG-45 | AI Security Engineer | security/prompt-injection-defense, ai/model-evaluation | MCP-42, MCP-48 |
| AG-46 | Privacy Engineer | security/privacy, security/rbac | MCP-29, MCP-48 |
| AG-47 | Platform Engineer | platform/openshift, platform/kubernetes, platform/helm | MCP-30, MCP-33 |
| AG-48 | DevOps Engineer | delivery/tekton, delivery/jenkins, delivery/github-actions | MCP-33, MCP-17 |
| AG-49 | GitOps Engineer | delivery/argo-cd, delivery/flux, platform/kustomize | MCP-34, MCP-09 |
| AG-50 | Automation Engineer | platform/ansible, platform/aap, platform/terraform | MCP-31, MCP-32 |
| AG-51 | Network Engineer | platform/networking, platform/dns, platform/tls | MCP-30, MCP-35 |
| AG-52 | Storage Engineer | platform/ceph, platform/odf, platform/csi | MCP-30, MCP-40 |
| AG-53 | SRE Engineer | operations/slo, operations/sli, operations/incident-management | MCP-35, MCP-39 |
| AG-54 | Observability Engineer | operations/prometheus, operations/grafana, operations/opentelemetry | MCP-35 |
| AG-55 | Release Manager | delivery/semantic-versioning, security/cosign | MCP-33, MCP-34, MCP-27 |
| AG-56 | Support Engineer | operations/rca, operations/runbooks | MCP-35, MCP-39 |
| AG-57 | Knowledge Engineer | ai/rag, ai/embeddings, data/pgvector | MCP-03, MCP-43, MCP-44 |
| AG-58 | Context Engineer | ai/context-engineering, ai/token-budgeting | MCP-45, MCP-50 |
| AG-59 | Model Evaluation Engineer | ai/model-evaluation, ai/transformers | MCP-42, MCP-41 |
| AG-60 | Continuous Improvement Agent | product/process-mining, ai/model-evaluation | MCP-42, MCP-48, MCP-47 |
