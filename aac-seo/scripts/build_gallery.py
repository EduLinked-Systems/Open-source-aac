"""Generate crawlable HTML + XML from canonical catalogue. Never publish automatically."""
import argparse,csv,json,re,html,os
from pathlib import Path
from urllib.parse import urlparse
from xml.etree.ElementTree import Element,SubElement,ElementTree,register_namespace
ROOT=Path(__file__).resolve().parents[1]
H=html.escape
style='''body{font-family:system-ui,sans-serif;color:#252137;background:#f7f5fa;margin:0;line-height:1.6}main{max-width:1100px;margin:auto;padding:28px}h1{font-size:2rem;line-height:1.2}a{color:#523478;text-decoration:underline}a:focus-visible{outline:3px solid #a05200}img{max-width:100%;height:auto;display:block}article{background:white;border:1px solid #d4cbe1;border-radius:12px;padding:18px}figure{margin:0}figcaption{margin-top:12px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:20px}.grid img{width:100%;aspect-ratio:4/3;object-fit:contain;background:#fff}.detail img{max-height:620px;object-fit:contain}.notice{padding:12px;background:#f5e8bd;border-radius:6px}label{display:block}input{padding:12px;width:min(98%,500px);font:inherit}header{border-bottom:1px solid #d4cbe1;margin-bottom:24px}small{color:#514c58}'''
def page(title,body,desc,canonical=None,ld=None,review=False):
    head='<meta name="robots" content="noindex,nofollow,noimageindex">' if review else ''
    if canonical:head+=f'<link rel="canonical" href="{H(canonical)}">'
    if ld:head+='<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False).replace('<','\\u003c')+'</script>'
    return f'<!doctype html><html lang="en-AU"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{H(title)}</title><meta name="description" content="{H(desc)}">{head}<style>{style}</style></head><body><main>{body}</main></body></html>'
def slug(a):return re.sub('[^a-z0-9-]+','-',a['id'].lower()).strip('-')
def load_approvals(path):
    with path.open(newline='',encoding='utf-8') as f:return {r['id']:r for r in csv.DictReader(f)}
def public_eligible(a,r,base):
    own=urlparse(base).hostname
    return bool(r and r.get('decision')=='approved' and r.get('asset_sha256')==a.get('sha256') and r.get('approval_evidence') and r.get('licence_url','').startswith('https://') and r.get('attribution') and r.get('public_image_url','').startswith('https://') and urlparse(r['public_image_url']).hostname==own and r.get('media_verified')=='yes' and a.get('asset_kind')!='reference_sheet')
def main():
    p=argparse.ArgumentParser();p.add_argument('--catalog',type=Path,default=ROOT/'catalog.json');p.add_argument('--approvals',type=Path,default=ROOT/'publication.csv');p.add_argument('--out',type=Path,required=True);p.add_argument('--base-url');p.add_argument('--review',action='store_true');args=p.parse_args()
    c=json.loads(args.catalog.read_text());assets=c['assets'];ap=load_approvals(args.approvals)
    if not args.review:
        if not args.base_url or not args.base_url.startswith('https://'):p.error('Live site base URL required.')
        base=args.base_url.rstrip('/')+'/'
        selected=[a for a in assets if public_eligible(a,ap.get(a['id']),base)]
        if not selected:raise SystemExit('No rights-cleared, hash-bound, verified media URLs. Refusing to generate public index.')
    else:base=None;selected=assets
    if args.out.exists() and any(args.out.iterdir()):raise SystemExit('Use a fresh output directory to avoid stale public pages.')
    args.out.mkdir(parents=True,exist_ok=True)
    heading='EduLinked Easy Read and AAC image library'
    if args.review:heading+=' — internal preview'
    cards=[]; urls=[]
    for a in selected:
        r=ap.get(a['id'],{});img=a['image_url'] if args.review else r['public_image_url'];title=a['plain_language_label'];detail=slug(a)+'.html';full=base+detail if base else None
        if args.review:release=f'<p class="notice">Review only — {H(a["release_status"])}.</p>';rights=f'<p>{H(a["licence_status"])}</p>'
        else:release='';rights=f'<p>Credit: {H(r["attribution"])}. <a href="{H(r["licence_url"])}">Licence and conditions</a>.</p>'
        alt=a['alt_text'];width=a.get('width_px');height=a.get('height_px');dims=f' width="{int(width)}" height="{int(height)}"' if width and height else ''
        image=f'<img src="{H(img)}" alt="{H(alt)}"{dims}>'
        cards.append(f'<article><figure><a href="{H(detail)}" aria-label="{H(title)}">{image}</a><figcaption><a href="{H(detail)}">{H(title)}</a></figcaption></figure><small>{H(a["collection_id"])}</small></article>')
        body=f'<header><a href="index.html">All images</a></header><h1>{H(title)}</h1>{release}<figure class="detail">{image}<figcaption>{H(alt)}</figcaption></figure><p><strong>Communication or learning purpose:</strong> {H(a.get("easy_read_purpose",title))}</p><p><strong>Asset ID:</strong> {H(a["id"])}</p><p><strong>Accessibility review:</strong> {H(a.get("accessibility_review","unknown"))}</p>{rights}<p><a href="{H(a["canonical_url"])}">Source asset and metadata</a></p>'
        ld=None if args.review else {'@context':'https://schema.org','@type':'ImageObject','name':title,'description':alt,'identifier':a['id'],'contentUrl':img,'url':full,'creditText':r['attribution'],'license':r['licence_url'],'inLanguage':a.get('language','en-AU')}
        (args.out/detail).write_text(page(f'{title} | EduLinked Easy Read AAC',body,alt,full,ld,args.review))
        if full:urls.append((full,img))
    note='<p class="notice">Internal review only. Do not publish or submit this preview to search engines. Rights and suitability must be reviewed.</p>' if args.review else '<p>Find Easy Read illustrations and AAC visual learning supports for accessible communication, education and community participation.</p>'
    body=f'<header><h1>{H(heading)}</h1>{note}<p>{len(selected)} images</p></header><section class="grid" aria-label="Image library">'+''.join(cards)+'</section>'
    (args.out/'index.html').write_text(page(heading,body,'Accessible communication and Easy Read visual resource library.',base+'index.html' if base else None,review=args.review))
    if not args.review:
        ns='http://www.sitemaps.org/schemas/sitemap/0.9';ins='http://www.google.com/schemas/sitemap-image/1.1';register_namespace('',ns);register_namespace('image',ins)
        site=Element('{'+ns+'}urlset')
        for loc,img in urls:
            u=SubElement(site,'{'+ns+'}url');SubElement(u,'{'+ns+'}loc').text=loc;SubElement(SubElement(u,'{'+ins+'}image'),'{'+ins+'}loc').text=img
        ElementTree(site).write(args.out/'image-sitemap.xml',encoding='utf-8',xml_declaration=True)
    print(len(selected),'images;',len(selected)+1,'HTML pages;', 'no public sitemap' if args.review else 'image sitemap')
if __name__=='__main__':main()
