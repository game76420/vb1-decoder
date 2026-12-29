#!/usr/bin/env python3
"""VB3 archive單品候選下載（靜態分析絕不執行）。"""
import hashlib,json,os,re,subprocess,sys,urllib.parse,urllib.request,zipfile
from concurrent.futures import ThreadPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import backup_v25_decoder as D
def sha(b): return hashlib.sha256(b).hexdigest()
def get(url):
 req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
 with urllib.request.urlopen(req,timeout=120) as r: return r.read()
def fetch_one(aid,existing):
 name="VB3_"+re.sub(r'[^A-Za-z0-9_]','_',aid)
 d=os.path.join(HERE,"samples",name); os.makedirs(os.path.join(d,"extracted"),exist_ok=True)
 rec={"name":name,"expected_vb":3,"archive_id":aid,"title":None,"inner_path":None,"exes":[],"frms":[]}
 try:
  meta=json.loads(get("https://archive.org/metadata/"+aid))
  rec["title"]=(meta.get("metadata") or {}).get("title")
  zips=[f for f in meta.get("files",[]) if f["name"].lower().endswith(".zip") and int(f.get("size") or 0)<8_000_000]
  if not zips: raise RuntimeError("no small zip")
  zips.sort(key=lambda f:-int(f.get("size") or 0)); zname=zips[0]["name"]
  url="https://archive.org/download/%s/%s"%(aid,urllib.parse.quote(zname))
  rec["url"]=url; rec["zip"]=zname; zp=os.path.join(d,zname)
  if not os.path.exists(zp): open(zp,"wb").write(get(url))
  data=open(zp,"rb").read(); rec["zip_bytes"]=len(data); rec["zip_sha256"]=sha(data); rec["zip_path"]=os.path.relpath(zp,ROOT)
  try:
   z=zipfile.ZipFile(zp)
   for info in z.infolist():
    nm=info.filename.replace("\\","/")
    if nm.endswith("/") or ".." in nm.split("/") or info.file_size>20_000_000: continue
    dest=os.path.join(d,"extracted",nm); os.makedirs(os.path.dirname(dest),exist_ok=True)
    if not os.path.exists(dest): open(dest,"wb").write(z.read(info))
  except Exception as e:
   rec["unzip_fallback"]=str(e); subprocess.run(["unzip","-o","-q",zp,"-d",os.path.join(d,"extracted")],check=False,timeout=120)
  for dp,_dn,fn in os.walk(os.path.join(d,"extracted")):
   for f in sorted(fn):
    p=os.path.join(dp,f)
    if f.lower().endswith((".frm",".mak",".vbp",".bas",".frx")):
     b=open(p,"rb").read(); rec["frms"].append({"file":os.path.relpath(p,os.path.join(d,"extracted")),"path":os.path.relpath(p,ROOT),"bytes":len(b),"sha256":sha(b),"magic":b[:4].hex()})
    if not f.lower().endswith((".exe",".scr")): continue
    b=open(p,"rb").read(); h=sha(b)
    try: v,rt=D.detect_vb_version_file(p); imports=D.NEFile(b,f).imported_modules
    except Exception as e: v,rt,imports=None,str(e)[:80],[]
    rec["exes"].append({"exe":os.path.relpath(p,os.path.join(d,"extracted")),"exe_path":os.path.relpath(p,ROOT),"bytes":len(b),"sha256":h,"vb_version":v,"ne_import":rt,"imports":imports,"already_in_corpus_hash":h in existing})
 except Exception as e: rec["error"]="%s: %s"%(type(e).__name__,e)
 print(name,rec.get("error",""),[(e["exe"],e["vb_version"],e["already_in_corpus_hash"]) for e in rec["exes"]],flush=True)
 return rec
inv=json.load(open(os.path.join(HERE,"existing_inventory.json"))); existing=set(inv["hashes"]); used=set(inv["archive_ids"])
docs=json.load(open(os.path.join(HERE,"search_VBRUN300.json")))["response"]["docs"]
pool=[x["identifier"] for x in docs if x["identifier"] not in used and x["identifier"].upper().endswith("_ZIP") and not re.search(r'VBRUN|runtime',x["identifier"],re.I)]
skip=int(sys.argv[1]) if len(sys.argv)>1 else 0; count=int(sys.argv[2]) if len(sys.argv)>2 else 14
picked=pool[skip:skip+count]; print("pool",len(pool),"picked",picked,flush=True)
with ThreadPoolExecutor(max_workers=8) as ex: out=list(ex.map(lambda a:fetch_one(a,existing),picked))
json.dump(out,open(os.path.join(HERE,f"candidates_singles_{skip}.json"),"w"),ensure_ascii=False,indent=1)
for r in out:
 for e in r["exes"]:
  if e["vb_version"]==3 and not e["already_in_corpus_hash"]: print("FRESH VB3",r["name"],e["exe"],e["bytes"])
