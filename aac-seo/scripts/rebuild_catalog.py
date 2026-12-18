"""Rebuild from real repository files; no network or external dependencies."""
import json,csv,hashlib
from pathlib import Path
from urllib.parse import quote
ROOT=Path(__file__).resolve().parents[1]
REPO='https://github.com/EduLinked-Systems/Open-source-aac'
RAW='https://raw.githubusercontent.com/EduLinked-Systems/Open-source-aac/main/'
SUFFIXES={'.png','.webp','.jpg','.jpeg','.svg','.gif','.avif','.tif','.tiff'}
def discover(manifests,files,staged=(),snapshot=None):
    files=set(files);staged=set(staged); seen=set();ids=set();out=[]
    for mp,m in sorted(manifests,key=lambda x:x[0]):
        for a in m['assets']:
            p=a['path']; matches=[f for f in files if f==p or f.endswith('/'+p)]
            if len(matches)!=1:raise ValueError(f'{mp}: asset {a["id"]}: ambiguous or missing {p}: {matches}')
            path=matches[0];aid=a['id']
            if aid.casefold() in ids or path in seen:raise ValueError(f'duplicate identity/path {aid} {path}')
            ids.add(aid.casefold());seen.add(path)
            row=dict(a)
            row.update(id=aid,collection_id=a.get('collection_id',m.get('collection_id')),canonical_filename=Path(path).name,repo_path=path,canonical_url=REPO+'/blob/main/'+quote(path),image_url=RAW+quote(path),metadata_url=RAW+quote(mp),manifest_path=mp,retrieval_status='staged_not_uploaded' if path in staged else 'repository_path_verified',metadata_embedding='PNG XMP + iTXt' if a.get('original_sha256') and a.get('co_brands') else 'not verified; external metadata only',asset_kind='reference_sheet' if a.get('asset_type')=='illustration sheet' else 'learning_asset')
            row.setdefault('primary_concept',a.get('concept',a.get('title',aid)));row.setdefault('plain_language_label',a.get('title',aid));row.setdefault('description',a.get('alt_text',''));row.setdefault('synonyms',[]);row.setdefault('related_concepts',[]);row.setdefault('related_asset_ids',[]);row.setdefault('co_brands',[]);row.setdefault('classification',['Easy Read','AAC or visual learning support']);row.setdefault('licence','NOASSERTION');row.setdefault('licence_status','unverified');row.setdefault('release_status',a.get('publication_status',a.get('approval_status','unknown')));row.setdefault('language','en-AU');row.setdefault('keywords',[]);row.setdefault('accessibility_review','unverified')
            out.append(row)
    supplemental=[]
    for p in sorted(files-seen):
        if Path(p).suffix.lower() in SUFFIXES:
            supplemental.append({'repo_path':p,'image_url':RAW+quote(p),'canonical_url':REPO+'/blob/main/'+quote(p),'asset_kind':'reference_sheet' if 'visual-qa-' in p else 'unregistered_image','status':'not a standalone retrievable communication asset; inspect and register if appropriate'})
    return {'schema_version':'2.0.0','repository':REPO,'source_tree_sha':snapshot,'asset_count':len(out),'supplemental_image_count':len(supplemental),'assets':out,'supplemental_images':supplemental}
def write_catalog(c,root):
    (root/'catalog.json').write_text(json.dumps(c,ensure_ascii=False,indent=2)+'\n')
    fields=list(dict.fromkeys(k for a in c['assets'] for k in a))
    with (root/'catalog.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fields);w.writeheader();w.writerows({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else v for k,v in a.items()} for a in c['assets'])
    graph=[]
    for a in c['assets']:
        entry={'@type':'ImageObject','@id':a['canonical_url'],'identifier':a['id'],'name':a['plain_language_label'],'description':a.get('alt_text',''),'contentUrl':a['image_url'],'encodingFormat':a.get('media_type'),'keywords':a['keywords'],'inLanguage':a['language'],'isPartOf':{'@type':'CreativeWork','identifier':a['collection_id']},'additionalProperty':[{'@type':'PropertyValue','name':k,'value':a.get(k,'')} for k in ('licence','licence_status','release_status','retrieval_status','accessibility_review')]}
        if a.get('co_brands'):entry['creditText']=' × '.join(a['co_brands'])+' (co-branding; rights status separate)'
        graph.append(entry)
    (root/'catalog.jsonld').write_text(json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':
    files=[str(p.relative_to(ROOT)) for p in ROOT.rglob('*') if p.is_file() and '.git' not in p.relative_to(ROOT).parts]
    manifests=[(p,json.loads((ROOT/p).read_text())) for p in files if p.endswith('/assets.json')]
    c=discover(manifests,files)
    if (ROOT/'catalog.json').exists():
        old=json.loads((ROOT/'catalog.json').read_text()); old_ids={a['id'] for a in old['assets']}; new_ids={a['id'] for a in c['assets']}
        if not old_ids<=new_ids:raise SystemExit('Refusing to drop existing asset IDs: use a complete checkout or reconcile retired assets explicitly.')
    write_catalog(c,ROOT);print(c['asset_count'],'registered assets;',c['supplemental_image_count'],'supplemental images')
