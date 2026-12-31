#!/usr/bin/env python3
"""探測候選 CD: metadata 最大檔 + view-archive listing 內層 zip/exe 數。只靜態。"""
import collections,json,os,re,sys,urllib.parse,urllib.request
HERE=os.path.dirname(os.path.abspath(__file__))
def get(url):
 req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
 with urllib.request.urlopen(req,timeout=120) as r: return r.read()
CANDS=sys.argv[1:]
out={}
for aid in CANDS:
 try:
  meta=json.loads(get("https://archive.org/metadata/"+urllib.parse.quote(aid)))
  fs=meta.get("files",[])
  big=sorted(fs,key=lambda f:-int(f.get("size") or 0))[:3]
  print(aid,[(f["name"],f.get("size")) for f in big],flush=True)
  iso=None
  for f in big:
   if f["name"].lower().endswith((".iso",".bin",".img",".zip",".7z")) and int(f.get("size") or 0)>5_000_000: iso=f["name"];break
  if not iso: out[aid]={"error":"no big image","files":[f["name"] for f in big]};continue
  html=get("https://archive.org/download/%s/%s/"%(aid,urllib.parse.quote(iso))).decode("utf-8","ignore")
  links=[]
  for h in re.findall(r'href="([^"]+)"',html):
   if "/download/%s/"%aid in h:
    p=urllib.parse.unquote(h.split("/download/%s/"%aid,1)[1])
    if p.startswith(iso+"/"): links.append(p[len(iso)+1:])
  links=sorted(set(links))
  json.dump(links,open(os.path.join(HERE,f"cd_{re.sub(r'[^A-Za-z0-9_]','_',aid)[:60]}_listing.json"),"w"))
  ext=collections.Counter(os.path.splitext(l)[1].lower() for l in links)
  print("  iso",iso,"listing",len(links),ext.most_common(8),flush=True)
  out[aid]={"iso":iso,"listing":len(links),"ext":dict(ext.most_common(12))}
 except Exception as e:
  print(aid,"ERR",type(e).__name__,e,flush=True); out[aid]={"error":str(e)}
json.dump(out,open(os.path.join(HERE,"probe_cds.json"),"w"),ensure_ascii=False,indent=1)
