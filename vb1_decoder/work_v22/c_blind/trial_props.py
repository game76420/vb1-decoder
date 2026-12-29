#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""候選型別表試走被阻擋串流（只靜態分析）。"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
import vb1_decoder as D
import vb1_gui as G
RT = {1: "work_v3/orig/vbrun100.dll", 2: "work_v6/runtime/VBRUN200.DLL",
      3: "work_v6/runtime/VBRUN300.DLL"}
CAND = {
 "VBX:Mh3dLabel": {1:"u16",2:"color",3:"str",6:"u8",9:"font",15:"geom8",
   18:"u16",21:"u8",23:"u8",24:"bool",25:"u16",26:"u8",27:"color",
   28:"u8",29:"color",30:"u8",32:"color",33:"color",34:"color",
   38:"u16",42:"u8"},
 "VBX:MhTimer": {2:"u8",3:"i32",6:"geom8"},
 "VBX:ToolButton": {3:"geom8",7:"u8",8:"u8",15:"u8",16:"u8",17:"pic",
   18:"u16",19:"u16",20:"u8",21:"u8",22:"u8",24:"str",25:"u8"},
 "VBX:FXLabel": {2:"color",3:"geom8",10:"font",20:"str",21:"u8",22:"i32",23:"u8",24:"u8",25:"u8",26:"u8",27:"u16",28:"color",29:"u8",30:"color",31:"u8",32:"u16",33:"u16",34:"u8",35:"u8",36:"u8",37:"u8",38:"u8",39:"u8",40:"i32",41:"u16",42:"u16",43:"i32",44:"u8",45:"u8",46:"u8",48:"i32",49:"u16",50:"u16",51:"u16",53:"u8",54:"u8",55:"u8",56:"u8",57:"u8",58:"u16",59:"color",60:"u8",61:"u16",62:"color",63:"color",64:"u8"},
 "VBX:FXImage": {3:"geom8",13:"u8",15:"pic",16:"u8",17:"u8",18:"u16",19:"u16",20:"u8",21:"i32",22:"u16",23:"u16",24:"i32",25:"u8",26:"u8",27:"color",28:"u16",30:"u8",31:"u8",32:"u8",33:"u8",34:"u8",35:"u8",36:"color",37:"u8",38:"i32",39:"u16",40:"color",41:"u8",42:"u16",43:"color",44:"color",45:"u8"},
 "DriveListBox": {8:"u8",26:"str"},
 "DirListBox": {8:"u8",26:"str"},
 "FileListBox": {8:"u8",23:"font",33:"str"},
 "CheckBox": {25:"u8"},
}
for cls, tbl in CAND.items():
    for pid, typ in tbl.items():
        G._FP_PROP_TYPES[(cls, pid)] = typ
src = json.load(open(os.path.join(HERE, "sources.json")))["selected"]
want = set(CAND)
for s in src:
    if len(sys.argv)>1 and s["name"] not in sys.argv[1:]: continue
    exe = os.path.join(ROOT, s["exe_path"])
    rep = D.analyze(exe, os.path.join(ROOT, RT[s["vb_version"]]))
    streams = []; orig = G._fp_parse_props
    def wrap(stream, cls, want_pos=False):
        streams.append((cls, bytes(stream))); return orig(stream, cls, want_pos)
    G._fp_parse_props = wrap
    try: G.form_preview_data(rep, exe)
    finally: G._fp_parse_props = orig
    for cls, st in sorted(set(streams)):
        if cls not in want: continue
        props, ok, err, pos = G._fp_parse_props(st, cls, want_pos=True)
        print(s["name"], cls, "len", len(st), "ok", ok, err or "",
              {k: (v if not isinstance(v, str) or len(v) < 40 else v[:40]+"…")
               for k, v in props.items() if k != "TAIL"})
        if not ok:
            # 印出失敗點附近
            import re
            m = re.search(r"@(\d+)", err or "")
            if m:
                o = int(m.group(1)); print("   around", st[max(0,o-6):o+40].hex())
