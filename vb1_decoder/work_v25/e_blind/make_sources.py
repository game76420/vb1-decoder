#!/usr/bin/env python3
import json
SEL=[
 ("WinBattleship","G630_BTLSHP","WB2VOVL.EXE"),("VBSlots","G630_VBSLOTS","SLOTS.EXE"),
 ("WinCraps21","G630_WINCRP21","CRAPS.EXE"),("CSBTutor","G630_CSBT","CSBTUTOR.EXE"),
 ("Target","G630_TARGET","TARGET.EXE"),("Vegas","G630_VEGAS","VEGAS.EXE"),
 ("YahtC","G630_YAHT_C","YAHT-C.EXE"),
 ("Aztec","G630_AZTEC","AZTEC.EXE"),("GPoker10","G630_GPOK10","POKER.EXE"),
 ("Hurri101","G630_HURRI101","HURRI.EXE"),("Zanti12b","G630_ZANTI1","ZANTI12B.EXE"),
 ("FS101","G630_FS101","FS.EXE"),("Missile","G630_MIMA250","MISSILE.EXE"),
 ("WinYahtzee11","G630_WINYZ11","WINYZ.EXE"),
 ("3DXWord124","G630_3DXWD124","3DXWD.EXE"),("Wingo130","G630_WINGO130","wingo.exe"),
 ("IconRmbr","G630_ICONRMBR","ICONRMBR.EXE"),("MatchIt","G630_MATCHIT","MATCHIT.EXE"),
 ("Scat101","G630_SCAT101","scat.exe"),("Ultima21","G630_ULTMA17B","ULTIMA21.EXE"),
 ("PictureThis10","VB3_PTTD10_ZIP","PTTD.EXE"),
]
recs={}; excluded=[]
for f in ["candidates_630_1.json","candidates_630_2.json","candidates_28.json"]:
    for r in json.load(open(f)):
        recs[r["name"]]=r
        excluded.append({"name":r["name"],"archive_id":r["archive_id"],"inner_path":r.get("inner_path"),
            "error":r.get("error"),
            "exes":[{"exe":e["exe"],"vb_version":e["vb_version"],"sha256":e["sha256"],
                     "already_in_corpus_hash":e["already_in_corpus_hash"]} for e in r["exes"]]})
selected=[]; seen=set()
for disp,recname,exe in SEL:
    r=recs[recname]; e=[x for x in r["exes"] if x["exe"]==exe][0]
    assert e["vb_version"] in (1,2,3) and not e["already_in_corpus_hash"] and e["sha256"] not in seen,(disp,e)
    seen.add(e["sha256"])
    selected.append({"name":disp,"vb_version":e["vb_version"],"archive_id":r["archive_id"],
        "title":r.get("title"),"url":r["url"],"inner_path":r.get("inner_path"),
        "zip":r["zip"],"zip_bytes":r["zip_bytes"],"zip_sha256":r["zip_sha256"],"zip_path":r["zip_path"],
        "exe":exe,"exe_path":e["exe_path"],"exe_bytes":e["bytes"],"exe_sha256":e["sha256"],
        "ne_import":e["ne_import"],"imports":e["imports"],"already_in_corpus_hash":False,
        "loose_project_files":r["frms"]})
inv=json.load(open("existing_inventory.json"))
out={"selected":selected,"excluded_candidates":excluded,
     "inventory":{"hashes":len(inv["hashes"]),"archive_ids":len(inv["archive_ids"]),
                  "inner630_used":len(inv["inner630_used"]),
                  "note":"排除 work_v25 全目錄掃描;archive_id 含歷輪 candidates/sources 已試者;630內層已用367/631"}}
json.dump(out,open("sources.json","w"),ensure_ascii=False,indent=1)
from collections import Counter
print(len(selected),Counter(s["vb_version"] for s in selected),"excluded_candidates",len(excluded))
for s in selected: print(s["vb_version"],s["name"],s["exe_bytes"],s["ne_import"],s["archive_id"],s["inner_path"])
