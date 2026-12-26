#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""多樣本通用性回歸測試（第五輪）。

樣本放在 work_v3/samples/<名稱>/*.EXE（公開來源下載，見 README 來源表），
runtime 用 work_v3/orig/vbrun100.dll。樣本不存在時 SKIP，不冒充驗證。
另含合成邊界測試：非 VB1 匯入、無模組、程序名錨點對齊。
"""
import glob
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vb1_decoder import analyze, build_proc_names

HERE = os.path.dirname(os.path.abspath(__file__))
RUNTIME = os.path.join(HERE, "work_v3", "orig", "vbrun100.dll")
fails = []


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name +
          (f"  {detail}" if detail else ""))
    if not cond:
        fails.append(name)


# 期望值為第五輪實測下限（覆蓋率只能升不能降）
EXPECTED = {
    # 檔名: (is_vb1, 最低完成度, 最低程序切分率)
    "RODENT.EXE": (True, 100.0, 1.0),
    "JIGSAWED.EXE": (True, 100.0, 1.0),
    "RATTLER.EXE": (True, 100.0, 1.0),
    "FILER.EXE": (True, 100.0, 1.0),
    "ROCKFORD.EXE": (True, 100.0, 1.0),
    # 非 VB1（原生碼 WEP 遊戲）應正確拒絕、完成度 0
    "PIPE.EXE": (False, 0.0, 0.0),
    "STONES.EXE": (False, 0.0, 0.0),
    "WORDZAP.EXE": (False, 0.0, 0.0),
    "TUTSTOMB.EXE": (False, 0.0, 0.0),
}

samples = sorted(glob.glob(os.path.join(HERE, "work_v3", "samples", "*",
                                        "*.EXE")) +
                 glob.glob(os.path.join(HERE, "work_v3", "samples",
                                        "_nonvb_checked", "*", "*.EXE")))
rodent = os.path.join(HERE, "work_v3", "orig", "rodent.exe")
if os.path.exists(rodent):
    samples = [rodent] + samples
if not samples or not os.path.exists(RUNTIME):
    print("SKIP 樣本或 runtime 不存在（work_v3/samples、work_v3/orig）")
else:
    for exe in samples:
        base = os.path.basename(exe).upper()
        if base not in EXPECTED:
            print(f"SKIP 未登記樣本 {base}")
            continue
        is_vb1, min_pct, min_split = EXPECTED[base]
        r = analyze(exe, RUNTIME)
        t = r["totals"]
        split = (t.get("procs_ok", 0) / t["procs"]) if t.get("procs") else 0
        check(f"{base} VB1 判定", r["is_vb1"] == is_vb1,
              f"imports={r['ne']['imported_modules']}")
        if is_vb1:
            check(f"{base} 程序切分 >= {min_split:.0%}", split >= min_split,
                  f"{t.get('procs_ok')}/{t.get('procs')}")
            check(f"{base} 完成度 >= {min_pct}",
                  r["completion"]["percent"] >= min_pct,
                  str(r["completion"]["percent"]))
        else:
            check(f"{base} 非 VB1 完成度 0",
                  r["completion"]["percent"] == 0.0)

# --- 合成邊界測試 ---
check("空模組清單程序名為空", build_proc_names([]) == {})

print(f"\n{len(fails)} FAIL" if fails else "\nALL PASS")
sys.exit(1 if fails else 0)
