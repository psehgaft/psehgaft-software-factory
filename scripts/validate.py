import json
from pathlib import Path
r=Path(__file__).resolve().parents[1]
def load(p): return json.loads((r/p).read_text())
a=load('agents/catalog.json'); s=load('skills/catalog.json'); m=load('mcp-servers/catalog.json')
for items in (a,s,m): assert len({x['id'] for x in items})==len(items)
assert len(a)==60 and len(s)==219 and len(m)==50
sid={x['id'] for x in s}; mid={x['id'] for x in m}
for x in s: assert (r/x['path']).is_file(),x
for x in a:
 assert set(x['skills'])<=sid and set(x['mcp_candidates'])<=mid,x
for p,v in load('skills/profiles.json').items(): assert set(v)<=sid,p
print(f'Validated {len(a)} agents, {len(s)} skills, {len(m)} MCP capabilities')
