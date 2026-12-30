#!/usr/bin/env python3
"""v34盤點: v33 existing_inventory + 掃 work_v33 全體 exe hash 與 json archive ID。"""
import hashlib, json, os, re
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
inv=json.load(open(os.path.join(ROOT,"work_v33","d_blind","existing_inventory.json")))
hashes=dict(inv["hashes"]); aids=set(inv["archive_ids"]); inner630=set(inv["inner630_used"])
for dp,dn,fn in os.walk(os.path.join(ROOT,"work_v33")):
    for f in fn:
        p=os.path.join(dp,f)
        if f.lower().endswith((".exe",".dll",".vbx",".ocx",".scr")):
            try: h=hashlib.sha256(open(p,"rb").read()).hexdigest()
            except OSError: continue
            hashes.setdefault(h,os.path.relpath(p,ROOT))
        if f.endswith(".json") and not f.startswith("search_"):
            try: txt=open(p,encoding="utf-8",errors="ignore").read()
            except OSError: continue
            aids.update(re.findall(r'"archive_id"\s*:\s*"([^"]+)"',txt))
            aids.update(re.findall(r'archive\.org/(?:download|details)/([^/"]+)',txt))
json.dump({"hashes":hashes,"archive_ids":sorted(aids),"inner630_used":sorted(inner630)},
          open(os.path.join(HERE,"existing_inventory.json"),"w"),ensure_ascii=False,indent=1)
print("hashes",len(hashes),"archive_ids",len(aids),"inner630",len(inner630))
