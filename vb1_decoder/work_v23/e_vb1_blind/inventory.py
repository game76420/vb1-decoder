#!/usr/bin/env python3
"""既有盤點：全目錄 exe/dll/vbx/ocx/scr hash + sources.json archive ID（排除本路）。"""
import hashlib, json, os, re
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
hashes={}; aids=set()
for dp,dn,fn in os.walk(ROOT):
    if "work_v23" in dp: dn[:]=[]; continue
    for f in fn:
        p=os.path.join(dp,f)
        if f.lower().endswith((".exe",".dll",".vbx",".ocx",".scr")):
            try: h=hashlib.sha256(open(p,"rb").read()).hexdigest()
            except OSError: continue
            hashes.setdefault(h,os.path.relpath(p,ROOT))
        if f=="sources.json":
            txt=open(p,encoding="utf-8",errors="ignore").read()
            aids.update(re.findall(r'"archive_id"\s*:\s*"([^"]+)"',txt))
            aids.update(re.findall(r'archive\.org/(?:download|details)/([^/"]+)',txt))
json.dump({"hashes":hashes,"archive_ids":sorted(aids)},open(os.path.join(HERE,"existing_inventory.json"),"w"),ensure_ascii=False,indent=1)
print("hashes",len(hashes),"archive_ids",len(aids))
