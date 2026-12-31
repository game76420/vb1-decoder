#!/usr/bin/env python3
"""v39 F路盤點: v38 e_blind existing_inventory + 掃 work_v38 全體(含 e_blind
已試取/已選21、f_vb4 11支)與 work_v39 其他路(f_blind 除外,啟動時) exe hash
與 json archive ID。新盲測須 exe hash 不在此盤點、archive ID 不在已用清單、
basename 未見。只靜態分析絕不執行。"""
import hashlib, json, os, re
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
inv=json.load(open(os.path.join(ROOT,"work_v38","e_blind","existing_inventory.json")))
hashes=dict(inv["hashes"]); aids=set(inv["archive_ids"]); inner630=set(inv.get("inner630_used",[]))
roots=[os.path.join(ROOT,"work_v38")]
v39=os.path.join(ROOT,"work_v39")
if os.path.isdir(v39):
    for d in sorted(os.listdir(v39)):
        p=os.path.join(v39,d)
        if os.path.isdir(p) and d!="f_blind": roots.append(p)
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
