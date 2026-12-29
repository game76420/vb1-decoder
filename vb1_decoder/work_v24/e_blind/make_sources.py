#!/usr/bin/env python3
import json
SEL=[ # (display name, candidate record name, exe)
 ("Crispy","G630_CRISPY","CRISPY1.EXE"),("Dare2Dream","G630_DARE2DRM","DARE2DRM.EXE"),
 ("FishNLog","G630_FISHLG16","FISHNLOG.EXE"),("InvMaze","G630_INVMAZ10","INVMAZE.EXE"),
 ("Daleks","G630_VBDALEKS","DALEKS.EXE"),("3Yahtz","G630_3YAHTZ","3YAHTZ.EXE"),
 ("HangJr","G630_HANGJR1","HANGJR.EXE"),
 ("SotCalc20","VB2_SOTCAL20_ZIP","SOTCALC.EXE"),("FontMonster31","VB2_FMONST31_ZIP","FMONSTER.EXE"),
 ("GroceryMgr200","VB2_GMW200_ZIP","GMW.EXE"),("Scramble","G630_SCRAMBL2","SCRAMBLE.EXE"),
 ("Tyahoo","G630_TYH20F","TYAHOO.EXE"),("WinDog","G630_WINDOG10","WINDOG.EXE"),
 ("Seekwell13","VB3_SEEKWL13_ZIP","SEEKWELL.EXE"),("Docuthek15","VB3_DOCUTK15_ZIP","DOCUTHEK.EXE"),
 ("ViaPrint15","VB3_GVIA15_ZIP","VIA.EXE"),("PrintSwitch21d","VB3_PSW21D_ZIP","PSWITCH.EXE"),
 ("WinCover32","VB3_WCV32_ZIP","WINCOVER.EXE"),("Bridge630","G630_WBRIDG","BRIDGE.EXE"),
]
recs={}
excluded=[]
for f in ["candidates_0.json","candidates_630_0.json","candidates_630_3.json"]:
    for r in json.load(open(f)):
        recs[r["name"]]=r
        excluded.append({"name":r["name"],"archive_id":r["archive_id"],"inner_path":r.get("inner_path"),
                         "error":r.get("error"),
                         "exes":[{"exe":e["exe"],"vb_version":e["vb_version"],"sha256":e["sha256"],
                                  "already_in_corpus_hash":e["already_in_corpus_hash"]} for e in r["exes"]]})
selected=[]
for disp,recname,exe in SEL:
    r=recs[recname]; e=[x for x in r["exes"] if x["exe"]==exe][0]
    assert e["vb_version"] in (1,2,3) and not e["already_in_corpus_hash"], (disp,e)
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
                  "note":"排除 work_v24 全目錄掃描;archive_id 含歷輪 candidates/sources 已試者"}}
json.dump(out,open("sources.json","w"),ensure_ascii=False,indent=1)
from collections import Counter
print(len(selected),Counter(s["vb_version"] for s in selected))
for s in selected: print(s["vb_version"],s["name"],s["exe_bytes"],s["ne_import"],s["archive_id"])
