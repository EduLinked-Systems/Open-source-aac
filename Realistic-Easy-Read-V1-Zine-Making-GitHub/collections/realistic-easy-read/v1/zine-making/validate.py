import json, hashlib
from pathlib import Path
p=Path(__file__).resolve().parent
root=p.parents[3]
a=json.loads((p/'assets.json').read_text())['assets']
assert len(a)==len({r['id'] for r in a})==24
for r in a:
 f=root/r['path']; assert f.name==r['id']+'.png'
 assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
 assert all(r[k] for k in ('topic','subtopic','keywords','alt_text','licence_status'))
print('PASS: 24 assets')
