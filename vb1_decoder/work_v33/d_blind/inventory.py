#!/usr/bin/env python3
"""既有盤點 v33: v32 existing_inventory(排除work_v32的4230 hash/2875 ID)
+ 掃 work_v32 全體 exe/dll/vbx/ocx/scr hash 與 json archive ID 合併。
等價於全樹掃描排除 work_v33（v32後根目錄語料未增，僅主程式更新）。"""
import hashlib, json, os, re
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
inv=json.load(open(os.path.join(ROOT,"work_v32","e_blind","existing_inventory.json")))
hashes=dict(inv["hashes"]); aids=set(inv["archive_ids"]); inner630=set(inv["inner630_used"])
base=os.path.join(ROOT,"work_v32")
for dp,dn,fn in os.walk(base):
    for f in fn:
        p=os.path.join(dp,f)
        if f.lower().endswith((".exe",".dll",".vbx",".ocx",".scr")):
            try: h=hashlib.sha256(open(p,"rb").read()).hexdigest()
            except OSError: continue
            hashes.setdefault(h,os.path.relpath(p,ROOT))
        if f.endswith(".json") and not f.startswith("search_") and not f.startswith("listing_"):
            try: txt=open(p,encoding="utf-8",errors="ignore").read()
            except OSError: continue
            aids.update(re.findall(r'"archive_id"\s*:\s*"([^"]+)"',txt))
            aids.update(re.findall(r'archive\.org/(?:download|details)/([^/"]+)',txt))
            inner630.update(re.findall(r'630Windows3\.0Games\.zip/([A-Za-z0-9_!]+\.ZIP)',txt))
json.dump({"hashes":hashes,"archive_ids":sorted(aids),"inner630_used":sorted(inner630)},
          open(os.path.join(HERE,"existing_inventory.json"),"w"),ensure_ascii=False,indent=1)
print("hashes",len(hashes),"archive_ids",len(aids),"inner630",len(inner630))
