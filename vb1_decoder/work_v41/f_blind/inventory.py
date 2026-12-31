#!/usr/bin/env python3
"""v41 F路盤點: v40 f_blind existing_inventory + v39 f_blind candidates/sources
exe hash 與 archive ID + 掃 work_v39 其他路與 work_v40 其他路(啟動時) exe hash
與 json archive ID。新盲測須 exe hash 不在此盤點、archive ID 不在已用清單、
basename 未見。只靜態分析絕不執行。"""
import glob, hashlib, json, os, re
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
inv=json.load(open(os.path.join(ROOT,"work_v40","f_blind","existing_inventory.json")))
hashes=dict(inv["hashes"]); aids=set(inv["archive_ids"]); inner630=set(inv.get("inner630_used",[]))
# v40 f_blind 試取/已選: candidates json 內 exe hash + archive_id (不掃 4.7GB samples)
for f in glob.glob(os.path.join(ROOT,"work_v40","f_blind","candidates_*.json")):
    for r in json.load(open(f)):
        aids.add(r["archive_id"])
        for e in r.get("exes",[]):
            hashes.setdefault(e["sha256"], e["exe_path"])
src=json.load(open(os.path.join(ROOT,"work_v40","f_blind","sources.json")))
for s in src["selected"]:
    aids.add(s["archive_id"]); hashes.setdefault(s["exe_sha256"], s["exe_path"])
for x in src.get("excluded",[]):
    aids.add(x["archive_id"])
    if x.get("sha256"): hashes.setdefault(x["sha256"], "work_v40/f_blind/samples/"+x["archive_id"]+"/"+x["exe"])
roots=[]
for ver in ("work_v40","work_v41"):
    base=os.path.join(ROOT,ver)
    if os.path.isdir(base):
        for d in sorted(os.listdir(base)):
            p=os.path.join(base,d)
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
inner_tried=set()
for f in glob.glob(os.path.join(ROOT,"work_v40","f_blind","candidates_*.json")):
    for r in json.load(open(f)):
        if r.get("inner_path"): inner_tried.add(r["inner_path"].rsplit("/",1)[-1].upper())
        if r.get("zip"): inner_tried.add(str(r["zip"]).upper())
json.dump({"hashes":hashes,"inner_tried_basenames":sorted(inner_tried),"archive_ids":sorted(aids),"inner630_used":sorted(inner630)},
          open(os.path.join(HERE,"existing_inventory.json"),"w"),ensure_ascii=False,indent=1)
print("hashes",len(hashes),"archive_ids",len(aids),"inner630",len(inner630),"inner_tried",len(inner_tried),"roots",[os.path.relpath(r,ROOT) for r in roots])
