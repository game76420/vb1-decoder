#!/usr/bin/env python3
"""v41 F路 CD 內層候選下載+NE import驗證（只靜態分析絕不執行）。
用法: fetch_cd.py <label> <archive_id> <iso_name> <zip|exe> <stride> <off>
listing 用 probe_cds 存的 cd_<aid sanitized>_listing.json（若無則抓）。
zip 模式排除 inner630+歷輪已試 inner zip basename；exe 模式全取（hash 判 fresh）。
選樣規則量測前定案: 路徑排序、stride/off 切片。"""
import collections,hashlib,json,os,re,subprocess,sys,urllib.parse,urllib.request,zipfile
from concurrent.futures import ThreadPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v41")); import backup_v40_decoder as D
def sha(b): return hashlib.sha256(b).hexdigest()
def get(url):
 req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
 with urllib.request.urlopen(req,timeout=180) as r: return r.read()
inv=json.load(open(os.path.join(HERE,"existing_inventory.json"))); existing=set(inv["hashes"])
inner630={x.upper() for x in inv.get("inner630_used",[])}
inner_tried={x.upper() for x in inv.get("inner_tried_basenames",[])}
label,aid,iso,mode=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]
stride=int(sys.argv[5]) if len(sys.argv)>5 else 1; off=int(sys.argv[6]) if len(sys.argv)>6 else 0
lf=os.environ.get("LISTING") or os.path.join(HERE,"cd_%s_listing.json"%re.sub(r'[^A-Za-z0-9_]','_',aid)[:60])
if os.path.exists(lf): links=json.load(open(lf))
else:
 html=get("https://archive.org/download/%s/%s/"%(aid,urllib.parse.quote(iso))).decode("utf-8","ignore")
 links=[]
 for h in re.findall(r'href="([^"]+)"',html):
  if "/download/%s/"%aid in h:
   p=urllib.parse.unquote(h.split("/download/%s/"%aid,1)[1])
   if p.startswith(iso+"/"): links.append(p[len(iso)+1:])
 links=sorted(set(links)); json.dump(links,open(lf,"w"))
if mode=="zip":
 items=sorted({l for l in links if l.lower().endswith(".zip")
   and not l.startswith(("_bbs/","install/","utils/"))
   and l.rsplit("/",1)[-1].upper() not in inner630
   and l.rsplit("/",1)[-1].upper() not in inner_tried})
else:
 items=sorted({l for l in links if l.lower().endswith((".exe",".scr"))})
print(label,aid,"listing",len(links),"eligible",len(items),flush=True)
picked=items[off::stride]; print("picked",len(picked),"stride",stride,"off",off,flush=True)
def fetch_one(inner):
 base=inner.rsplit("/",1)[-1]
 name=re.sub(r'[^A-Za-z0-9_]','_',label+"_"+os.path.splitext(base)[0])[:80]
 # 同名不同路徑避免覆蓋: 加路徑 hash 前綴
 name=name+"_"+hashlib.sha256(inner.encode()).hexdigest()[:6]
 d=os.path.join(HERE,"samples",name); os.makedirs(os.path.join(d,"extracted"),exist_ok=True)
 url="https://archive.org/download/%s/%s/%s"%(aid,urllib.parse.quote(iso),urllib.parse.quote(inner))
 rec={"name":name,"archive_id":aid,"title":aid+" inner "+inner,"inner_path":inner,"url":url,
      "zip":base,"exes":[],"frms":[],"direct_exe":mode=="exe"}
 try:
  zp=os.path.join(d,"extracted",base) if mode=="exe" else os.path.join(d,base)
  if not os.path.exists(zp): open(zp,"wb").write(get(url))
  data=open(zp,"rb").read(); rec["zip_bytes"]=len(data); rec["zip_sha256"]=sha(data); rec["zip_path"]=os.path.relpath(zp,ROOT)
  if mode=="zip":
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
 print(inner,rec.get("error",""),[(e["exe"],e["vb_version"],e["already_in_corpus_hash"]) for e in rec["exes"] if e["vb_version"]],flush=True)
 return rec
with ThreadPoolExecutor(max_workers=int(os.environ.get("WORKERS","6"))) as ex:
 out=list(ex.map(lambda a:dict(fetch_one(a),pool=f"{label}_{off}s{stride}"),picked))
json.dump(out,open(os.path.join(HERE,f"candidates_{label}_{off}s{stride}.json"),"w"),ensure_ascii=False,indent=1)
for ver in (1,2,3,4):
 hits=[(r["inner_path"],e["exe"],e["bytes"]) for r in out for e in r["exes"] if e["vb_version"]==ver and not e["already_in_corpus_hash"]]
 print("VB",ver,"fresh hits",len(hits),hits[:60])
