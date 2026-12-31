#!/usr/bin/env python3
"""v40 F路 VB4 書籍 CD 內層 exe 候選下載+NE import驗證（只靜態分析絕不執行）。
來源: archive.org VB4 書籍附 CD ISO,經 IA view-archive 內層 URL 下載單一 exe。
用法: fetch_cd_exe.py <label>;inner exe 全取(排序),量測前定案。"""
import collections,hashlib,json,os,re,sys,urllib.parse,urllib.request
from concurrent.futures import ThreadPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v40")); import backup_v39_decoder as D
CDS={
 "vb4ultimate":("Ultimate_Visual_Basic_4_49-7_Coriolis_Group_1995","Ultimate_Visual_Basic_4_49-7_Coriolis_Group_1995.iso"),
 "vb4multimedia":("Visual_Basic_4_Multimedia_Adventure_Set_Coriolis_Group_1995","Visual_Basic_4_Multimedia_Adventure_Set_Coriolis_Group_1995.iso"),
 "vb4unleashed":("Visual_Basic_4_Unleashed_SAMS_Publishing_1995","Visual_Basic_4_Unleashed_SAMS_Publishing_1995.iso"),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def get(url):
 req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
 with urllib.request.urlopen(req,timeout=120) as r: return r.read()
inv=json.load(open(os.path.join(HERE,"existing_inventory.json"))); existing=set(inv["hashes"])
label=sys.argv[1]; aid,iso=CDS[label]
lf=os.path.join(HERE,f"cd_{label}_listing.json")
if os.path.exists(lf): links=json.load(open(lf))
else:
 html=get("https://archive.org/download/%s/%s/"%(aid,urllib.parse.quote(iso))).decode("utf-8","ignore")
 links=[]
 for h in re.findall(r'href="([^"]+)"',html):
  if "/download/%s/"%aid in h:
   p=urllib.parse.unquote(h.split("/download/%s/"%aid,1)[1])
   if p.startswith(iso+"/"): links.append(p[len(iso)+1:])
 json.dump(links,open(lf,"w"))
exes=sorted({l for l in links if l.lower().endswith((".exe",".scr"))})
print(label,aid,"listing",len(links),"inner exe",len(exes),flush=True)
def fetch_one(inner):
 name=re.sub(r'[^A-Za-z0-9_]','_',label+"_"+inner.rsplit("/",1)[-1].rsplit(".",1)[0])
 d=os.path.join(HERE,"samples",name); os.makedirs(os.path.join(d,"extracted"),exist_ok=True)
 url="https://archive.org/download/%s/%s/%s"%(aid,urllib.parse.quote(iso),urllib.parse.quote(inner))
 rec={"name":name,"archive_id":aid,"title":aid+" inner "+inner,"inner_path":inner,"url":url,
      "zip":inner.rsplit("/",1)[-1],"exes":[],"frms":[],"direct_exe":True}
 try:
  zp=os.path.join(d,"extracted",os.path.basename(inner))
  if not os.path.exists(zp): open(zp,"wb").write(get(url))
  data=open(zp,"rb").read(); rec["zip_bytes"]=len(data); rec["zip_sha256"]=sha(data); rec["zip_path"]=os.path.relpath(zp,ROOT)
  if len(data)>3_000_000: raise RuntimeError("exe>3MB skipped")
  h=sha(data)
  try: v,rt=D.detect_vb_version_file(zp); imports=D.NEFile(data,os.path.basename(inner)).imported_modules
  except Exception as e: v,rt,imports=None,str(e)[:80],[]
  rec["exes"].append({"exe":os.path.basename(inner),"exe_path":os.path.relpath(zp,ROOT),"bytes":len(data),"sha256":h,"vb_version":v,"ne_import":rt,"imports":imports,"already_in_corpus_hash":h in existing})
 except Exception as e: rec["error"]="%s: %s"%(type(e).__name__,e)
 print(inner,rec.get("error",""),[(e["exe"],e["vb_version"],e["already_in_corpus_hash"]) for e in rec["exes"] if e["vb_version"]],flush=True)
 return rec
with ThreadPoolExecutor(max_workers=int(os.environ.get("WORKERS","4"))) as ex:
 out=list(ex.map(lambda a:dict(fetch_one(a),pool=label),exes))
json.dump(out,open(os.path.join(HERE,f"candidates_{label}.json"),"w"),ensure_ascii=False,indent=1)
for ver in (1,2,3,4):
 hits=[(r["inner_path"],e["exe"],e["bytes"]) for r in out for e in r["exes"] if e["vb_version"]==ver and not e["already_in_corpus_hash"]]
 print("VB",ver,"fresh hits",len(hits),hits)
