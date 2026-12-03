# Software Factory workshop

English / Español. Five hands-on modules (~5 hours), no GPU or API key required. Based on the navigation and CSS of [Unified Workload Migration](https://github.com/psehgaft/UnifiedWorkloadMigration-Kubevirt).

Run from repository root:

```bash
python3 scripts/validate.py
python3 -m http.server 8000 --bind 127.0.0.1
```

Open http://localhost:8000/workshop/ or http://localhost:8000/workshop/index.en.html. GitHub Pages: select Settings > Pages > Source > GitHub Actions if not enabled. The workflow packages the workshop and reference documentation. The sample is offline and deterministic; AI runtime and actual MCP servers are not implemented.

- 30–45 min: [Initialize the factory](labs/01-initialize.md) / [Inicializar la fábrica](labs/01-initialize.es.md)
- 60 min: [Architecture and sizing](labs/02-architecture.md) / [Arquitectura y dimensionamiento](labs/02-architecture.es.md)
- 60 min: [Agents and skill bundles](labs/03-agents-skills.md) / [Agentes y grupos de skills](labs/03-agents-skills.es.md)
- 60 min: [MCP and security](labs/04-mcp-security.md) / [MCP y seguridad](labs/04-mcp-security.es.md)
- 90 min: [Capstone: initialize a sample application](labs/05-capstone.md) / [Capstone: inicializar una aplicación](labs/05-capstone.es.md)
