#!/usr/bin/env python3
"""v38 E路盤點: v37 e_blind existing_inventory + 掃 work_v37 全體(含 e_blind
已試取候選/已選 21 支)與 work_v38 其他路(e_blind 除外) exe hash 與 json
archive ID。語料現況 458 支(v37 整合);新盲測須 exe hash 不在此盤點、
archive ID 不在已用清單、basename 未見。只靜態分析絕不執行。"""
import hashlib, json, os, re
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
inv=json.load(open(os.path.join(ROOT,"work_v37","e_blind","existing_inventory.json")))
hashes=dict(inv["hashes"]); aids=set(inv["archive_ids"]); inner630=set(inv["inner630_used"])
roots=[os.path.join(ROOT,"work_v37")]
for d in sorted(os.listdir(os.path.join(ROOT,"work_v38"))):
    p=os.path.join(ROOT,"work_v38",d)
    if os.path.isdir(p) and d!="e_blind": roots.append(p)
for base in roots:
  for dp,dn,fn in os.walk(base):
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
print("hashes",len(hashes),"archive_ids",len(aids),"inner630",len(inner630),"roots",[os.path.relpath(r,ROOT) for r in roots])
