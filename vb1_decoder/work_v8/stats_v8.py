#!/usr/bin/env python3
"""第八輪統計：20 支 VB2/VB3 + VB1 11 支，逐支 restored/完成度。"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from vb1_decoder import analyze
RT = {1: "work_v3/orig/vbrun100.dll", 2: "work_v6/runtime/VBRUN200.DLL",
      3: "work_v6/runtime/VBRUN300.DLL"}
SAMPLES = [
 (2,"Hangem","work_v6/samples/vb2/hangem/HANGEM.EXE"),
 (2,"Ball Climber","work_v6/samples/vb2/ball-climber/BALLCLIM.EXE"),
 (2,"Four Seasons","work_v6/samples/vb2/four-seasons/FS.EXE"),
 (2,"Double Match","work_v6/samples/vb2/double-match/DBLMATCH.EXE"),
 (2,"Neural Ned","work_v6/samples/vb2/neural-ned/NEDWORLD.EXE"),
 (2,"Zanti!","work_v6/samples/vb2/zanti/ZANTI05.EXE"),
 (2,"King's Corners","work_v6/samples/vb2/kings-corners/KINGCORN.EXE"),
 (2,"Icicle Solitaire","work_v6/samples/vb2/icicle-solitaire/ICICLE.EXE"),
 (3,"Cyberspace Crossword","work_v6/samples/vb3/cyberspace-crossword/3DXWD.EXE"),
 (3,"Bogle","work_v6/samples/vb3/bogle/BOGLE.EXE"),
 (3,"Noisy Video Poker","work_v6/samples/vb3/noisy-video-poker/NOISY.EXE"),
 (3,"Game of the Amazons","work_v6/samples/vb3/game-of-the-amazons/AMAZONS.EXE"),
 (3,"Accordion Solitaire","work_v6/samples/vb3/accordion-solitaire/ACCORD.EXE"),
 (3,"SWATM","work_v6/samples/vb3/swatm/SWATM.EXE"),
 (3,"WinTriv","work_v6/samples/vb3/wintriv/WINTRIV.EXE"),
 (3,"BCRYP","work_v6/samples/vb3/bcryp/BCRYP.EXE"),
 (2,"GOLF(盲測)","work_v7/blind/slgolf10/extracted/GOLF.EXE"),
 (3,"CARDWAR2(盲測)","work_v7/blind/benware/extracted/KIDGAMES/CARDWAR2.EXE"),
 (3,"CLOCKSOL(盲測)","work_v7/blind/benware/extracted/KIDGAMES/CLOCKSOL.EXE"),
 (3,"TTT(盲測)","work_v7/blind/benware/extracted/KIDGAMES/TTT.EXE"),
]
VB1 = ["work_v3/orig/rodent.exe","work_v3/samples/jigsawed/JIGSAWED.EXE",
 "work_v3/samples/rattler/RATTLER.EXE","work_v3/samples/filer/FILER.EXE",
 "work_v3/samples/rockford/ROCKFORD.EXE",
 "work_v5/newsamples/samples/BBRRW.EXE","work_v5/newsamples/samples/FONTER.EXE",
 "work_v5/newsamples/samples/GAPS.EXE","work_v5/newsamples/samples/SOTCALC.EXE",
 "work_v5/newsamples/samples/VBDIAL.EXE","work_v5/newsamples/samples/WINWIS.EXE"]
out=[]
for ver,title,rel in SAMPLES:
    r=analyze(os.path.join(ROOT,rel),os.path.join(ROOT,RT[ver]))
    t=r["totals"]
    row=dict(ver=ver,title=title,percent=r["completion"]["percent"],
      components={k:v["value"] for k,v in r["completion"]["components"].items()},
      statements=t["pseudo_statements"],restored=t["pseudo_restored"],
      desyncs=t["desyncs"],tokens=t["tokens"],known=t["known"],
      family=t["family"],precise=t["precise"])
    out.append(row)
    print(f"VB{ver} {title:24s} {row['percent']:6.2f}% restored "
          f"{row['restored']}/{row['statements']}="
          f"{100*row['restored']/row['statements']:.1f}% desync={row['desyncs']}")
for ver in (2,3):
    rows=[r for r in out if r["ver"]==ver]
    a=sum(r["restored"] for r in rows); b=sum(r["statements"] for r in rows)
    print(f"VB{ver} 合計 restored {a}/{b}={100*a/b:.2f}%")
    rows16=rows[:8]; a=sum(r["restored"] for r in rows16); b=sum(r["statements"] for r in rows16)
    print(f"VB{ver} 已知8支 restored {a}/{b}={100*a/b:.2f}%")
vb1=[]
for rel in VB1:
    r=analyze(os.path.join(ROOT,rel),os.path.join(ROOT,RT[1]))
    vb1.append(dict(exe=os.path.basename(rel),percent=r["completion"]["percent"],
      statements=r["totals"].get("pseudo_statements"),
      restored=r["totals"].get("pseudo_restored")))
    print("VB1",vb1[-1])
json.dump(dict(vb23=out,vb1=vb1),open(os.path.join(ROOT,"work_v8/stats_v8.json"),"w"),
          ensure_ascii=False,indent=1)
