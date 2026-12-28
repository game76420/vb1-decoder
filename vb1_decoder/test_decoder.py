#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vb1_decoder 實測：rodent.exe（VB1）+ VB2/VB3 版本偵測/解碼（第六、七輪）。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vb1_decoder import (analyze, push_small_value, HandlerTable,
                         detect_vb_version, detect_vb_version_file,
                         find_runtime_for, vb23_token_semantics,
                         _vb23_classify_operand, _vb23_parse_declare_pool,
                         VB3_CALL_TOKENS, VB23_ARRAY_TOKENS,
                         classify_vb1_strict, _vb23_pseudo_proc)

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
# Else 本體出口：Wend 後直接 Return，Exit While 與 Exit Function
# 編譯目標相同不可區分（Rattler 稽核），呈迴圈出口 Exit While。
check("偽 Basic FPushBlock Else 分支",
      any(line.strip() == "Else" for line in _fpush)
      and any("Exit While" in line and "@4faa" in line for line in _fpush),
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

# --- 稽核修正迴歸（Rattler Race 檢驗案例，第三批）---
_rattler = analyze(
    os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "work_v3", "samples", "rattler", "RATTLER.EXE"),
    os.path.join(BASE, "vbrun100.dll"))
_rpseudo = {}
for _m in _rattler["modules"]:
    _rpseudo.update(_m["pseudo_basic"])
_rall = [l for lines in _rpseudo.values() for l in lines]


def _has(proc, frag):
    return any(frag in l for l in _rpseudo.get(proc, []))


check("Rattler 完成度 100% 且偽 Basic 全還原",
      _rattler["completion"]["percent"] == 100.0
      and _rattler["totals"]["pseudo_restored"]
      == _rattler["totals"]["pseudo_statements"] == 1145,
      str(_rattler["totals"]))
# 單行 If…Else 不可吞/錯置 Then 分支
check("Rattler WormSetLen If/Else",
      _has("WormSetLen",
           "If fDelta Then lenWormTarg(iw) = (lenWormTarg(iw) + lenT) "
           "Else lenWormTarg(iw) = lenT"))
check("Rattler MoveSnakeAtWorm 方向 Else",
      _has("MoveSnakeAtWorm",
           "If (dx > 0) Then MoveSnakeAtWorm = DIR_E "
           "Else MoveSnakeAtWorm = DIR_W")
      and _has("MoveSnakeAtWorm",
               "If (dy > 0) Then MoveSnakeAtWorm = DIR_S "
               "Else MoveSnakeAtWorm = DIR_N")
      and _has("MoveSnakeAtWorm", "dx = Sgn((WormXHead(0)"))
check("Rattler NewApples ElseIf 分支",
      _has("NewApples", "Then max = (cAppleMaxC - cApple) "
           "ElseIf (modeG <= MODE_DEMO1) Then max = 4")
      and _has("NewApples", "Exit While"))
check("Rattler 擦尾 ch If/Else 不反轉",
      _has("Worm_ChDoMove", "Then t = 21 Else t = CHR_OPEN"))
# 守衛 If 與機率條件不可遺失
check("Rattler 鍵盤/滑鼠守衛",
      _has("Field_KeyDown",
           "((modeG < MODE_PLAY) Or (modeG > MODE_EXITING)) Or "
           "(WormYHead(0) = cxyFieldCM1)) Then Exit Sub")
      and _has("Form_MouseDown",
               "If ((modeG < MODE_PLAY) Or (modeG > MODE_EXITING)) "
               "Then Exit Sub"))
check("Rattler 出口 X 條件",
      _has("MoveWorm", "If (WormYHead(0) = 0) Then "
           "If (WormXHead(0) = cxyFieldCD2) Then SetMode(MODE_EXITING)"))
check("Rattler Timer Rnd 機率",
      _has("Timer1_Timer", "(Rnd < 0.4)")
      and _has("Timer1_Timer", "If (Rnd < 0.1) Then FldDraw")
      and not any("1# <" in l for l in _rall))
# 賦值/回傳不可遺失
check("Rattler GetPrivateProfileInt 賦值",
      _has("Form_Load", "sizeDef = GetPrivateProfileInt(")
      and _has("Form_Load", "skillG = GetPrivateProfileInt("))
check("Rattler 回傳 FldGet / Recurse ch / fVis",
      _has("Worm_ChDoMove", "Worm_ChDoMove = FldGet(")
      and _has("Recurse", "ch = mpchch(FldDirGet(")
      and _has("SizeField", "If visible Then fVis = 1"))
check("Rattler MsgBox 比較式",
      _has("uStart_Click",
           "If (MsgBox(szNewGameC, 1, szAppCaptionC) <> 2) Then")
      and _has("Form_Load", "MsgBox((((s & Chr$(13))"))
check("Rattler Movement 寫入引數（Abs）",
      _has("Form_Unload",
           "WritePrivateProfileString(szAppExeC, szKeyMovementC, "
           "Str$(Abs(fRelativeG)), szIniC)"))
# Exit/Dim/For/2D 陣列/引數順序/slot 定名/常數表
check("Rattler Exit 種類",
      _has("Recurse", "Exit Function")
      and _has("BallNew", "Exit For")
      and not any("Exit Do" in l for l in _rall))
check("Rattler Dim 不誤標 Else",
      not any("Else: Dim" in l for l in _rall)
      and _has("MoveWorm", "Dim t As Integer: Dim i As Integer"))
check("Rattler For 標頭",
      _has("InitWorm", "For i = 0 To 128")
      and not any("For var@" in l for l in _rall))
check("Rattler 2D 陣列左值與引數",
      _has("WormNew", "xTrail(iw, 2) = x")
      and _has("WormErase",
               "FldDraw(Form1.field, xTrail(iw, iTrailT(iw)), "
               "yTrail(iw, iTrailT(iw)), CHR_OPEN)"))
check("Rattler BitBlt/Line 引數",
      _has("HScroll1_Change",
           "BitBlt(map.hdc, 0, 0, 33, 33, form1.map.hdc, "
           "((hscroll1.value \\ 10) * 33), "
           "((hscroll1.value Mod 10) * 33), OP_SRCCOPY)")
      and _has("Outline", "ctl.parent.Line ((ctl.left - d), "
               "(ctl.top - d))-Step(")
      and _has("SetMode", "t = ((levelG + 1) Mod 10)"))
check("Rattler slot 定名與 Method_3977 歸零",
      not any("slot_" in l or "Method_3977" in l for l in _rall)
      and _has("WormInit", "mpdirdx(DIR_NE) = 1")
      and _has("WormInit", "mpdirCCW(DIR_N) = DIR_W"))
_rtables = {}
for _m in _rattler["modules"]:
    _rtables.update(_m["array_tables"])
check("Rattler mpmodetimer 常數表",
      _rtables.get("mpmodetimer", {}).get("values")
      == [90, 0, 0, 90, 90, 0, 10, 90, 5000],
      str(_rtables.get("mpmodetimer")))

# --- 完成度 ---
check("完成度 >=90%", report["completion"]["percent"] >= 90,
      str(report["completion"]["percent"]))
check("rodent vb_version=1", report.get("vb_version") == 1
      and report.get("is_vb1") is True)

# --- 第六輪：版本偵測 / VB2 / VB3（樣本不在 repo 時 SKIP 明示）---
check("版本偵測 VBRUN100/200/300",
      detect_vb_version(["VBRUN100"]) == (1, "VBRUN100")
      and detect_vb_version(["KERNEL", "VBRUN200"]) == (2, "VBRUN200")
      and detect_vb_version(["VBRUN300"]) == (3, "VBRUN300")
      and detect_vb_version(["KERNEL"]) == (None, None)
      and detect_vb_version(["VBRUN400"]) == (None, "VBRUN400"))
_HERE = os.path.dirname(os.path.abspath(__file__))
_VB2_EXE = os.path.join(_HERE, "work_v6", "samples", "vb2",
                        "ball-climber", "BALLCLIM.EXE")
_VB2_RT = os.path.join(_HERE, "work_v6", "runtime", "VBRUN200.DLL")
_VB3_EXE = os.path.join(_HERE, "work_v6", "samples", "vb3",
                        "accordion-solitaire", "ACCORD.EXE")
_VB3_RT = os.path.join(_HERE, "work_v6", "runtime", "VBRUN300.DLL")
if os.path.exists(_VB2_EXE) and os.path.exists(_VB2_RT):
    check("VB2 檔案版本偵測", detect_vb_version_file(_VB2_EXE) == (2, "VBRUN200"))
    _r2 = analyze(_VB2_EXE, _VB2_RT)
    _t2 = _r2["totals"]
    check("VB2 Ball Climber 解碼",
          _r2["vb_version"] == 2 and not _r2["is_vb1"]
          and _t2["procs_ok"] == _t2["procs"] == 10
          and _t2["desyncs"] == 0 and _t2["tokens"] == 1532,
          f"{_r2['completion']['percent']}% {_t2}")
    check("VB2 表單/控制項名",
          _r2["forms"][0]["name"] == "Form1"
          and _t2["controls_named"] == 9)
    check("VB2 程序名直接還原 0%",
          _t2["proc_name_direct"] == 0 and _t2["proc_name_total"] == 10
          and all("推定" in p["name_source"]
                  for m in _r2["modules"] for p in m["procs"]))
    check("VB2 呼叫對應 seg3 描述子（推定名）",
          _t2["calls_named"] == _t2["calls"] == 10)
    check("VB2 偽 Basic partial 明標",
          any("partial" in line
              for m in _r2["modules"]
              for lines in m["pseudo_basic"].values() for line in lines))
    _bad = analyze(_VB2_EXE, _VB3_RT)
    check("VB2 配錯 runtime 不使用、完成度 0",
          _bad["completion"]["percent"] == 0.0
          and "配對不符" in (_bad["runtime_warning"] or ""))
else:
    print("SKIP VB2 樣本/runtime 不存在（work_v6/samples/vb2、work_v6/runtime）")
if os.path.exists(_VB3_EXE) and os.path.exists(_VB3_RT):
    check("VB3 檔案版本偵測", detect_vb_version_file(_VB3_EXE) == (3, "VBRUN300"))
    _r3 = analyze(_VB3_EXE, _VB3_RT)
    _t3 = _r3["totals"]
    check("VB3 Accordion 解碼",
          _r3["vb_version"] == 3 and not _r3["is_vb1"]
          and _t3["procs_ok"] == _t3["procs"] == 29
          and _t3["desyncs"] == 0,
          f"{_r3['completion']['percent']}% {_t3}")
    check("VB3 表單/控制項名",
          [f["name"] for f in _r3["forms"]] ==
          ["Form1", "Form3", "Lost", "WonForm"]
          and _t3["controls_named"] == 22)
    check("VB3 程序名直接還原 0%、真呼叫直呼叫全對應",
          _t3["proc_name_direct"] == 0
          and _t3["calls_named"] == _t3["calls_direct"] == 31
          and _t3["calls"] == 60 and _t3["calls_indirect"] == 29)
    check("VB3 runtime 配對驗證",
          _r3["runtime"]["matched"] is True
          and _r3["runtime"]["resident_name"] == "VBRUN300")
else:
    print("SKIP VB3 樣本/runtime 不存在（work_v6/samples/vb3、work_v6/runtime）")
# --- 第七輪迴歸：陣列非呼叫/屬性方向/比較方向/事件命名/Declare/表單 ---
check("VB3 陣列家族非呼叫分母",
      VB3_CALL_TOKENS == {0x62DD, 0x62E0, 0x62A7}
      and not (VB3_CALL_TOKENS & VB23_ARRAY_TOKENS)
      and vb23_token_semantics(3, 0x00CC)[0] == "STORE_ARRAY_ELEM"
      and vb23_token_semantics(3, 0x006A)[0] == "LOAD_ARRAY_ELEM_B"
      and vb23_token_semantics(3, 0x62DD)[0] == "CALL_PROC"
      and vb23_token_semantics(2, 0x00CC)[0] == "STORE_ARRAY_ELEM")
check("屬性 get/set 方向（kind 定案）",
      vb23_token_semantics(2, 0x4AC6)[0] == "SET_PROP_DISPATCH"
      and vb23_token_semantics(2, 0x4A5D)[0] == "GET_PROP_DISPATCH"
      and vb23_token_semantics(3, 0x4C72)[0] == "SET_PROP_DESC"
      and vb23_token_semantics(3, 0x4C09)[0] == "GET_PROP_DESC_B"
      and vb23_token_semantics(3, 0x4A63)[0] == "RESOLVE_PROP_DESC")
check("VB2 比較方向修正（LE/GE 舊標籤實為 GT/LT）",
      vb23_token_semantics(2, 0x3833)[0] == "CMP_GT_INT"
      and vb23_token_semantics(2, 0x3846)[0] == "CMP_LT_INT_B")
check("operand 分類（身分/真名分開）",
      _vb23_classify_operand("LOAD_GLOBAL_INT", 0x00A0) == "heap_offset"
      and _vb23_classify_operand("GET_PROP_DISPATCH", 0xC008) == "prop_id"
      and _vb23_classify_operand("GET_PROP_IDX", 0x8003) == "control_index"
      and _vb23_classify_operand("STORE_LOCAL_ADDR", 0xFFFE) == "special_ff")
_pool = _vb23_parse_declare_pool(
    b"\x05User.\x00\x00\x00\x08FillRect\x48\x00\x00")
check("Declare 池格式（哨兵 link 0x48 不併入名尾）",
      _pool is not None and _pool["dlls"] == ["User."]
      and [f["name"] for f in _pool["functions"]] == ["FillRect"])
if os.path.exists(_VB2_EXE) and os.path.exists(_VB2_RT):
    _names2 = [p["name"] for m in _r2["modules"] for p in m["procs"]]
    check("VB2 事件命名（控制項真名_事件推定名）",
          _names2[:3] == ["Command1_Click", "Command2_Click",
                          "Command3_Click"]
          and "Timer1_Timer" in _names2
          and _t2["events_named_control"] == _t2["events_total"] == 4)
    check("VB2 表單 caption/幾何/控制項記錄",
          _r2["forms"][0]["caption"] is not None
          and _r2["forms"][0]["geometry"] is not None
          and _t2["control_records"] == 9
          and _t2["slot_identity"] == _t2["slot_ops"] == 269)
    _pseudo2 = "\n".join(line for m in _r2["modules"]
                          for lines in m["pseudo_basic"].values()
                          for line in lines)
    check("VB2 偽 Basic 陣列賦值方向（00CC store）",
          " = " in _pseudo2 and "call_desc" not in _pseudo2)
if os.path.exists(_VB3_EXE) and os.path.exists(_VB3_RT):
    check("VB3 Declare 池/外部描述子數量相等",
          _t3["declare_functions"] == _t3["ext_descriptors"] == 11
          and _t3["declare_link_records_matched"]
          == _t3["declare_link_records_nonzero"] == 4)
    check("VB3 表單 caption/幾何",
          _t3["form_caption"] == 4 and _t3["form_geometry"] == 3
          and _t3["slot_identity"] == _t3["slot_ops"] == 380)  # 第八輪新 LOAD/STORE 標籤入分母
    check("VB3 陣列存取另計不入呼叫",
          _t3["array_access"] == 30 and _t3["calls"] == 60)

# --- 第八輪迴歸：Tier A handler 定案/真 bug 修正 ---
check("第八輪 runtime dispatch 身分（&/Chr$/Mid$）",
      vb23_token_semantics(3, 0x3D47)[0] == "STR_CONCAT"
      and vb23_token_semantics(2, 0x3BC1)[0] == "STR_CONCAT"
      and vb23_token_semantics(3, 0x74C9)[0] == "CHR_FN"
      and vb23_token_semantics(3, 0x75BC)[0] == "MID_FN"
      and vb23_token_semantics(2, 0x6872)[0] == "MID_FN")
check("第八輪 Variant 運算子表定案",
      vb23_token_semantics(3, 0x40DF)[0] == "VARIANT_ADD"
      and vb23_token_semantics(3, 0x416A)[0] == "VARIANT_SUB"
      and vb23_token_semantics(3, 0x4160)[0] == "VARIANT_MUL"
      and vb23_token_semantics(2, 0x3F56)[0] == "VARIANT_ADD"
      and vb23_token_semantics(2, 0x3FD0)[0] == "VARIANT_SUB")
check("第八輪參照載入族標籤",
      vb23_token_semantics(3, 0x4CA8)[0] == "LOAD_PROP_REF"
      and vb23_token_semantics(3, 0x4EB0)[0] == "GET_PROP_IDX"
      and vb23_token_semantics(2, 0x2A87)[0] == "LOAD_GLOBAL_VARIANT_C")
if os.path.exists(_VB3_EXE) and os.path.exists(_VB3_RT):
    _pseudo3 = "\n".join(line for m in _r3["modules"]
                          for lines in m["pseudo_basic"].values()
                          for line in lines)
    check("第八輪 SET_PROP operand 屬性不丟棄",
          ".prop_" in _pseudo3 and "variant_op" not in _pseudo3)

# --- 第九輪迴歸：dispatch/Variant/Declare/method/間接/結構化/Strict-A ---
check("第九輪 dispatch 字串族身分（Left/Right/String/LTrim/Len）",
      vb23_token_semantics(3, 0x756A)[0] == "LEFT_FN"
      and vb23_token_semantics(3, 0x75EF)[0] == "RIGHT_FN"
      and vb23_token_semantics(2, 0x6820)[0] == "LEFT_FN"
      and vb23_token_semantics(2, 0x68A5)[0] == "RIGHT_FN"
      and vb23_token_semantics(3, 0x7696)[0] == "STRING_FN_STR"
      and vb23_token_semantics(3, 0x7604)[0] == "SPACE_FN"
      and vb23_token_semantics(3, 0x75F5)[0] == "LTRIM_FN"
      and vb23_token_semantics(3, 0x7594)[0] == "LEN_FN"
      and vb23_token_semantics(3, 0x760A)[0] == "STR_FN_GUESS")
check("第九輪 Variant Or/比較與 4468/42C6 實為 =",
      vb23_token_semantics(3, 0x4312)[0] == "VARIANT_OR"
      and vb23_token_semantics(3, 0x4468)[0] == "VARIANT_EQ_CMP"
      and vb23_token_semantics(2, 0x42C6)[0] == "VARIANT_EQ_CMP"
      and vb23_token_semantics(3, 0x447A)[0] == "VARIANT_NE_CMP"
      and vb23_token_semantics(3, 0x449E)[0] == "VARIANT_LT_CMP"
      and vb23_token_semantics(3, 0x44C2)[0] == "VARIANT_GT_CMP"
      and vb23_token_semantics(2, 0x4320)[0] == "VARIANT_GT_CMP")
check("第九輪 Declare frame/ADJ_SP/method vtable30 標籤",
      vb23_token_semantics(3, 0x6819)[0] == "ADJ_SP"
      and vb23_token_semantics(3, 0x4A23)[0] == "CALL_METHOD_VT30"
      and vb23_token_semantics(2, 0x4875)[0] == "CALL_METHOD_VT30"
      and vb23_token_semantics(3, 0x4B61)[0] == "CALL_METHOD"
      and vb23_token_semantics(2, 0x49B5)[0] == "CALL_METHOD")
check("第九輪 VB1 Strict-A 分類（字串內 ?/推測不誤判）",
      "placeholder_qmark" not in classify_vb1_strict(
          'MsgBox "Ok to start new game?"')
      and "explicit_guess" not in classify_vb1_strict(
          'x = "推測"')
      and "unquoted_const_string" in classify_vb1_strict(
          "Const szNewGameC = Ok to start")
      and "placeholder_method" in classify_vb1_strict(
          "ctl.Method_3() ' 方法碼推測")
      and "comment_only" in classify_vb1_strict("' PROCENTRY 參數描述子")
      and "return_exit_ambiguity" in classify_vb1_strict("Return/Exit")
      and "identity_name" in classify_vb1_strict("x = pieces(p).field_fe")
      and "placeholder_qmark" in classify_vb1_strict("x = Left$?(s, 1)"))


def _ins(off, tok, mn, ops=None, **kw):
    d = {"off": off, "token": tok, "mnemonic": mn,
         "operands": ops or [], "family": False}
    d.update(kw)
    return d


# method 引數模型 + CALL_FRAME 不 pop method 回傳
_lines, _st = _vb23_pseudo_proc(3, "P", [
    _ins(0, 0x4919, "BOS"), _ins(2, 0x37E4, "PUSH_0"),
    _ins(4, 0x4A54, "LOAD_DESC", [100]),
    _ins(8, 0x4FC3, "DIM_LOCAL_C"), _ins(10, 0x3766, "TYPE_DESC_78"),
    _ins(12, 0x3714, "PUSH_STRING_LIT", [0, 1], string="x"),
    _ins(20, 0x6819, "ADJ_SP", [65534]),
    _ins(24, 0x4B61, "CALL_METHOD", [76, 6, 19288, 2, 1]),
    _ins(36, 0x4FFC, "CALL_FRAME", [1]),
    _ins(40, 0x3763, "TYPE_DESC_69"),
    _ins(42, 0x4919, "BOS"), _ins(44, 0x37E4, "PUSH_0"),
    _ins(46, 0x4A54, "LOAD_DESC", [104]),
    _ins(50, 0x4FC3, "DIM_LOCAL_C"), _ins(52, 0x3766, "TYPE_DESC_78"),
    _ins(54, 0x4B61, "CALL_METHOD", [124, 0, 19288, 15, 0]),
    _ins(66, 0x4FFC, "CALL_FRAME", [1]),
], {}, seg_idx=4)
_text = "\n".join(_lines)
check("第九輪 method 引數模型（id/引數/省略槽/推定名註解）",
      '.method_2("x")' in _text and ".method_15()" in _text
      and "推定 Show" in _text and "frame cleanup" not in _text
      and _st["restored"] == 2 and _st["method_modelled"] == 2, _text)
# dispatch Left$ + Variant = 比較（4468 堆疊 pop2）
_lines, _st = _vb23_pseudo_proc(3, "P", [
    _ins(0, 0x4919, "BOS"),
    _ins(2, 0x3714, "PUSH_STRING_LIT", [0, 3], string="abc"),
    _ins(12, 0x37F0, "PUSH_2"), _ins(14, 0x756A, "LEFT_FN"),
    _ins(16, 0x2E74, "STORE_DESC_WORD", [10]),
    _ins(20, 0x4919, "BOS"), _ins(22, 0x4A54, "LOAD_DESC", [100]),
    _ins(26, 0x4C09, "GET_PROP_DESC_B", [49156]),
    _ins(30, 0x37E4, "PUSH_1"), _ins(32, 0x3896, "NEG_INT"),
    _ins(34, 0xEB0, "PUSH_TYPE_8002"),
    _ins(36, 0x4468, "VARIANT_EQ_CMP"),
    _ins(38, 0x34AF, "BRANCH_TYPED", [42]),
    _ins(42, 0x4919, "BOS"), _ins(44, 0x37E4, "PUSH_0"),
    _ins(46, 0x2E74, "STORE_DESC_WORD", [12]),
], {}, seg_idx=4)
_text = "\n".join(_lines)
check("第九輪 Left$ 渲染與 Variant = 條件（非 CBool）",
      'Left$("abc", 2)' in _text and "CBool" not in _text
      and "= (-1)" in _text and _st["variant_eq_cmp"] == 1, _text)
# 結構化 If/Else + Label 保留
_lines, _st = _vb23_pseudo_proc(3, "P", [
    _ins(0, 0x4919, "BOS"), _ins(2, 0x37E4, "PUSH_1"),
    _ins(4, 0x3500, "IF_FALSE_BRANCH", [22]),
    _ins(8, 0x4919, "BOS"), _ins(10, 0x37E4, "PUSH_1"),
    _ins(12, 0x2E74, "STORE_DESC_WORD", [10]),
    _ins(16, 0x4919, "BOS"), _ins(18, 0x3600, "BRANCH", [28]),
    _ins(22, 0x4919, "BOS"), _ins(24, 0x37E4, "PUSH_0"),
    _ins(26, 0x2E74, "STORE_DESC_WORD", [10]),
    _ins(28, 0x4919, "BOS"), _ins(30, 0x37E4, "PUSH_0"),
    _ins(32, 0x2E74, "STORE_DESC_WORD", [12]),
], {}, seg_idx=4)
_text = "\n".join(_lines)
check("第九輪結構化 If/Else/End If（restored 不灌水）",
      "If (1) Then" in _text and "\n    Else" in _text
      and "End If" in _text and _st["structured_if"] >= 1
      and _st["statements"] == 5, _text)
# 間接呼叫 id2 模板命中/未命中身分
_lines, _st = _vb23_pseudo_proc(3, "P", [
    _ins(0, 0x4919, "BOS"), _ins(2, 0x37E4, "PUSH_1"),
    _ins(4, 0x62A7, "CALL_PROC_C", [1, 336]),
    _ins(10, 0x4919, "BOS"), _ins(12, 0x37E4, "PUSH_1"),
    _ins(14, 0x62A7, "CALL_PROC_C", [1, 999]),
], {544: "BitBlt"}, seg_idx=6, indirect_map={(6, 336): 544})
_text = "\n".join(_lines)
check("第九輪間接呼叫模板命中真名/未命中 indirect 身分 partial",
      "BitBlt(1)" in _text and "indirect_6_999(1)" in _text
      and _st["indirect_resolved"] == 1
      and _st["restored"] == 1 and _st["partial"] == 1, _text)
# 索引屬性彈 index/obj、值保留
_lines, _st = _vb23_pseudo_proc(2, "P", [
    _ins(0, 0x4785, "BOS20"), _ins(2, 0x36A7, "PUSH_-1"),
    _ins(4, 0xEB0, "TAG_INT"), _ins(6, 0x2C6A, "LOAD_LOCAL_INT_B", [86]),
    _ins(10, 0xEB0, "TAG_INT"),
    _ins(12, 0x48F3, "LOAD_GLOBAL_STRING", [110]),
    _ins(16, 0x4CD9, "SET_PROP_IDX", [1, 32832]),
    _ins(22, 0x4AC6, "SET_PROP_DISPATCH", [49160]),
], {}, seg_idx=4, controls=[None] * 70)
_text = "\n".join(_lines)
check("第九輪 SET_PROP_IDX 彈索引/物件、值保留",
      ".prop_08 = -1" in _text and "(local_0056)" in _text
      and _st["restored"] == 1, _text)

check("find_runtime_for 版本檔名",
      find_runtime_for("/nonexistent-dir-xyz/foo.exe", 2) is None)

print(f"\n{len(fails)} FAIL" if fails else "\nALL PASS")
sys.exit(1 if fails else 0)
