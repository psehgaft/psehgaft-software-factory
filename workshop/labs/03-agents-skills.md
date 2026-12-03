# Agents and skill bundles

Inspect the catalogs and choose the python-ai bundle.

```bash
python3 -m json.tool skills/profiles.json
python3 -m json.tool agents/engineering/backend-engineer.json
python3 scripts/factory.py plan --size small --bundle python-ai --output /tmp/factory-plan.json
cat /tmp/factory-plan.json
```

## Checkpoint
The plan contains 12 roles, resolved skills and candidate MCP IDs. Candidates do not grant access.
