import json, hashlib,csv
from pathlib import Path
p=Path(__file__).resolve().parent
root=p.parents[3]
a=json.loads((p/'assets.json').read_text())['assets']
assert len(a)==len({r['id'] for r in a})==47
assert {r['id'] for r in a}=={f'MV-AAC-{n:03}' for n in range(1,48)}
assert {r['id'] for r in a}=={r['stable_id'] for r in csv.DictReader((p/'semantic-audit.csv').open(encoding='utf-8-sig'))}
for r in a:
 f=root/r['path']; assert f.name==r['id']+'.png'
 assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
 assert all(r[k] for k in ('topic','subtopic','keywords','alt_text','licence_status','original_sha256'))
 assert r['source_id']==r['id']
 assert r['publication_status']=='private review; not approved for public release'
assert sum(r['semantic_disposition']=='edit' for r in a)==29
print('PASS: 47 distinct stable assets; 29 semantic revisions; 18 retained; checksums verified')
