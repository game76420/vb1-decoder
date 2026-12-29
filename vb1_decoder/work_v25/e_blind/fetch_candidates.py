#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v25-E 新盲測候選下載+NE import驗證（只靜態分析絕不執行）。
單品: archive.org advancedsearch VBRUN100/200/300 未用 *_ZIP id;
VB1另自630合輯未用內層等距試取。"""
import hashlib, json, os, re, subprocess, sys, urllib.parse, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v25"))
import backup_v24_decoder as D
def sha(b): return hashlib.sha256(b).hexdigest()
def get(url):
    req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
    with urllib.request.urlopen(req,timeout=120) as r: return r.read()
def search(ver):
    q=urllib.parse.urlencode({"q":f"VBRUN{ver}00","fl[]":["identifier","title"],"rows":600,"output":"json"},doseq=True)
    d=json.loads(get("https://archive.org/advancedsearch.php?"+q))
    json.dump(d,open(os.path.join(HERE,f"search_VBRUN{ver}00.json"),"w"),ensure_ascii=False)
    return d["response"]["docs"]
def fetch_one(args,existing):
    ver,name,aid,inner,title=args
    d=os.path.join(HERE,"samples",name); os.makedirs(os.path.join(d,"extracted"),exist_ok=True)
    rec={"name":name,"expected_vb":ver,"archive_id":aid,"title":title,"inner_path":inner,"exes":[],"frms":[]}
    try:
        if inner:
            url="https://archive.org/download/%s/%s"%(aid,urllib.parse.quote(inner)); zname=inner.rsplit("/",1)[-1]
        else:
            meta=json.loads(get("https://archive.org/metadata/"+aid))
            rec["title"]=(meta.get("metadata") or {}).get("title") or title
            zips=[f for f in meta.get("files",[]) if f["name"].lower().endswith(".zip") and int(f.get("size") or 0)<8_000_000]
            if not zips: raise RuntimeError("no small zip")
            zips.sort(key=lambda f:-int(f.get("size") or 0)); zname=zips[0]["name"]
            url="https://archive.org/download/%s/%s"%(aid,urllib.parse.quote(zname))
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
    existing=set(inv["hashes"]); used_aids=set(inv["archive_ids"])
    cands=[]
    if "--630" in sys.argv:
        listing=json.load(open(os.path.join(ROOT,"work_v20/d_blind/listing_630-windows-3x-games.json")))
        names=sorted({u.rsplit("/",1)[-1] for u in listing}-set(inv["inner630_used"]))
        start,step,count=(int(sys.argv[sys.argv.index("--630")+i]) for i in (1,2,3))
        picked=names[start::step][:count]
        print("630 pool",len(names),"picked",picked,flush=True)
        cands=[(1,"G630_"+n[:-4],"630-windows-3x-games","630Windows3.0Games.zip/"+n,None) for n in picked]
        outname=f"candidates_630_{start}.json"
    else:
        per=int(sys.argv[1]) if len(sys.argv)>1 else 28
        skip=int(sys.argv[2]) if len(sys.argv)>2 else 0
        for ver in (1,2,3):
            docs=search(ver)
            pool=[d for d in docs if d["identifier"] not in used_aids
                  and d["identifier"].upper().endswith("_ZIP")
                  and not re.search(r'VBRUN|runtime',d["identifier"],re.I)]
            print("VB",ver,"docs",len(docs),"unused _ZIP pool",len(pool),flush=True)
            for d in pool[skip:skip+per]:
                nm=re.sub(r'[^A-Za-z0-9_]','_',d["identifier"])
                cands.append((ver,f"VB{ver}_{nm}",d["identifier"],None,d.get("title")))
        outname=f"candidates_{skip}.json"
    with ThreadPoolExecutor(max_workers=8) as ex:
        out=list(ex.map(lambda a:fetch_one(a,existing),cands))
    json.dump(out,open(os.path.join(HERE,outname),"w"),ensure_ascii=False,indent=1)
    print("wrote",outname,len(out))
    for ver in (1,2,3):
        hits=[(r["name"],e["exe"]) for r in out for e in r["exes"]
              if e["vb_version"]==ver and not e["already_in_corpus_hash"]]
        print("VB",ver,"fresh hits",len(hits),hits[:20])
if __name__=="__main__": main()
