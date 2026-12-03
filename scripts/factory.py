"""Offline planning and deterministic sample scaffold; no LLM or MCP execution."""
import argparse
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def load(name):
    return json.loads((ROOT / name).read_text())
def plan(size, bundle):
    profiles = load('skills/profiles.json')
    if bundle not in profiles:
        raise ValueError('Unknown bundle: ' + bundle)
    workflow = load(f'workflows/{size}/workflow.json')
    agents = load('agents/catalog.json')
    order = [1,2,10,19,29,31,32,40,47,48,57,7,3,4,6,11,13,14,17,18,23,33,34,41,53]
    ordered = [agents[i-1] for i in order] + [a for i,a in enumerate(agents,1) if i not in order]
    chosen = ordered[:workflow['profile_target']]
    return {'mode':'offline-design','size':size,'bundle':bundle,'workflow':workflow,
            'agents':[{'id':a['id'],'name':a['name'],'skills':sorted(set(a['skills'] + (profiles[bundle] if a['department']=='engineering' and a['id'] not in ('AG-29','AG-30') else []))),'mcp_candidates':a['mcp_candidates'],'permissions':a['permissions']} for a in chosen]}
APP = '''from http.server import BaseHTTPRequestHandler, HTTPServer
import json
def health():
    return {"status": "ok"}
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/healthz":
            self.send_error(404)
            return
        body = json.dumps(health()).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8081), Handler).serve_forever()
'''
TEST = '''import unittest
from app import health
class HealthTest(unittest.TestCase):
    def test_health(self):
        self.assertEqual(health(), {"status": "ok"})
'''
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command', choices=['plan','init'])
    p.add_argument('--size', choices=['small','medium','large','extra-large'], required=True)
    p.add_argument('--bundle', required=True, choices=sorted(load('skills/profiles.json')))
    p.add_argument('--output', type=Path, required=True)
    a=p.parse_args()
    data=json.dumps(plan(a.size,a.bundle),indent=2)+'\n'
    if a.command=='plan':
        with a.output.open('x') as f: f.write(data)
    else:
        a.output.mkdir(parents=True,exist_ok=False)
        (a.output/'plan.json').write_text(data)
        (a.output/'app.py').write_text(APP)
        (a.output/'test_app.py').write_text(TEST)
        (a.output/'README.md').write_text('# Offline sample\nRun python3 -m unittest -v, then python3 app.py.\n')
    print(a.output)
if __name__=='__main__': main()
