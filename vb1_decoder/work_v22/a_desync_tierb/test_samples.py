#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""多樣本通用性回歸測試（第十三輪）。

VB1 11 支（work_v3 + work_v5/newsamples，runtime vbrun100.dll）、
VB2/VB3 各 8 支（work_v6/samples，runtime work_v6/runtime）、
非 VB 四支正確拒絕。樣本/runtime 不存在時 SKIP 明示，不冒充驗證。
完成度下限為第十三輪實測值（容許 0.2 浮點差；NEDWORLD/3DXWD/
ACCORD 等 restored 下降為第十三輪 E 抽查守衛誠實降級，口徑變嚴非退步）；
VB1 Strict-A 下限不變；VB2/VB3 restored 下限為第十三輪實測
（量化見 work_v13/integrate_report.md）。
"""
import glob
import os
import sys

sys.path.insert(0, '/home/hatch/workspace/rodents_revenge_html/tools/vb1_decoder')
import importlib.util as _ilu
_spec=_ilu.spec_from_file_location("vb1_decoder", '/home/hatch/workspace/rodents_revenge_html/tools/vb1_decoder/work_v22/a_desync_tierb/vb1_decoder_v22a.py')
_mod=_ilu.module_from_spec(_spec); _spec.loader.exec_module(_mod); sys.modules["vb1_decoder"]=_mod
from vb1_decoder import analyze, build_proc_names

HERE = '/home/hatch/workspace/rodents_revenge_html/tools/vb1_decoder'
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
    ("work_v3/orig/rodent.exe", 98.3),
    ("work_v3/samples/jigsawed/JIGSAWED.EXE", 97.8),
    ("work_v3/samples/rattler/RATTLER.EXE", 98.2),
    ("work_v3/samples/filer/FILER.EXE", 97.7),
    ("work_v3/samples/rockford/ROCKFORD.EXE", 98.1),
    # 第五輪新增 6 支（第六輪補登記）
    ("work_v5/newsamples/samples/BBRRW.EXE", 97.3),
    ("work_v5/newsamples/samples/FONTER.EXE", 98.0),
    ("work_v5/newsamples/samples/GAPS.EXE", 98.2),
    ("work_v5/newsamples/samples/SOTCALC.EXE", 97.6),
    ("work_v5/newsamples/samples/VBDIAL.EXE", 97.6),
    ("work_v5/newsamples/samples/WINWIS.EXE", 97.3),
]
VB2_SAMPLES = [
    ("work_v6/samples/vb2/hangem/HANGEM.EXE", 99.7),
    ("work_v6/samples/vb2/ball-climber/BALLCLIM.EXE", 96.8),
    ("work_v6/samples/vb2/four-seasons/FS.EXE", 98.7),
    ("work_v6/samples/vb2/double-match/DBLMATCH.EXE", 98.2),
    ("work_v6/samples/vb2/neural-ned/NEDWORLD.EXE", 99.1),
    ("work_v6/samples/vb2/zanti/ZANTI05.EXE", 98.6),
    ("work_v6/samples/vb2/kings-corners/KINGCORN.EXE", 99.2),
    ("work_v6/samples/vb2/icicle-solitaire/ICICLE.EXE", 98.7),
]
VB3_SAMPLES = [
    ("work_v6/samples/vb3/cyberspace-crossword/3DXWD.EXE", 99.2),
    ("work_v6/samples/vb3/bogle/BOGLE.EXE", 99.0),
    ("work_v6/samples/vb3/noisy-video-poker/NOISY.EXE", 99.5),
    ("work_v6/samples/vb3/game-of-the-amazons/AMAZONS.EXE", 99.1),
    ("work_v6/samples/vb3/accordion-solitaire/ACCORD.EXE", 98.7),
    ("work_v6/samples/vb3/swatm/SWATM.EXE", 99.9),
    ("work_v6/samples/vb3/wintriv/WINTRIV.EXE", 99.8),
    ("work_v6/samples/vb3/bcryp/BCRYP.EXE", 99.9),
]
NONVB = ["PIPE.EXE", "STONES.EXE", "WORDZAP.EXE", "TUTSTOMB.EXE"]


# 第十三輪下限：VB1 Strict-A（同分母%, 可執行分母%）；VB2/VB3 restored 句數
# （第十三輪實測；第十九輪 B EXPR_MARK 非敘述邊界修正後，FS/NEDWORLD/ZANTI/
# ICICLE/3DXWD/NOISY/AMAZONS/ACCORD/SWATM/CARDWAR2 十支下限改第十九輪實測：
# 原一句被誤切的片段合併，分母與 restored 句數同降、百分比上升，屬分母
# 誠實修正非退步，見 work_v19/report_b.md）
VB1_STRICT_MIN = {'work_v3/orig/rodent.exe': (80.22, 95.55), 'work_v3/samples/jigsawed/JIGSAWED.EXE': (74.17, 93.99), 'work_v3/samples/rattler/RATTLER.EXE': (78.25, 96.34), 'work_v3/samples/filer/FILER.EXE': (67.27, 91.58), 'work_v3/samples/rockford/ROCKFORD.EXE': (73.63, 90.08), 'work_v5/newsamples/samples/BBRRW.EXE': (65.84, 89.19), 'work_v5/newsamples/samples/FONTER.EXE': (68.82, 85.71), 'work_v5/newsamples/samples/GAPS.EXE': (76.65, 90.43), 'work_v5/newsamples/samples/SOTCALC.EXE': (76.13, 97.59), 'work_v5/newsamples/samples/VBDIAL.EXE': (69.88, 90.49), 'work_v5/newsamples/samples/WINWIS.EXE': (70.28, 92.18)}
# 第二十一輪：KINGCORN 955->950、3DXWD 8387->8385、AMAZONS 634->615
# 為第二十輪 C 運算元遺失/Exit 守衛誠實降級（口徑變嚴，逐支與
# work_v20/c_semantic/report.md 副本驗證吻合），非解碼退步。
VB23_RESTORED_MIN = {'work_v6/samples/vb2/hangem/HANGEM.EXE': 1165, 'work_v6/samples/vb2/ball-climber/BALLCLIM.EXE': 167, 'work_v6/samples/vb2/four-seasons/FS.EXE': 1141, 'work_v6/samples/vb2/double-match/DBLMATCH.EXE': 856, 'work_v6/samples/vb2/neural-ned/NEDWORLD.EXE': 1426, 'work_v6/samples/vb2/zanti/ZANTI05.EXE': 507, 'work_v6/samples/vb2/kings-corners/KINGCORN.EXE': 950, 'work_v6/samples/vb2/icicle-solitaire/ICICLE.EXE': 245, 'work_v7/blind/slgolf10/extracted/GOLF.EXE': 146, 'work_v6/samples/vb3/cyberspace-crossword/3DXWD.EXE': 8385, 'work_v6/samples/vb3/bogle/BOGLE.EXE': 963, 'work_v6/samples/vb3/noisy-video-poker/NOISY.EXE': 994, 'work_v6/samples/vb3/game-of-the-amazons/AMAZONS.EXE': 615, 'work_v6/samples/vb3/accordion-solitaire/ACCORD.EXE': 229, 'work_v6/samples/vb3/swatm/SWATM.EXE': 1423, 'work_v6/samples/vb3/wintriv/WINTRIV.EXE': 225, 'work_v6/samples/vb3/bcryp/BCRYP.EXE': 5210, 'work_v7/blind/benware/extracted/KIDGAMES/CARDWAR2.EXE': 501, 'work_v7/blind/benware/extracted/KIDGAMES/CLOCKSOL.EXE': 479, 'work_v7/blind/benware/extracted/KIDGAMES/TTT.EXE': 583}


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
VB2_BLIND = [("work_v7/blind/slgolf10/extracted/GOLF.EXE", 99.1)]
VB3_BLIND = [("work_v7/blind/benware/extracted/KIDGAMES/CARDWAR2.EXE", 99.5),
             ("work_v7/blind/benware/extracted/KIDGAMES/TTT.EXE", 99.8),
             ("work_v7/blind/benware/extracted/KIDGAMES/CLOCKSOL.EXE", 99.7)]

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
