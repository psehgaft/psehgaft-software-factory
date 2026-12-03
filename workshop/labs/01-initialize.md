# Initialize the factory

Install Python 3 and Git. Clone the repository and validate the baseline.

```bash
git clone https://github.com/psehgaft/psehgaft-software-factory.git
cd psehgaft-software-factory
python3 scripts/validate.py
python3 -m http.server 8000 --bind 127.0.0.1
```

Open http://localhost:8000/workshop/ in a browser. Keep the server running in a separate terminal. Stop it with Ctrl+C.

## Checkpoint
Expect 60 agents, 219 skills and 50 MCP capabilities. No GPU or API key required.
