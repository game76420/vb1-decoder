#!/usr/bin/env python3
"""sources.json：盲測入選 + 散裝 FRM 來源 + 排除候選摘要。"""
import json, os, collections
HERE=os.path.dirname(os.path.abspath(__file__))
blind=json.load(open(os.path.join(HERE,"blind_before.json")))
cands=[]
for fn in ("candidates.json","candidates_630_3.json","candidates_630_5.json","candidates_630_1.json"):
    p=os.path.join(HERE,fn)
    if os.path.exists(p): cands+=json.load(open(p))
by_name={}
for c in cands: by_name.setdefault(c["name"],c)
selected=[]
for s in blind["samples"]:
    # find candidate record containing this exe sha
    rec=None
    for c in cands:
        for e in c.get("exes",[]):
            if e["sha256"]==s["exe_sha256"]: rec=(c,e); break
        if rec: break
    c,e=rec if rec else ({},{})
    selected.append(dict(name=s["name"],category=s["category"],vb_version=s["vb_version"],
        archive_id=s["archive_id"],title=c.get("title"),url=c.get("url"),
        inner_path=c.get("inner_path"),zip=c.get("zip"),zip_bytes=c.get("zip_bytes"),
        zip_sha256=c.get("zip_sha256"),exe=e.get("exe"),exe_path=s["exe_path"],
        exe_bytes=s["exe_bytes"],exe_sha256=s["exe_sha256"],ne_import=s.get("ne_import"),
        already_in_corpus_hash=e.get("already_in_corpus_hash")))
loose=[]
for c in cands:
    for f in c.get("frms",[]):
        if f["magic"] in ("ffcc2b00","ffcc2c00","23cc0000") or f["magic"].startswith("23cc"):
            loose.append(dict(sample=c["name"],archive_id=c["archive_id"],url=c.get("url"),
                zip=c.get("zip"),zip_sha256=c.get("zip_sha256"),**f))
excluded=[]
for c in cands:
    if c.get("error"): excluded.append(dict(name=c["name"],reason=c["error"])); continue
    vb=[e for e in c.get("exes",[]) if e.get("vb_version")]
    if not vb: excluded.append(dict(name=c["name"],reason="非 VB 或無主 exe"))
    elif all(e["already_in_corpus_hash"] for e in vb):
        excluded.append(dict(name=c["name"],reason="exe hash 已在既有盤點"))
json.dump(dict(selected=selected,loose_binary_frm=loose,excluded_candidates=excluded,
    inventory=dict(hashes=len(json.load(open(os.path.join(HERE,"existing_inventory.json")))["hashes"]),
                   archive_ids=len(json.load(open(os.path.join(HERE,"existing_inventory.json")))["archive_ids"]))),
    open(os.path.join(HERE,"sources.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("selected",len(selected),"loose_frm",len(loose),"excluded",len(excluded))
print(collections.Counter(s["vb_version"] for s in selected))
