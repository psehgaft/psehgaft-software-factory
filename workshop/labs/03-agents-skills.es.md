# Agentes y grupos de skills

Inspecciona los catálogos y selecciona el bundle python-ai.

```bash
python3 -m json.tool skills/profiles.json
python3 -m json.tool agents/engineering/backend-engineer.json
python3 scripts/factory.py plan --size small --bundle python-ai --output /tmp/factory-plan.json
cat /tmp/factory-plan.json
```

## Validación
El plan contiene 12 perfiles, skills resueltas y MCP candidatos. Los candidatos no otorgan permisos.
