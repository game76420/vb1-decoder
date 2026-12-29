#!/usr/bin/env python3
"""新盲測量化：measure_blind.py <decoder> <out.json>。樣本只靜態分析。"""
import collections, hashlib, importlib.util, json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
RT={1:"work_v3/orig/vbrun100.dll",2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}
# (name, exe rel to HERE, ver, archive_id, category)
SEL=[
 ("RolleZ_Dice","samples/G630_ROLLEZ/extracted/DICE.EXE",1,"630-windows-3x-games","game"),
 ("ClickIt","samples/G630_CLICKIT/extracted/CLICKIT.EXE",1,"630-windows-3x-games","game"),
 ("PokerMat","samples/G630_POKERMAT/extracted/POKER.EXE",1,"630-windows-3x-games","game"),
 ("AceyDucy","samples/G630_ACEDUCE/extracted/ACEYDUCY.EXE",1,"630-windows-3x-games","game"),
 ("FirstMate","samples/G630_1STMATE/extracted/1STMATE.EXE",1,"630-windows-3x-games","game"),
 ("KidPlay_MidPlay2","samples/G630_KIDPLAY/extracted/MIDPLAY2.EXE",1,"630-windows-3x-games","tool"),
 ("Quick10","samples/Quick10/extracted/quick.exe",2,"QUICK_10_ZIP","tool"),
 ("DancinBears","samples/DancinBears/extracted/DBEAR.SCR",2,"DBEAR_ZIP","tool"),
 ("StartupSwapper201","samples/StartupSwapper201/extracted/SWAPPER.EXE",2,"SWAPPER_ZIP","tool"),
 ("WinFin28","samples/WinFin28/extracted/WINFIN.EXE",2,"win3_winfin28","app"),
 ("CapacitorCalc","samples/CapacitorCalc/extracted/CAPLIFE.EXE",2,"MEDLEY_SEC30010","tool"),
 ("Trasher10","samples/Trasher10/extracted/TRASHER.EXE",2,"MEDLEY_SE200055","tool"),
 ("CapClock25","samples/CapClock25/extracted/CAPCLOCK.EXE",3,"CAPCLK25_ZIP","tool"),
 ("SuperClock13","samples/SuperClock13/extracted/SUPRCLCK.EXE",3,"SCLCK13_ZIP","tool"),
 ("PrClip","samples/PrClip/extracted/PRCLIP.EXE",3,"PRCLIP_ZIP","tool"),
 ("TemplateLauncher15","samples/TemplateLauncher15/extracted/TLAUNCH.EXE",3,"TL15_ZIP","tool"),
 ("VidSwitch14","samples/VidSwitch14/extracted/VSWITCH.EXE",3,"VSW14_ZIP","tool"),
 ("HotButton","samples/HotButton/extracted/HOTBSW.EXE",3,"HOTBSW_ZIP","tool"),
 ("WinPass11","samples/WinPass11/extracted/WINPASS.EXE",3,"WINPAS11_ZIP","tool"),
]
def load(p):
    s=importlib.util.spec_from_file_location("dec_mod",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def main():
    dec=os.path.abspath(sys.argv[1]); D=load(dec); rows=[]
    for name,rel,ver,aid,cat in SEL:
        exe=os.path.join(HERE,rel); b=open(exe,"rb").read()
        row=dict(name=name,exe_path=os.path.relpath(exe,ROOT),vb_version=ver,archive_id=aid,category=cat,
                 exe_bytes=len(b),exe_sha256=hashlib.sha256(b).hexdigest())
        try:
            v,rt=D.detect_vb_version_file(exe); row["ne_import"]=rt; row["detected"]=v
            r=D.analyze(exe,os.path.join(ROOT,RT[ver])); t=r["totals"]
            reasons=collections.Counter()
            for mod in r.get("modules",[]):
                ps=(mod.get("stats") or {}).get("pseudo") or {}
                for k,val in ps.items():
                    if k.startswith("reason_"): reasons[k[7:]]+=val
            forms=r.get("forms") or []
            if isinstance(forms,dict): forms=list(forms.values())
            ctrls=[c for f in forms if isinstance(f,dict) for c in (f.get("controls") or []) if isinstance(c,dict)]
            row.update(statements=t.get("pseudo_statements"),restored=t.get("pseudo_restored"),
                desyncs=t.get("desyncs"),procs=t.get("procs"),forms=len(forms),controls=len(ctrls),
                parse_error=sum(1 for c in ctrls if (c.get("appearance") or {}).get("parse_error")),
                reasons=dict(reasons.most_common(12)))
            row["pct"]=round(100*row["restored"]/row["statements"],2) if row["statements"] else None
        except Exception as e: row["error"]=repr(e)
        rows.append(row); print(name,ver,row.get("restored"),"/",row.get("statements"),row.get("pct"),
                                "desync",row.get("desyncs"),"parse_err",row.get("parse_error"),row.get("error",""),flush=True)
    agg={}
    for key,ss in [("all",rows)]+[(f"VB{v}",[r for r in rows if r["vb_version"]==v]) for v in (1,2,3)]:
        ok=[r for r in ss if "error" not in r]
        a=dict(samples=len(ok),statements=sum(r["statements"] or 0 for r in ok),
               restored=sum(r["restored"] or 0 for r in ok),desyncs=sum(r["desyncs"] or 0 for r in ok),
               procs=sum(r["procs"] or 0 for r in ok),parse_error=sum(r["parse_error"] or 0 for r in ok),
               controls=sum(r["controls"] or 0 for r in ok))
        a["pct"]=round(100*a["restored"]/a["statements"],2) if a["statements"] else None; agg[key]=a
    json.dump(dict(meta=dict(decoder=dec,sha256=hashlib.sha256(open(dec,"rb").read()).hexdigest()),
                   agg=agg,samples=rows),open(sys.argv[2],"w",encoding="utf-8"),ensure_ascii=False,indent=1)
    print(json.dumps(agg,ensure_ascii=False))
if __name__=="__main__": main()
