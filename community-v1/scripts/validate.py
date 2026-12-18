"""Check identities, manifest coverage, hashes and staged/legacy scope."""
import json,hashlib
from pathlib import Path
root=Path(__file__).resolve().parents[1];c=json.loads((root/'catalog.json').read_text());s=json.loads((root/'asset.schema.json').read_text())
ids=set();paths=set();missing=[];checked=0
for a in c['assets']:
 assert all(k in a and a[k] not in (None,'') for k in s['required']),a['id']
 assert a['id'].casefold() not in ids and a['repo_path'] not in paths,a['id'];ids.add(a['id'].casefold());paths.add(a['repo_path'])
 p=root/a['repo_path']
 if p.exists():
  if a.get('sha256'):assert hashlib.sha256(p.read_bytes()).hexdigest()==a['sha256'],a['id']
  checked+=1
 else:missing.append(a['id'])
assert len(ids)==c['asset_count']
if missing:
 assert all(a['retrieval_status']=='repository_path_verified' for a in c['assets'] if a['id'] in missing),'Missing staged asset'
 print('Staged package:',checked,'local assets checked;',len(missing),'existing repository assets not physically included; verify after upload')
else:print('Full checkout:',checked,'assets checked')
print('PASS: identity, required metadata, local hashes')
