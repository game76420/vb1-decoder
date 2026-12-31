#!/usr/bin/env python3
"""v40 F路新盲測候選下載+NE import驗證 VB1-VB4（只靜態分析絕不執行）。
批次見 report.md（量測前定案；pool不足再追加並登記）。
與 v39 差異: 支援 item 內直接 .exe/.scr 小檔(_EXE 池);已試取 archive ID
自動跳過(EXCLUDE_TRIED 預設開,pool 歸屬先到先得)。"""
import glob,hashlib,json,os,re,subprocess,sys,urllib.parse,urllib.request,zipfile
from concurrent.futures import ThreadPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v40")); import backup_v39_decoder as D
def sha(b): return hashlib.sha256(b).hexdigest()
def get(url):
 req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
 with urllib.request.urlopen(req,timeout=120) as r: return r.read()
def fetch_one(aid,existing):
 name=re.sub(r'[^A-Za-z0-9_]','_',aid)
 d=os.path.join(HERE,"samples",name); os.makedirs(os.path.join(d,"extracted"),exist_ok=True)
 rec={"name":name,"archive_id":aid,"title":None,"inner_path":None,"exes":[],"frms":[]}
 try:
  meta=json.loads(get("https://archive.org/metadata/"+urllib.parse.quote(aid)))
  rec["title"]=(meta.get("metadata") or {}).get("title")
  files=meta.get("files",[])
  zips=[f for f in files if f["name"].lower().endswith(".zip") and int(f.get("size") or 0)<8_000_000]
  direct=[f for f in files if f["name"].lower().endswith((".exe",".scr")) and int(f.get("size") or 0)<2_500_000]
  if zips:
   zips.sort(key=lambda f:-int(f.get("size") or 0)); zname=zips[0]["name"]
   url="https://archive.org/download/%s/%s"%(aid,urllib.parse.quote(zname))
   rec["url"]=url; rec["zip"]=zname; zp=os.path.join(d,os.path.basename(zname))
   if not os.path.exists(zp): open(zp,"wb").write(get(url))
   data=open(zp,"rb").read(); rec["zip_bytes"]=len(data); rec["zip_sha256"]=sha(data); rec["zip_path"]=os.path.relpath(zp,ROOT)
   if len(data)>8_000_000: raise RuntimeError("zip too big")
   try:
    z=zipfile.ZipFile(zp)
    for info in z.infolist():
     nm=info.filename.replace("\\","/")
     if nm.endswith("/") or ".." in nm.split("/") or info.file_size>20_000_000: continue
     dest=os.path.join(d,"extracted",nm); os.makedirs(os.path.dirname(dest),exist_ok=True)
     if not os.path.exists(dest): open(dest,"wb").write(z.read(info))
   except Exception as e:
    rec["unzip_fallback"]=str(e); subprocess.run(["unzip","-o","-q",zp,"-d",os.path.join(d,"extracted")],check=False,timeout=120)
  elif direct:
   direct.sort(key=lambda f:-int(f.get("size") or 0)); zname=direct[0]["name"]
   url="https://archive.org/download/%s/%s"%(aid,urllib.parse.quote(zname))
   rec["url"]=url; rec["zip"]=zname; zp=os.path.join(d,"extracted",os.path.basename(zname))
   if not os.path.exists(zp): open(zp,"wb").write(get(url))
   data=open(zp,"rb").read(); rec["zip_bytes"]=len(data); rec["zip_sha256"]=sha(data); rec["zip_path"]=os.path.relpath(zp,ROOT)
   rec["direct_exe"]=True
  else: raise RuntimeError("no small zip")
  for dp,_dn,fn in os.walk(os.path.join(d,"extracted")):
   for f in sorted(fn):
    p=os.path.join(dp,f)
    if f.lower().endswith((".frm",".mak",".vbp",".bas",".frx",".cls",".ctl")):
     b=open(p,"rb").read(); rec["frms"].append({"file":os.path.relpath(p,os.path.join(d,"extracted")),"path":os.path.relpath(p,ROOT),"bytes":len(b),"sha256":sha(b),"magic":b[:4].hex()})
    if not f.lower().endswith((".exe",".scr")): continue
    if os.path.getsize(p)>3_000_000:
     rec["exes"].append({"exe":os.path.relpath(p,os.path.join(d,"extracted")),"exe_path":os.path.relpath(p,ROOT),"bytes":os.path.getsize(p),"sha256":sha(open(p,"rb").read()),"vb_version":None,"ne_import":"skipped>3MB","imports":[],"already_in_corpus_hash":False}); continue
    b=open(p,"rb").read(); h=sha(b)
    try: v,rt=D.detect_vb_version_file(p); imports=D.NEFile(b,f).imported_modules
    except Exception as e: v,rt,imports=None,str(e)[:80],[]
    rec["exes"].append({"exe":os.path.relpath(p,os.path.join(d,"extracted")),"exe_path":os.path.relpath(p,ROOT),"bytes":len(b),"sha256":h,"vb_version":v,"ne_import":rt,"imports":imports,"already_in_corpus_hash":h in existing})
 except Exception as e: rec["error"]="%s: %s"%(type(e).__name__,e)
 print(name,rec.get("error",""),[(e["exe"],e["vb_version"],e["already_in_corpus_hash"]) for e in rec["exes"]],flush=True)
 return rec

inv=json.load(open(os.path.join(HERE,"existing_inventory.json"))); existing=set(inv["hashes"]); used=set(inv["archive_ids"])
label=sys.argv[1]
sf=os.path.join(HERE,f"search_{label}.json")
if not os.path.exists(sf): sf=os.path.join(ROOT,"work_v39","f_blind",f"search_{label}.json")
if not os.path.exists(sf): sf=os.path.join(ROOT,"work_v38","e_blind",f"search_{label}.json")
docs=json.load(open(sf))
if isinstance(docs,dict): docs=docs["response"]["docs"]
picked=sorted({x["identifier"] for x in docs if x["identifier"] not in used})
if os.environ.get("EXCLUDE_TRIED","1")!="0":
 _tried=set()
 for _f in glob.glob(os.path.join(HERE,"candidates_*.json")):
  for _r in json.load(open(_f)): _tried.add(_r["archive_id"])
 picked=[a for a in picked if a not in _tried]
stride=int(sys.argv[2]) if len(sys.argv)>2 else 1; off=int(sys.argv[3]) if len(sys.argv)>3 else 0
picked=picked[off::stride]; label=f"{label}_{off}s{stride}" if stride>1 else label
print("pool",label,"picked",len(picked),flush=True)
with ThreadPoolExecutor(max_workers=int(os.environ.get("WORKERS","4"))) as ex: out=list(ex.map(lambda a:dict(fetch_one(a,existing),pool=label),picked))
json.dump(out,open(os.path.join(HERE,f"candidates_{label}.json"),"w"),ensure_ascii=False,indent=1)
for ver in (1,2,3,4):
 hits=[(r["name"],e["exe"],e["bytes"]) for r in out for e in r["exes"] if e["vb_version"]==ver and not e["already_in_corpus_hash"]]
 print("VB",ver,"fresh hits",len(hits),hits)
