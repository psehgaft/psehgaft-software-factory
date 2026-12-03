# Capstone: initialize a sample application

Generate a deterministic, local sample using the factory planner. It is a scaffold, not AI-generated code.

```bash
python3 scripts/factory.py init --size small --bundle python-ai --output ./demo-app
cd demo-app
python3 -m unittest -v
python3 app.py
```

In a second terminal:

```bash
curl --fail http://127.0.0.1:8081/healthz
```

Expected response: {"status":"ok"}. Stop the app with Ctrl+C. Review plan.json and document a release decision. The scaffold uses the Python standard library, not FastAPI; the bundle is planning metadata.

## Checkpoint
Tests pass, endpoint responds, and no production access or API calls occur.
