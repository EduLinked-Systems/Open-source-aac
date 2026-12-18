"""Deterministic local retrieval, JSON output; Python standard library only."""
import argparse,json,re
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('query');p.add_argument('--function',help='candidate communication function filter');p.add_argument('--topic',help='topic filter');p.add_argument('--limit',type=int,default=8);p.add_argument('--include-staged',action='store_true');p.add_argument('--include-reference',action='store_true');p.add_argument('--include-review',action='store_true');p.add_argument('--approved-only',action='store_true');args=p.parse_args()
def norm(x):return ' '.join(re.findall(r'[a-z0-9]+',str(x).lower()))
q=norm(args.query); tokens=set(q.split());rows=[]
for a in json.loads((Path(__file__).resolve().parents[1]/'catalog.json').read_text())['assets']:
 if args.function and args.function not in a.get('communication_function',[]):continue
 if args.topic and a.get('topic')!=args.topic:continue
 if not args.include_staged and a['retrieval_status']=='staged_not_uploaded':continue
 if not args.include_reference and a['asset_kind']=='reference_sheet':continue
 if not args.include_review and a.get('semantic_review_required'):continue
 if args.approved_only and not (a.get('release_status')=='approved' and a.get('licence_status') in ('approved','verified')):continue
 fields=[(a['id'],100),(a['plain_language_label'],60),(a['primary_concept'],50)]+[(s,45) for s in a.get('synonyms',[])]+[(a.get('alt_text',''),15)]+[(x,8) for x in a.get('keywords',[])]
 score=0
 for s,w in fields:
  n=norm(s);overlap=tokens & set(n.split())
  if n==q:score=max(score,w+20)
  elif q and q in n:score=max(score,w+10)
  elif overlap:score=max(score,w*len(overlap)/max(1,len(tokens)))
 if score>0:rows.append((score,a['id'],a))
print(json.dumps([dict(score=s,**a) for s,_,a in sorted(rows,key=lambda t:(-t[0],t[1]))[:args.limit]],ensure_ascii=False,indent=2))
