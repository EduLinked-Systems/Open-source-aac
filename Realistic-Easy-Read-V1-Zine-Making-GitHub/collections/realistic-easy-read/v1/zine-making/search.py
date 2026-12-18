import json,sys,re
from pathlib import Path
a=json.loads(Path(__file__).with_name('assets.json').read_text())['assets']
q=set(re.findall(r'\w+', ' '.join(sys.argv[1:]).lower()))
def score(r):
 return len(q & set(re.findall(r'\w+', ' '.join([r['title'],r['topic'],r['subtopic'],*r['keywords'],r['easy_read_purpose']]).lower())))
print(json.dumps(sorted([r for r in a if score(r)],key=score,reverse=True),indent=2))
