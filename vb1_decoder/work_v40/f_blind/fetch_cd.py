#!/usr/bin/env python3
"""v40 F路 CD 內層 zip 候選下載+NE import驗證（只靜態分析絕不執行）。
來源: archive.org CICA shareware CD ISO,經 IA view-archive 內層檔案 URL 下載
單一 inner zip(不下載整片 ISO)。用法: fetch_cd.py <label> <stride> <off>
label 對應 CDS 表;inner zip 清單存 cd_<label>_listing.json(首次抓目錄)。
選樣規則量測前定案: inner zip 路徑排序、排除 inner630 已用 basename、
stride/off 切片;pool 不足再追加 offset 並登記 report。"""
import collections,hashlib,json,os,re,subprocess,sys,urllib.parse,urllib.request,zipfile
from concurrent.futures import ThreadPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v40")); import backup_v39_decoder as D
CDS={
 "cica199603d1":("cdrom-cica-windows-disk1-1996-03","cicasharewareforwindowswalnutcreekmarch1996disk1.iso"),
 "cica199603d2":("cdrom-cica-windows-disk2-1996-03","cicasharewareforwindowswalnutcreekmarch1996disk2.iso"),
 "cica199702d1":("cdrom-cicawindowscollection199702-1","cicawindowscollection199702-1.iso"),
 "cica199702d2":("cdrom-cicawindowscollection199702-2",None),
 "cica199608d1":("Cica_Shareware_for_Windows_CICA1_0896_Walnut_Creek_August_1996_Disc_1_of_","Cica Shareware for Windows (CICA1_0896) (Walnut Creek) (August 1996) (Disc 1 of 2).iso"),
 "cica199305":("cica-ms-windows-april-1993","CICA MS Windows - April 1993.iso"),
 "cicabest199405":("cdrom-cica-best-1994-05","cica-best-1994-05.iso"),
}
def sha(b): return hashlib.sha256(b).hexdigest()
def get(url):
 req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
 with urllib.request.urlopen(req,timeout=120) as r: return r.read()
def listing(label):
 lf=os.path.join(HERE,f"cd_{label}_listing.json")
 if os.path.exists(lf): return json.load(open(lf))
 aid,iso=CDS[label]
 if iso is None:
  meta=json.loads(get("https://archive.org/metadata/"+urllib.parse.quote(aid)))
  fs=[f for f in meta.get("files",[]) if int(f.get("size") or 0)>10_000_000]
  iso=max(fs,key=lambda f:int(f["size"]))["name"]; CDS[label]=(aid,iso)
 html=get("https://archive.org/download/%s/%s/"%(aid,urllib.parse.quote(iso))).decode("utf-8","ignore")
 links=[]
 for h in re.findall(r'href="([^"]+)"',html):
  if "/download/%s/"%aid in h:
   p=urllib.parse.unquote(h.split("/download/%s/"%aid,1)[1])
   if p.startswith(iso+"/"): links.append(p[len(iso)+1:])
 json.dump(links,open(lf,"w"))
 return links
inv=json.load(open(os.path.join(HERE,"existing_inventory.json"))); existing=set(inv["hashes"])
inner630={x.upper() for x in inv.get("inner630_used",[])}
label=sys.argv[1]; stride=int(sys.argv[2]) if len(sys.argv)>2 else 1; off=int(sys.argv[3]) if len(sys.argv)>3 else 0
aid,iso=CDS[label]; links=listing(label); aid,iso=CDS[label]
zips=sorted({l for l in links if l.lower().endswith(".zip")
             and not l.startswith(("_bbs/","install/","utils/"))
             and l.rsplit("/",1)[-1].upper() not in inner630})
print(label,aid,"listing",len(links),"inner zips eligible",len(zips),
      collections.Counter("/".join(z.split("/")[:2]) for z in zips).most_common(10),flush=True)
picked=zips[off::stride]
print("picked",len(picked),"stride",stride,"off",off,flush=True)
def fetch_one(inner):
 name=re.sub(r'[^A-Za-z0-9_]','_',label+"_"+inner.rsplit("/",1)[-1][:-4])
 d=os.path.join(HERE,"samples",name); os.makedirs(os.path.join(d,"extracted"),exist_ok=True)
 url="https://archive.org/download/%s/%s/%s"%(aid,urllib.parse.quote(iso),urllib.parse.quote(inner))
 rec={"name":name,"archive_id":aid,"title":aid+" inner "+inner,"inner_path":inner,"url":url,
      "zip":inner.rsplit("/",1)[-1],"exes":[],"frms":[]}
 try:
  zp=os.path.join(d,os.path.basename(inner))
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
 print("VB",ver,"fresh hits",len(hits),hits)
