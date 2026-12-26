#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vb1_decoder 第二輪實測：以 rodent.exe 驗證解碼結果。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vb1_decoder import analyze, push_small_value, HandlerTable

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..", "work", "evidence", "orig")
report = analyze(os.path.join(BASE, "rodent.exe"),
                 os.path.join(BASE, "vbrun100.dll"))
mods = {m["rcdata_id"]: m for m in report["modules"]}
fails = []


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name +
          (f"  {detail}" if detail else ""))
    if not cond:
        fails.append(name)


# --- 第一輪迴歸 ---
check("NE 匯入 VBRUN100", report["ne"]["imported_modules"] == ["VBRUN100"])
check("專案檔案清單", "RODENT2.FRM" in report["project"]["files"])
check("模組數 4", len(mods) == 4, str(sorted(mods)))
check("Form1 符號 >=268", mods[2]["symbol_count"] >= 268,
      str(mods[2]["symbol_count"]))
names = [s["name"] for s in mods[2]["symbols"]]
for n in ["pi2", "cFieldC", "modePLAY", "chKAT", "mplvlck", "LevelDraw",
          "BadFMoveKat", "YarnDirFFire"]:
    check(f"符號含 {n}", n in names)
check("push_small 公式（上限 11，0x2c4a 是 imm16）",
      [push_small_value(t) for t in (0x2BFB, 0x2C03, 0x2C0E, 0x2C14,
                                     0x2C20, 0x2C44, 0x2C4A)]
      == [0, 1, 2, 3, 5, 11, None])

# --- 程序表頭精確切分 ---
total_procs = sum(m["stats"]["proc_count"] for m in mods.values())
total_ok = sum(m["stats"]["proc_endproc_ok"] for m in mods.values())
check("程序切分 58/58 ENDPROC 對齊", (total_procs, total_ok) == (58, 58),
      f"{total_ok}/{total_procs}")
check("Form1 50 程序", mods[2]["stats"]["proc_count"] == 50)
check("LEVEL 6 程序", mods[4]["stats"]["proc_count"] == 6)
check("四模組失步 0",
      all(m["stats"]["desync_count"] == 0 for m in mods.values()))
proc_names = {p["desc"]: p["name"] for p in mods[2]["procs"]}
for desc, name in [(112, "AppSize"), (250, "Form_Load"), (158, "AppInit"), (1078, "LevelDraw"),
                   (1308, "GuyMove"), (1630, "BadFMoveKat"),
                   (2090, "t_timer"), (2136, "ModeSet"), (2228, "MinMod")]:
    check(f"desc {desc} = {name}", proc_names.get(desc) == name,
          str(proc_names.get(desc)))

# --- symbase 自動發現 ---
check("Form1 symbase 自動發現 0x1a8a", mods[2]["symbase"] == 0x1A8A,
      hex(mods[2]["symbase"]))
check("GLB symbase 自動發現 0x10e1", mods[3]["symbase"] == 0x10E1,
      hex(mods[3]["symbase"]))
check("LEVEL symbase 自動發現 0x202", mods[4]["symbase"] == 0x202,
      hex(mods[4]["symbase"]))

# --- 常數表（描述子命名 + 完整索引） ---
tables = {k: v["values"] for k, v in mods[2]["array_tables"].items()}
check("mpitime 命名表", tables.get("mpitime") == [2000, 1000, 500, 275, 180],
      str(tables.get("mpitime")))
check("mplvlmin", tables.get("mplvlmin") == [5, 4, 5, 2, 3, 4])
check("mplvlck", tables.get("mplvlck") == [3, 3, 6, 2, 4, 4])
check("mplvldk", tables.get("mplvldk") == [3, 3, 4, 2, 3, 3])
check("mplvlpery", tables.get("mplvlpery") == [100, 90, 87, 100, 50, 50])
check("mpkeydir 完整索引（含 -1 與預設 0）",
      tables.get("mpkeydir") == [5, 4, 3, 6, -1, 2, 7, 0, 1, 0, 0],
      str(tables.get("mpkeydir")))
check("mpdirdx 完整索引", tables.get("mpdirdx") == [0, 1, 1, 1, 0, -1, -1, -1, 0],
      str(tables.get("mpdirdx")))
check("mpdirdy 完整索引", tables.get("mpdirdy") == [-1, -1, 0, 1, 1, 1, 0, -1, 0])
check("mptypech", tables.get("mptypech") == [16, 17])
check("mpmodetime 補齊（mode 索引）",
      tables.get("mpmodetime") == [0, 500, 100, 100, 0, 100, 0, 50, 50,
                                   100, 0, 100, 100, 0],
      str(tables.get("mpmodetime")))

scalars = {s["name"]: s["value"] for s in mods[2]["scalar_assignments"]
           if s["name"]}
check("pi2 = 2pi", abs(scalars.get("pi2", 0) - 6.2831852) < 1e-6)
check("rad50MinC = pi2*25/30",
      abs(scalars.get("rad50MinC", 0) - 6.2831852 * 25 / 30) < 1e-6,
      str(scalars.get("rad50MinC")))
check("cFieldC = 23", scalars.get("cFieldC") == 23)
check("cbadMaxC = 20", scalars.get("cbadMaxC") == 20)
check("chKAT = 16", scalars.get("chKAT") == 16)
check("modePLAY = 6", scalars.get("modePLAY") == 6)

glb_scalars = {s["name"]: s["value"] for s in mods[3]["scalar_assignments"]
               if s["name"]}
check("GLB 字串 slot 命名 szAppCaptionC",
      glb_scalars.get("szAppCaptionC") == "Rodent's Revenge")
check("GLB 字串 szEnterLvlC",
      glb_scalars.get("szEnterLvlC") == "Enter Starting Level: (1-50)")

# --- Declare 結構化 ---
decls = mods[3]["declares"]
check("Declare 14 條", len(decls) == 14, str(len(decls)))
sigs = {d["name"]: d["signature"] for d in decls}
check("FldDraw 簽名", sigs.get("FldDraw") ==
      'Declare Sub FldDraw Lib "field100" (ctl, x As Integer, '
      'y As Integer, ch As Integer)', sigs.get("FldDraw"))
check("WepScore 簽名含 Long", "score As Long" in sigs.get("WepScore", ""))
check("WinHelp ulData As Any", "ulData As Any" in sigs.get("WinHelp", ""))
check("FldGet 為 Function",
      any(d["name"] == "FldGet" and d["is_function"] for d in decls))

# --- 呼叫 / 型別 / slot 覆蓋率 ---
check("Form1 呼叫目標全命名",
      mods[2]["stats"]["call_named"] == mods[2]["stats"]["call_count"] > 100,
      f"{mods[2]['stats']['call_named']}/{mods[2]['stats']['call_count']}")
check("型別 token 分類 100%（四模組）",
      all(m["stats"]["type_coverage"] == 1.0 for m in mods.values()))
check("Form1 slot 命名率 >85%", mods[2]["stats"]["slot_coverage"] > 0.85,
      str(mods[2]["stats"]["slot_coverage"]))
check("Form1 語意命名率 >95%",
      mods[2]["stats"]["semantic_coverage"] > 0.95,
      str(mods[2]["stats"]["semantic_coverage"]))

# --- handler 模擬器 ---
with open(os.path.join(BASE, "vbrun100.dll"), "rb") as f:
    ht = HandlerTable(f.read())
check("模擬器 CALL operand 4 bytes", ht.operand_len(0x3D76) == 4)
check("模擬器 PUSH_DOUBLE operand 8 bytes", ht.operand_len(0x2C72) == 8)
check("模擬器 BOS operand 0", ht.operand_len(0x3651) == 0)
check("模擬器 DECL operand 2 bytes", ht.operand_len(0x373F) == 2)
check("模擬器 LOAD_ARRAY_ADDR operand 4 bytes", ht.operand_len(0x077A) == 4)
check("描述字 BOS4 = 0x0400", ht.descriptor_word(0x364B) == 0x0400)
check("描述字 DECL Integer = 0x000d", ht.descriptor_word(0x373F) == 0x000D)

# --- 偽 Basic ---
pseudo = mods[2]["pseudo_basic"]
check("偽 Basic AppInit 陣列賦值",
      any("mpkeydir(4) = (-1)" in line for line in pseudo.get("AppInit", [])))
check("偽 Basic LevelDraw 公式",
      any("perY = mplvlpery(lvl6G)" in line
          for line in pseudo.get("LevelDraw", [])))
check("偽 Basic GuyMove 呼叫還原",
      any("FldDraw(" in line for line in pseudo.get("GuyMove", [])))
check("偽 Basic 還原率 >75%",
      report["completion"]["components"]["偽 Basic 還原"]["value"] > 0.75,
      str(report["completion"]["components"]["偽 Basic 還原"]["value"]))

# --- 稽核修正迴歸（推磚到底 bug 檢驗案例）---
# Else 本體必須輸出 Else 行：FPushBlock 其他 ch（牆等）Else -> Exit Do，
# 不可看似落到 Wend。
_fpush = pseudo.get("FPushBlock", [])
check("偽 Basic FPushBlock Else 分支",
      any(line.strip() == "Else" for line in _fpush)
      and any("Exit Do" in line and "@4faa" in line for line in _fpush),
      " / ".join(l.strip() for l in _fpush[-6:]))
# Integer 比較方向依 vbrun100 handler：vk>=33、vk<=40、lvlG>=3、cguyG<=0
_all = [l for lines in pseudo.values() for l in lines]
check("偽 Basic 比較方向 vk 範圍",
      any("(vk >= 33) And (vk <= 40)" in l for l in _all))
check("偽 Basic 比較方向 lvlG>=3 / cguyG<=0",
      any("(lvlG >= 3)" in l for l in _all)
      and any("(cguyG <= 0)" in l for l in _all))
check("偽 Basic 比較方向 chDraw<>chBLOCK",
      any("(chDraw <> chBLOCK)" in l for l in _fpush))

# --- 稽核修正迴歸（時鐘座標檢驗案例）---
# qualified 屬性 operand=symoff，須解析為 left/top/width/height 等，
# 不可輸出 prop_xxxx；Variant 運算/型別標記/整除/Sin/Cos/Step 座標
# 與單行 If 本體須還原，否則 AppSize 時鐘置中公式被誤讀。
_appsize = pseudo.get("AppSize", [])
check("偽 Basic AppSize 時鐘置中公式",
      any("pixTime.left = ((scalewidth - pixTime.width) \\ 2)" in l
          for l in _appsize)
      and any("pixTime.top = 2" in l for l in _appsize),
      " / ".join(l.strip() for l in _appsize[-5:]))
check("偽 Basic AppSize 生命座標公式",
      any("pixGuy.left = (2 + fld.cxChar)" in l for l in _appsize)
      and any("pixGuy.top = ((fld.top - fld.cxChar) \\ 2)" in l
              for l in _appsize)
      and any("pixGuy.width = (fld.cxChar * 5)" in l for l in _appsize))
check("偽 Basic 單行 If 本體（ht 取最大值）",
      any("If (fld.cxChar > ht) Then ht = fld.cxChar" in l
          for l in _appsize)
      and any("If (pixTime.height > ht) Then ht = pixTime.height" in l
              for l in _appsize))
_pixtime = pseudo.get("pixTime_Paint", [])
check("偽 Basic 時鐘 Line Step+Sin/Cos",
      any("pixTime.Line (15.0, 17.0)-Step(((-10.0) * Sin((pi2 - s)))"
          in l for l in _pixtime)
      and any("Step(((-4.0) * l), ((-4.0) * s)), 16711680" in l
              for l in _pixtime),
      " / ".join(l.strip() for l in _pixtime[-5:]))
check("偽 Basic prop_ 未定名歸零（rodent）",
      not any("prop_" in l for l in _all))
check("偽 Basic Form_Paint 分數座標",
      any("currentx = ((scalewidth - Me.TextWidth(s)) - 2)" in l
          for l in pseudo.get("Form_Paint", []))
      and any("currenty = ((fld.top - Me.TextHeight(s)) \\ 2)" in l
              for l in pseudo.get("Form_Paint", [])))

# --- 完成度 ---
check("完成度 >=90%", report["completion"]["percent"] >= 90,
      str(report["completion"]["percent"]))

print(f"\n{len(fails)} FAIL" if fails else "\nALL PASS")
sys.exit(1 if fails else 0)
