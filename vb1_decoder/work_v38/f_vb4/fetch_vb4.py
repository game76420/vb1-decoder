#!/usr/bin/env python3
"""v38 F路 VB4 16-bit 候選下載+NE import驗證（只靜態分析絕不執行）。"""
import hashlib,json,os,re,subprocess,sys,urllib.parse,urllib.request,zipfile
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,ROOT); import vb1_decoder as D
def sha(b): return hashlib.sha256(b).hexdigest()
def get(url):
 req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
 with urllib.request.urlopen(req,timeout=180) as r: return r.read()
def probe(p):
 b=open(p,"rb").read(); rec={"bytes":len(b),"sha256":sha(b)}
 try:
  ne=D.NEFile(b,os.path.basename(p)); rec["imports"]=ne.imported_modules
  rec["resident_name"]=ne.resident_name; rec["segments"]=len(ne.segments)
  rec["rcdata"]=[(r["id"],r["length"]) for r in ne.resources if r["type"]=="RCDATA"]
 except Exception as e: rec["ne_error"]=str(e)[:100]
 return rec
def fetch_one(aid):
 name=re.sub(r'[^A-Za-z0-9_]','_',aid)
 d=os.path.join(HERE,"samples",name); os.makedirs(os.path.join(d,"extracted"),exist_ok=True)
 rec={"archive_id":aid,"title":None,"files":[]}
 try:
  meta=json.loads(get("https://archive.org/metadata/"+urllib.parse.quote(aid)))
  rec["title"]=(meta.get("metadata") or {}).get("title")
  cand=[f for f in meta.get("files",[]) if f["name"].lower().endswith((".zip",".exe")) and int(f.get("size") or 0)<10_000_000]
  cand.sort(key=lambda f:-int(f.get("size") or 0))
  for f in cand[:3]:
   url="https://archive.org/download/%s/%s"%(aid,urllib.parse.quote(f["name"]))
   zp=os.path.join(d,os.path.basename(f["name"]))
   if not os.path.exists(zp): open(zp,"wb").write(get(url))
   data=open(zp,"rb").read()
   rec["files"].append({"file":f["name"],"url":url,"bytes":len(data),"sha256":sha(data),"path":os.path.relpath(zp,ROOT)})
   if f["name"].lower().endswith(".zip"):
    try:
     z=zipfile.ZipFile(zp)
     for info in z.infolist():
      nm=info.filename.replace("\\","/")
      if nm.endswith("/") or ".." in nm.split("/") or info.file_size>30_000_000: continue
      dest=os.path.join(d,"extracted",nm); os.makedirs(os.path.dirname(dest),exist_ok=True)
      if not os.path.exists(dest): open(dest,"wb").write(z.read(info))
    except Exception as e:
     rec.setdefault("unzip_fallback",str(e)); subprocess.run(["unzip","-o","-q",zp,"-d",os.path.join(d,"extracted")],check=False,timeout=120)
  rec["binaries"]=[]
  for dp,_dn,fn in os.walk(d):
   for fnm in sorted(fn):
    if not fnm.lower().endswith((".exe",".dll",".scr",".vbx",".ocx")): continue
    p=os.path.join(dp,fnm); r=probe(p); r["file"]=os.path.relpath(p,d); r["path"]=os.path.relpath(p,ROOT)
    rec["binaries"].append(r)
  rec["project_files"]=[]
  for dp,_dn,fn in os.walk(os.path.join(d,"extracted")):
   for fnm in sorted(fn):
    if fnm.lower().endswith((".frm",".frx",".bas",".vbp",".mak",".cls",".ctl",".ctx")):
     p=os.path.join(dp,fnm); b=open(p,"rb").read()
     rec["project_files"].append({"file":os.path.relpath(p,os.path.join(d,"extracted")),"path":os.path.relpath(p,ROOT),"bytes":len(b),"sha256":sha(b),"magic":b[:4].hex()})
 except Exception as e: rec["error"]="%s: %s"%(type(e).__name__,e)
 hits=[(b["file"],b.get("imports")) for b in rec.get("binaries",[]) if any("VB40016" in str(i).upper() for i in b.get("imports",[]))]
 print(aid,rec.get("error",""),"VB40016 hits:",hits,"binaries:",[(b["file"],b.get("imports")) for b in rec.get("binaries",[])][:8],flush=True)
 return rec
if __name__=="__main__":
 ids=sys.argv[1:]
 out=[fetch_one(a) for a in ids]
 json.dump(out,open(os.path.join(HERE,"candidates.json"),"w"),ensure_ascii=False,indent=1)
