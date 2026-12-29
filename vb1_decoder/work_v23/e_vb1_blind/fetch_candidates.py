#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v23-E 新盲測候選下載 + NE import 驗證（只靜態分析，絕不執行）。
候選來自 v22 已存 archive.org VBRUN 搜尋結果中未用 ID；VB1 單品稀少，
另自 630-windows-3x-games 合輯未用內層 zip 等距試取。"""
import hashlib, json, os, re, subprocess, sys, urllib.parse, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE)
import vb1_decoder_v22_baseline as D
CANDS=[
 (2,"tool","WavSorter21","WAIT21_ZIP",None),(2,"tool","DancinBears","DBEAR_ZIP",None),
 (2,"tool","AutoWave","AUTOWAV_ZIP",None),(2,"tool","Quick10","QUICK_10_ZIP",None),
 (2,"tool","StartupSwapper201","SWAPPER_ZIP",None),(2,"app","WinFin28","win3_winfin28",None),
 (2,"app","LtbWin","win3_ltbwin",None),(2,"tool","Trasher10","MEDLEY_SE200055",None),
 (2,"tool","CapacitorCalc","MEDLEY_SEC30010",None),(2,"tool","Fingers101","MEDLEY_SEC60037",None),
 (3,"tool","WebParse15","WEBPAR15_ZIP",None),(3,"tool","CapClock25","CAPCLK25_ZIP",None),
 (3,"tool","SafetyNet34","SFTYNT34_ZIP",None),(3,"tool","SuperClock13","SCLCK13_ZIP",None),
 (3,"game","SameSame20a","SMESME2A_ZIP",None),(3,"app","AllTheTime302","ATT302AL_ZIP",None),
 (3,"tool","PrClip","PRCLIP_ZIP",None),(3,"tool","TemplateLauncher15","TL15_ZIP",None),
 (3,"tool","VidSwitch14","VSW14_ZIP",None),(3,"tool","HotButton","HOTBSW_ZIP",None),
 (3,"tool","WinPass11","WINPAS11_ZIP",None),(3,"tool","MacroMania20","MM20_ZIP",None),
]
def sha(b): return hashlib.sha256(b).hexdigest()
def get(url):
    req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
    with urllib.request.urlopen(req,timeout=120) as r: return r.read()
def fetch_one(args,existing):
    ver,cat,name,aid,inner=args
    d=os.path.join(HERE,"samples",name); os.makedirs(os.path.join(d,"extracted"),exist_ok=True)
    rec={"name":name,"category":cat,"expected_vb":ver,"archive_id":aid,"inner_path":inner,"exes":[],"frms":[]}
    try:
        if inner:
            url="https://archive.org/download/%s/%s"%(aid,urllib.parse.quote(inner)); zname=inner.rsplit("/",1)[-1]
        else:
            meta=json.loads(get("https://archive.org/metadata/"+aid))
            rec["title"]=(meta.get("metadata") or {}).get("title")
            zips=[f for f in meta.get("files",[]) if f["name"].lower().endswith(".zip")]
            if not zips: raise RuntimeError("no zip: %s"%[f["name"] for f in meta.get("files",[])])
            zips.sort(key=lambda f:-int(f.get("size") or 0)); zname=zips[0]["name"]
            url="https://archive.org/download/%s/%s"%(aid,urllib.parse.quote(zname))
        rec["url"]=url; rec["zip"]=zname; zp=os.path.join(d,zname)
        if not os.path.exists(zp): open(zp,"wb").write(get(url))
        data=open(zp,"rb").read(); rec["zip_bytes"]=len(data); rec["zip_sha256"]=sha(data)
        rec["zip_path"]=os.path.relpath(zp,ROOT)
        try:
            z=zipfile.ZipFile(zp)
            for info in z.infolist():
                nm=info.filename.replace("\\","/")
                if nm.endswith("/") or ".." in nm.split("/"): continue
                dest=os.path.join(d,"extracted",nm); os.makedirs(os.path.dirname(dest),exist_ok=True)
                if not os.path.exists(dest): open(dest,"wb").write(z.read(info))
        except Exception as e:
            rec["unzip_fallback"]=str(e)
            subprocess.run(["unzip","-o","-q",zp,"-d",os.path.join(d,"extracted")],check=False,timeout=120)
        for dp,_dn,fn in os.walk(os.path.join(d,"extracted")):
            for f in sorted(fn):
                p=os.path.join(dp,f)
                if f.lower().endswith(".frm"):
                    b=open(p,"rb").read()
                    rec["frms"].append({"frm":os.path.relpath(p,os.path.join(d,"extracted")),
                        "frm_path":os.path.relpath(p,ROOT),"bytes":len(b),"sha256":sha(b),
                        "magic":b[:4].hex()})
                if not f.lower().endswith((".exe",".scr")): continue
                b=open(p,"rb").read(); h=sha(b)
                try:
                    v,rt=D.detect_vb_version_file(p); imports=D.NEFile(b,f).imported_modules
                except Exception as e: v,rt,imports=None,str(e),[]
                rec["exes"].append({"exe":os.path.relpath(p,os.path.join(d,"extracted")),
                    "exe_path":os.path.relpath(p,ROOT),"bytes":len(b),"sha256":h,
                    "vb_version":v,"ne_import":rt,"imports":imports,
                    "already_in_corpus_hash":h in existing})
    except Exception as e: rec["error"]="%s: %s"%(type(e).__name__,e)
    print(name,rec.get("error",""),[(e["exe"],e["vb_version"],e["already_in_corpus_hash"]) for e in rec["exes"]],
          "frms",len(rec["frms"]),flush=True)
    return rec
def main():
    inv=json.load(open(os.path.join(HERE,"existing_inventory.json"))); existing=set(inv["hashes"].keys())
    cands=list(CANDS); outname="candidates.json"
    if "--630" in sys.argv:
        listing=json.load(open(os.path.join(ROOT,"work_v20/d_blind/listing_630-windows-3x-games.json")))
        used=set()
        for dp,_dn,fn in os.walk(ROOT):
            if "work_v23" in dp: continue
            for f in fn:
                if f in ("sources.json","candidates.json","candidates_630.json","candidates_630_a.json"):
                    txt=open(os.path.join(dp,f),encoding="utf-8",errors="ignore").read()
                    used.update(re.findall(r'630Windows3\.0Games\.zip/([A-Za-z0-9_!]+\.ZIP)',txt))
        names=sorted({u.rsplit("/",1)[-1] for u in listing}-used)
        start,step,count=(int(sys.argv[sys.argv.index("--630")+i]) for i in (1,2,3))
        picked=names[start::step][:count]
        print("630 pool",len(names),"used",len(used),"picked",picked,flush=True)
        cands=[(1,"game","G630_"+n[:-4],"630-windows-3x-games","630Windows3.0Games.zip/"+n) for n in picked]
        outname="candidates_630_%d.json"%start
    with ThreadPoolExecutor(max_workers=6) as ex:
        out=list(ex.map(lambda a:fetch_one(a,existing),cands))
    json.dump(out,open(os.path.join(HERE,outname),"w"),ensure_ascii=False,indent=1)
    print("wrote",outname,len(out))
if __name__=="__main__": main()
