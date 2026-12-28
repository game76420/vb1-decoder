#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""多樣本通用性回歸測試（第九輪）。

VB1 11 支（work_v3 + work_v5/newsamples，runtime vbrun100.dll）、
VB2/VB3 各 8 支（work_v6/samples，runtime work_v6/runtime）、
非 VB 四支正確拒絕。樣本/runtime 不存在時 SKIP 明示，不冒充驗證。
完成度下限為第九輪實測值（只能升不能降，容許 0.2 浮點差；
唯一例外 CARDWAR2 95.8→95.7：第九輪堆疊修正使 2 句由 restored
改 partial，量化見 work_v9/integrate_report.md）；VB1 另加 Strict-A
同分母/可執行分母下限（第九輪實測，口徑變嚴非退步，見 README）；
VB2/VB3 另加 restored 下限（第九輪實測）。
"""
import glob
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vb1_decoder import analyze, build_proc_names

HERE = os.path.dirname(os.path.abspath(__file__))
RT1 = os.path.join(HERE, "work_v3", "orig", "vbrun100.dll")
RT2 = os.path.join(HERE, "work_v6", "runtime", "VBRUN200.DLL")
RT3 = os.path.join(HERE, "work_v6", "runtime", "VBRUN300.DLL")
fails = []


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name +
          (f"  {detail}" if detail else ""))
    if not cond:
        fails.append(name)


# (相對路徑, runtime, 期望 vb_version, 最低完成度)
VB1_SAMPLES = [
    ("work_v3/orig/rodent.exe", 100.0),
    ("work_v3/samples/jigsawed/JIGSAWED.EXE", 100.0),
    ("work_v3/samples/rattler/RATTLER.EXE", 100.0),
    ("work_v3/samples/filer/FILER.EXE", 100.0),
    ("work_v3/samples/rockford/ROCKFORD.EXE", 100.0),
    # 第五輪新增 6 支（第六輪補登記）
    ("work_v5/newsamples/samples/BBRRW.EXE", 100.0),
    ("work_v5/newsamples/samples/FONTER.EXE", 100.0),
    ("work_v5/newsamples/samples/GAPS.EXE", 100.0),
    ("work_v5/newsamples/samples/SOTCALC.EXE", 100.0),
    ("work_v5/newsamples/samples/VBDIAL.EXE", 100.0),
    ("work_v5/newsamples/samples/WINWIS.EXE", 100.0),
]
VB2_SAMPLES = [
    ("work_v6/samples/vb2/hangem/HANGEM.EXE", 98.2),
    ("work_v6/samples/vb2/ball-climber/BALLCLIM.EXE", 92.7),
    ("work_v6/samples/vb2/four-seasons/FS.EXE", 91.3),
    ("work_v6/samples/vb2/double-match/DBLMATCH.EXE", 93.3),
    ("work_v6/samples/vb2/neural-ned/NEDWORLD.EXE", 95.3),
    ("work_v6/samples/vb2/zanti/ZANTI05.EXE", 96.5),
    ("work_v6/samples/vb2/kings-corners/KINGCORN.EXE", 96.4),
    ("work_v6/samples/vb2/icicle-solitaire/ICICLE.EXE", 90.3),
]
VB3_SAMPLES = [
    ("work_v6/samples/vb3/cyberspace-crossword/3DXWD.EXE", 97.1),
    ("work_v6/samples/vb3/bogle/BOGLE.EXE", 95.0),
    ("work_v6/samples/vb3/noisy-video-poker/NOISY.EXE", 91.9),
    ("work_v6/samples/vb3/game-of-the-amazons/AMAZONS.EXE", 92.3),
    ("work_v6/samples/vb3/accordion-solitaire/ACCORD.EXE", 87.7),
    ("work_v6/samples/vb3/swatm/SWATM.EXE", 94.8),
    ("work_v6/samples/vb3/wintriv/WINTRIV.EXE", 97.2),
    ("work_v6/samples/vb3/bcryp/BCRYP.EXE", 99.5),
]
NONVB = ["PIPE.EXE", "STONES.EXE", "WORDZAP.EXE", "TUTSTOMB.EXE"]


# 第九輪下限：VB1 Strict-A（同分母%, 可執行分母%）；VB2/VB3 restored 句數
VB1_STRICT_MIN = {'work_v3/orig/rodent.exe': (80.22, 95.55), 'work_v3/samples/jigsawed/JIGSAWED.EXE': (74.17, 93.99), 'work_v3/samples/rattler/RATTLER.EXE': (78.25, 96.34), 'work_v3/samples/filer/FILER.EXE': (67.27, 91.58), 'work_v3/samples/rockford/ROCKFORD.EXE': (73.63, 90.08), 'work_v5/newsamples/samples/BBRRW.EXE': (65.84, 89.19), 'work_v5/newsamples/samples/FONTER.EXE': (68.82, 85.71), 'work_v5/newsamples/samples/GAPS.EXE': (76.65, 90.43), 'work_v5/newsamples/samples/SOTCALC.EXE': (76.13, 97.59), 'work_v5/newsamples/samples/VBDIAL.EXE': (69.88, 90.49), 'work_v5/newsamples/samples/WINWIS.EXE': (70.28, 92.18)}
VB23_RESTORED_MIN = {'work_v6/samples/vb2/hangem/HANGEM.EXE': 1052, 'work_v6/samples/vb2/ball-climber/BALLCLIM.EXE': 113, 'work_v6/samples/vb2/four-seasons/FS.EXE': 836, 'work_v6/samples/vb2/double-match/DBLMATCH.EXE': 586, 'work_v6/samples/vb2/neural-ned/NEDWORLD.EXE': 1373, 'work_v6/samples/vb2/zanti/ZANTI05.EXE': 455, 'work_v6/samples/vb2/kings-corners/KINGCORN.EXE': 788, 'work_v6/samples/vb2/icicle-solitaire/ICICLE.EXE': 140, 'work_v7/blind/slgolf10/extracted/GOLF.EXE': 120, 'work_v6/samples/vb3/cyberspace-crossword/3DXWD.EXE': 7811, 'work_v6/samples/vb3/bogle/BOGLE.EXE': 740, 'work_v6/samples/vb3/noisy-video-poker/NOISY.EXE': 723, 'work_v6/samples/vb3/game-of-the-amazons/AMAZONS.EXE': 421, 'work_v6/samples/vb3/accordion-solitaire/ACCORD.EXE': 149, 'work_v6/samples/vb3/swatm/SWATM.EXE': 1209, 'work_v6/samples/vb3/wintriv/WINTRIV.EXE': 193, 'work_v6/samples/vb3/bcryp/BCRYP.EXE': 5117, 'work_v7/blind/benware/extracted/KIDGAMES/CARDWAR2.EXE': 402, 'work_v7/blind/benware/extracted/KIDGAMES/CLOCKSOL.EXE': 465, 'work_v7/blind/benware/extracted/KIDGAMES/TTT.EXE': 434}


def run_group(label, samples, runtime, version):
    if not os.path.exists(runtime):
        print(f"SKIP {label} runtime 不存在（{os.path.relpath(runtime, HERE)}）")
        return
    for rel, min_pct in samples:
        exe = os.path.join(HERE, rel)
        base = os.path.basename(exe)
        if not os.path.exists(exe):
            print(f"SKIP {label} 樣本不存在 {rel}")
            continue
        r = analyze(exe, runtime)
        t = r["totals"]
        split = (t.get("procs_ok", 0) / t["procs"]) if t.get("procs") else 0
        check(f"{base} VB{version} 判定", r.get("vb_version") == version
              and r["is_vb1"] == (version == 1),
              f"imports={r['ne']['imported_modules']}")
        check(f"{base} 程序切分 100%", split == 1.0,
              f"{t.get('procs_ok')}/{t.get('procs')}")
        check(f"{base} 失步 0", t.get("desyncs") == 0)
        check(f"{base} 完成度 >= {min_pct - 0.2}",
              r["completion"]["percent"] >= min_pct - 0.2,
              str(r["completion"]["percent"]))
        if version == 1 and rel in VB1_STRICT_MIN:
            smin, emin = VB1_STRICT_MIN[rel]
            spct = 100.0 * t["pseudo_restored_strict"] / t["pseudo_statements"]
            epct = (100.0 * t["pseudo_restored_strict_exec"]
                    / t["pseudo_statements_exec"])
            check(f"{base} Strict-A 同分母 >= {smin - 0.2}",
                  spct >= smin - 0.2, f"{spct:.2f}")
            check(f"{base} Strict-A 可執行 >= {emin - 0.2}",
                  epct >= emin - 0.2, f"{epct:.2f}")
        if version in (2, 3) and rel in VB23_RESTORED_MIN:
            check(f"{base} restored >= {VB23_RESTORED_MIN[rel]}",
                  t["pseudo_restored"] >= VB23_RESTORED_MIN[rel],
                  str(t["pseudo_restored"]))
            check(f"{base} 結構化 stats 欄位",
                  "pseudo_structured_if" in t
                  and "pseudo_retained_branch" in t
                  and "pseudo_label_defs" in t)
        if version in (2, 3):
            check(f"{base} 程序名直接還原 0%",
                  t.get("proc_name_direct") == 0
                  and t.get("proc_name_total") == t.get("procs"))


# 第七輪新盲測（work_v7/blind，樣本不在 repo 時 SKIP；hash 見 blind/report.md）
VB2_BLIND = [("work_v7/blind/slgolf10/extracted/GOLF.EXE", 96.7)]
VB3_BLIND = [("work_v7/blind/benware/extracted/KIDGAMES/CARDWAR2.EXE", 95.7),
             ("work_v7/blind/benware/extracted/KIDGAMES/TTT.EXE", 95.4),
             ("work_v7/blind/benware/extracted/KIDGAMES/CLOCKSOL.EXE", 99.1)]

run_group("VB1", VB1_SAMPLES, RT1, 1)
run_group("VB2", VB2_SAMPLES, RT2, 2)
run_group("VB3", VB3_SAMPLES, RT3, 3)
run_group("VB2盲測", VB2_BLIND, RT2, 2)
run_group("VB3盲測", VB3_BLIND, RT3, 3)

nonvb = sorted(glob.glob(os.path.join(
    HERE, "work_v3", "samples", "_nonvb_checked", "*", "*.EXE")))
if not nonvb:
    print("SKIP 非 VB 樣本不存在（work_v3/samples/_nonvb_checked）")
for exe in nonvb:
    base = os.path.basename(exe).upper()
    if base not in NONVB:
        print(f"SKIP 未登記樣本 {base}")
        continue
    r = analyze(exe, RT1 if os.path.exists(RT1) else None)
    check(f"{base} 非支援版本判定", r.get("vb_version") is None
          and not r["is_vb1"] and not r.get("supported"))
    check(f"{base} 非支援完成度 0", r["completion"]["percent"] == 0.0)

# --- 合成邊界測試 ---
check("空模組清單程序名為空", build_proc_names([]) == {})

print(f"\n{len(fails)} FAIL" if fails else "\nALL PASS")
sys.exit(1 if fails else 0)
