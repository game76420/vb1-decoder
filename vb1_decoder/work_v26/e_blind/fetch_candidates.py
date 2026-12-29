#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v26-E 新盲測候選下載+NE import驗證（只靜態分析絕不執行）。
630合輯未用內層等距試取（inventory已含v25試取132+歷輪367）。"""
import hashlib, json, os, re, subprocess, sys, urllib.parse, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE)
import backup_v25_decoder as D
def sha(b): return hashlib.sha256(b).hexdigest()
def get(url):
    req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
    with urllib.request.urlopen(req,timeout=120) as r: return r.read()
def fetch_one(args,existing):
    ver,name,aid,inner,title=args
    d=os.path.join(HERE,"samples",name); os.makedirs(os.path.join(d,"extracted"),exist_ok=True)
    rec={"name":name,"expected_vb":ver,"archive_id":aid,"title":title,"inner_path":inner,"exes":[],"frms":[]}
    try:
        url="https://archive.org/download/%s/%s"%(aid,urllib.parse.quote(inner)); zname=inner.rsplit("/",1)[-1]
        rec["url"]=url; rec["zip"]=zname; zp=os.path.join(d,zname)
        if not os.path.exists(zp): open(zp,"wb").write(get(url))
        data=open(zp,"rb").read(); rec["zip_bytes"]=len(data); rec["zip_sha256"]=sha(data)
        rec["zip_path"]=os.path.relpath(zp,ROOT)
        if len(data)>8_000_000: raise RuntimeError("zip too big")
        try:
            z=zipfile.ZipFile(zp)
            for info in z.infolist():
                nm=info.filename.replace("\\","/")
                if nm.endswith("/") or ".." in nm.split("/") or info.file_size>20_000_000: continue
                dest=os.path.join(d,"extracted",nm); os.makedirs(os.path.dirname(dest),exist_ok=True)
                if not os.path.exists(dest): open(dest,"wb").write(z.read(info))
        except Exception as e:
            rec["unzip_fallback"]=str(e)
            subprocess.run(["unzip","-o","-q",zp,"-d",os.path.join(d,"extracted")],check=False,timeout=120)
        for dp,_dn,fn in os.walk(os.path.join(d,"extracted")):
            for f in sorted(fn):
                p=os.path.join(dp,f)
                if f.lower().endswith((".frm",".mak",".vbp",".bas",".frx")):
                    b=open(p,"rb").read()
                    rec["frms"].append({"file":os.path.relpath(p,os.path.join(d,"extracted")),
                        "path":os.path.relpath(p,ROOT),"bytes":len(b),"sha256":sha(b),"magic":b[:4].hex()})
                if not f.lower().endswith((".exe",".scr")): continue
                b=open(p,"rb").read(); h=sha(b)
                try:
                    v,rt=D.detect_vb_version_file(p); imports=D.NEFile(b,f).imported_modules
                except Exception as e: v,rt,imports=None,str(e)[:80],[]
                rec["exes"].append({"exe":os.path.relpath(p,os.path.join(d,"extracted")),
                    "exe_path":os.path.relpath(p,ROOT),"bytes":len(b),"sha256":h,
                    "vb_version":v,"ne_import":rt,"imports":imports,
                    "already_in_corpus_hash":h in existing})
    except Exception as e: rec["error"]="%s: %s"%(type(e).__name__,e)
    print(name,rec.get("error",""),[(e["exe"],e["vb_version"],e["already_in_corpus_hash"]) for e in rec["exes"]],flush=True)
    return rec
def main():
    inv=json.load(open(os.path.join(HERE,"existing_inventory.json")))
    existing=set(inv["hashes"])
    listing=json.load(open(os.path.join(ROOT,"work_v20/d_blind/listing_630-windows-3x-games.json")))
    names=sorted({u.rsplit("/",1)[-1] for u in listing}-set(inv["inner630_used"]))
    start,step,count=(int(sys.argv[sys.argv.index("--630")+i]) for i in (1,2,3))
    picked=names[start::step][:count]
    print("630 remaining pool",len(names),"picked",picked,flush=True)
    cands=[(0,"G630_"+re.sub(r'[^A-Za-z0-9_]','_',n[:-4]),"630-windows-3x-games","630Windows3.0Games.zip/"+n,None) for n in picked]
    outname=f"candidates_630_{start}.json"
    with ThreadPoolExecutor(max_workers=8) as ex:
        out=list(ex.map(lambda a:fetch_one(a,existing),cands))
    json.dump(out,open(os.path.join(HERE,outname),"w"),ensure_ascii=False,indent=1)
    print("wrote",outname,len(out))
    for ver in (1,2,3):
        hits=[(r["name"],e["exe"]) for r in out for e in r["exes"]
              if e["vb_version"]==ver and not e["already_in_corpus_hash"]]
        print("VB",ver,"fresh hits",len(hits),hits[:30])
if __name__=="__main__": main()
