# Software Factory

AI-driven multi-agent software factory for S/M/L/XL applications. OpenShift-first, hybrid inference, provider-neutral interfaces.

## Start here
- [Architecture](docs/architecture.md)
- [Sizing](docs/sizing.md)
- [Calculators](docs/calculators.html)
- [Agents](agents/README.md)
- [Skills by language and technology](skills/README.md) · [Bundles](skills/profiles.json)
- [MCP capabilities](mcp-servers/README.md)
- [Security](docs/security.md)
- [Roadmap](docs/roadmap.md)
- [Workshop](workshop/README.md) · [Online workshop (once Pages is enabled)](https://psehgaft.github.io/psehgaft-software-factory/)

## Quick start
```bash
python3 scripts/validate.py
python3 -m http.server 8000 --bind 127.0.0.1
```
Open http://localhost:8000/workshop/ or http://localhost:8000/docs/calculators.html.

Design baseline, not a running autonomous factory. No production infrastructure or model server is deployed. No license selected. Capacity numbers are planning assumptions.
