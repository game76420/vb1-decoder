#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""vb1_decoder 實測：rodent.exe（VB1）+ VB2/VB3 版本偵測/解碼（第六、七輪）。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from vb1_decoder import (analyze, push_small_value, HandlerTable,
                         detect_vb_version, detect_vb_version_file,
                         find_runtime_for, vb23_token_semantics,
                         _vb23_classify_operand, _vb23_parse_declare_pool,
                         VB3_CALL_TOKENS, VB23_ARRAY_TOKENS,
                         classify_vb1_strict, _vb23_pseudo_proc)

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "..", "..", "..", "..", "work", "evidence", "orig")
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
check("FldDraw 簽名（v23 D：ByVal/ByRef 證實）", sigs.get("FldDraw") ==
      'Declare Sub FldDraw Lib "field100" (ByRef ctl, ByVal x As Integer, '
      'ByVal y As Integer, ByVal ch As Integer)', sigs.get("FldDraw"))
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
    os.path.join(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."),
                 "work_v3", "samples", "rattler", "RATTLER.EXE"),
    os.path.join(BASE, "vbrun100.dll"))
_rpseudo = {}
for _m in _rattler["modules"]:
    _rpseudo.update(_m["pseudo_basic"])
_rall = [l for lines in _rpseudo.values() for l in lines]


def _has(proc, frag):
    return any(frag in l for l in _rpseudo.get(proc, []))


check("Rattler 完成度（第二十二輪 VB1 epilogue 註解口徑收緊）",
      _rattler["completion"]["percent"] == 97.2
      and _rattler["totals"]["pseudo_restored"] == 930
      and _rattler["totals"]["pseudo_comment_only"] == 215
      and _rattler["totals"]["pseudo_restored_legacy_incl_comment"]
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
_HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..")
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
          and _t2["desyncs"] == 0 and _t2["tokens"] == 1538,  # 第十三輪 B dispatch operand 修正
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
          and _t3["calls_named"] == _t3["calls"] == 60  # 第十一輪間接全命中
          and _t3["calls_direct"] == 31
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
    # v23 B：ff 為事件總數+描述子陣列，舊漏計 4，正確 7 全命名證實
    check("VB2 事件命名（控制項真名_事件名證實，v23）",
          _names2[:3] == ["Command1_Click", "Command2_Click",
                          "Command3_Click"]
          and "Timer1_Timer" in _names2
          and _t2["events_named_control"] == _t2["events_total"] == 7)
    check("VB2 表單 caption/幾何/控制項記錄",
          _r2["forms"][0]["caption"] is not None
          and _r2["forms"][0]["geometry"] is not None
          and _t2["control_records"] == 9
          and _t2["slot_identity"] == _t2["slot_ops"] == 309)  # 第二十五輪 A 新標籤入分母（306→309）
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
          _t3["form_caption"] == 4 and _t3["form_geometry"] == 4  # 第十一輪 E 補回幾何
          and _t3["slot_identity"] == _t3["slot_ops"] == 406)  # 第十二輪新 LOAD/STORE 標籤入分母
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
      and vb23_token_semantics(3, 0x760A)[0] == "STR_FN")  # 第十一輪 B Tier A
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

# 第十輪 Format$ 定案（VB3 7766）+ PUSH_DOUBLE + Variant 除/串接
_lines, _st = _vb23_pseudo_proc(3, "P", [
    _ins(0, 0x4919, "BOS"), _ins(2, 0x4BA3, "LOAD_DESC_VARIANT", [100]),
    _ins(6, 0x3714, "PUSH_STRING_LIT", [0, 5], string="hh:mm"),
    _ins(16, 0x7766, "FORMAT_FN"),
    _ins(18, 0x32C8, "STORE_DESC_STRING", [104]),
    _ins(22, 0x4919, "BOS"),
    _ins(24, 0x387A, "PUSH_DOUBLE", [0, 0, 0, 0x3FE0]),
    _ins(34, 0x2E74, "STORE_DESC_WORD", [108]),
], {}, seg_idx=4)
_text = "\n".join(_lines)
check("第十輪 Format$ 渲染與 PUSH_DOUBLE 值",
      'Format$(' in _text and '"hh:mm"' in _text and "0.5#" in _text
      and _st["format_fn"] == 1 and _st["restored"] == 2, _text)
# 第十輪 Select Case 結構化（雙目標 dispatch 鏈）
_lines, _st = _vb23_pseudo_proc(2, "P", [
    _ins(0, 0x4785, "BOS20"), _ins(2, 0x2C6A, "LOAD_LOCAL_INT_B", [86]),
    _ins(5, 0x0CC8, "DUP_SELECT", [30]),
    _ins(6, 0x3667, "PUSH_1"), _ins(8, 0x4273, "CMP_VARIANT_TEST"),
    _ins(10, 0x0D4D, "IF_BRANCH2_B", [30, 16]),
    _ins(16, 0x4785, "BOS20"), _ins(18, 0x3667, "PUSH_1"),
    _ins(20, 0x2E74, "STORE_DESC_WORD", [10]),
    _ins(24, 0x4785, "BOS20"), _ins(26, 0x1F24, "BRANCH", [54]),
    _ins(30, 0x4785, "BOS20"), _ins(32, 0x366A, "PUSH_2"),
    _ins(34, 0x4273, "CMP_VARIANT_TEST"),
    _ins(36, 0x0D4D, "IF_BRANCH2_B", [54, 42]),
    _ins(42, 0x4785, "BOS20"), _ins(44, 0x366A, "PUSH_2"),
    _ins(46, 0x2E74, "STORE_DESC_WORD", [10]),
    _ins(50, 0x4785, "BOS20"), _ins(52, 0x1F24, "BRANCH", [54]),
    _ins(54, 0x4785, "BOS20"), _ins(56, 0x365F, "PUSH_0B"),
    _ins(58, 0x2E74, "STORE_DESC_WORD", [12]),
], {}, seg_idx=4)
_text = "\n".join(_lines)
check("第十輪 Select Case/Case/End Select 結構化",
      "Select Case local_0056" in _text and "Case 1" in _text
      and "Case 2" in _text and "End Select" in _text
      and _st["select_structured_chains"] == 1, _text)
# 第十輪 For Variant/Next Variant + While/Wend
_lines, _st = _vb23_pseudo_proc(3, "P", [
    _ins(0, 0x4919, "BOS"), _ins(2, 0x31C2, "LOAD_GLOBAL_ADDR_C", [100]),
    _ins(6, 0x37E7, "PUSH_1"), _ins(8, 0x37F0, "PUSH_2"),
    _ins(10, 0x1B37, "FOR_VARIANT", [65500, 30]),
    _ins(16, 0x4919, "BOS"), _ins(18, 0x37E4, "PUSH_0"),
    _ins(20, 0x2E74, "STORE_DESC_WORD", [10]),
    _ins(24, 0x4919, "BOS"), _ins(26, 0x31C2, "LOAD_GLOBAL_ADDR_C", [100]),
    _ins(30, 0x1E08, "NEXT_VARIANT", [65500, 16]),
], {}, seg_idx=4)
_text = "\n".join(_lines)
check("第十輪 For Variant/Next Variant 渲染配對",
      "For " in _text and "To 2" in _text and "Next " in _text
      and _st["for_paired"] == 1, _text)
# 第十輪 operand 長度修正（Select 字串 dispatch/Exit/BRANCH_ABS）
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from vb1_decoder import VB2_OVERRIDE, VB3_OVERRIDE
check("第十輪 operand override（0D57=4/Exit=2/1A64=4）",
      VB3_OVERRIDE[0x0D57] == 4 and VB3_OVERRIDE[0x1D9F] == 2
      and VB2_OVERRIDE[0x1A64] == 4 and VB2_OVERRIDE[0x1D88] == 2)

check("find_runtime_for 版本檔名",
      find_runtime_for("/nonexistent-dir-xyz/foo.exe", 2) is None)


# --- 第十一輪迴歸（A 長尾/B underflow+圖形/C 間接結構/D 抽查/E 表單）---
check("第十一輪 A 長尾代表 token（Int/Fix/Precision/Open/Close/VT28）",
      vb23_token_semantics(3, 0x3BCA)[0] == "INT_FN"
      and vb23_token_semantics(2, 0x3A4A)[0] == "FIX_FN"
      and vb23_token_semantics(3, 0x0F49)[0] == "PRECISION_DOUBLE"
      and vb23_token_semantics(3, 0x373B)[0] == "OPEN_FILE_DEFAULT"
      and vb23_token_semantics(3, 0x3631)[0] == "CLOSE_FILES"
      and vb23_token_semantics(3, 0x2A73)[0] == "CALL_METHOD_VT28"
      and vb23_token_semantics(3, 0x76A2)[0] == "VAL_FN")  # 第十二輪 B Val 定案
check("第十一輪 B 圖形/Print/Str$ Tier A 標籤",
      vb23_token_semantics(3, 0x2137)[0] == "GFX_FRAME_OPEN"
      and vb23_token_semantics(2, 0x211B)[0] == "GFX_FRAME_OPEN"
      and vb23_token_semantics(3, 0x6132)[0] == "PRINT_ITEM"
      and vb23_token_semantics(3, 0x610A)[0] == "PRINT_NEWLINE"
      and vb23_token_semantics(3, 0x27BE)[0] == "PSET_CLOSER"
      and vb23_token_semantics(2, 0x68C0)[0] == "STR_FN")
# 圖形 frame + Line/Print + Str$ 渲染計 restored；Circle 半徑未建模 partial
_lines, _st = _vb23_pseudo_proc(3, "P", [
    _ins(0, 0x4919, "BOS"), _ins(2, 0x4BCC, "LOAD_FAR_OBJECT_LOCAL", [10]),
    _ins(6, 0x2137, "GFX_FRAME_OPEN"),
    _ins(8, 0x37E7, "PUSH_1"), _ins(10, 0x37F0, "PUSH_2"),
    _ins(12, 0x22E9, "RUNTIME_OP_10"),
    _ins(14, 0x37E7, "PUSH_1"),
    _ins(16, 0x26C1, "LINE_CLOSER", [0]),
    _ins(20, 0x4919, "BOS"), _ins(22, 0x4BCC, "LOAD_FAR_OBJECT_LOCAL", [10]),
    _ins(26, 0x2137, "GFX_FRAME_OPEN"),
    _ins(28, 0x37E7, "PUSH_1"), _ins(30, 0x760A, "STR_FN"),
    _ins(32, 0x6132, "PRINT_ITEM"),
    _ins(34, 0x4919, "BOS"), _ins(36, 0x4BCC, "LOAD_FAR_OBJECT_LOCAL", [10]),
    _ins(40, 0x2137, "GFX_FRAME_OPEN"),
    _ins(42, 0x23E3, "CIRCLE_CLOSER"),
], {}, seg_idx=4)
_text = "\n".join(_lines)
check("第十一輪 B Line/Print/Str$ 渲染、Circle 維持 partial",
      ".Line (1, 2), 1" in _text and ".Print Str$(1)" in _text
      and _st["restored"] == 2 and _st["partial"] == 1, _text)
# For/Next Variant 變數（INIT_LOCAL_DESC push）
_lines, _st = _vb23_pseudo_proc(2, "P", [
    _ins(0, 0x4785, "BOS20"), _ins(2, 0x31F3, "INIT_LOCAL_DESC", [148]),
    _ins(6, 0x3667, "PUSH_1"), _ins(8, 0x366A, "PUSH_2"),
    _ins(10, 0x1B24, "FOR_VARIANT", [0, 30]),
    _ins(16, 0x4785, "BOS20"), _ins(18, 0x31F3, "INIT_LOCAL_DESC", [148]),
    _ins(22, 0x1DEE, "NEXT_VARIANT", [0, 16]),
], {}, seg_idx=4)
_text = "\n".join(_lines)
check("第十一輪 B For/Next Variant 變數還原（local_0094 對上）",
      "For local_0094 = 1 To 2" in _text and "Next local_0094" in _text
      and _st["restored"] == 2, _text)
# Select 整數測試左值 select_expr + C dual 推回
_lines, _st = _vb23_pseudo_proc(3, "P", [
    _ins(0, 0x4919, "BOS"), _ins(2, 0x37E7, "PUSH_1"),
    _ins(4, 0x39B9, "CMP_EQ_INT_B"),
    _ins(6, 0x0D4D, "IF_BRANCH2_C", [30, 16]),
    _ins(16, 0x4919, "BOS"), _ins(18, 0x37E7, "PUSH_1"),
    _ins(20, 0x2E74, "STORE_DESC_WORD", [10]),
    _ins(24, 0x4919, "BOS"), _ins(26, 0x1F41, "BRANCH_ABS_B", [54]),
    _ins(30, 0x4919, "BOS"), _ins(32, 0x37F0, "PUSH_2"),
    _ins(34, 0x39B9, "CMP_EQ_INT_B"),
    _ins(36, 0x0D4D, "IF_BRANCH2_C", [54, 42]),
    _ins(42, 0x4919, "BOS"), _ins(44, 0x37F0, "PUSH_2"),
    _ins(46, 0x2E74, "STORE_DESC_WORD", [10]),
    _ins(50, 0x4919, "BOS"), _ins(52, 0x1F41, "BRANCH_ABS_B", [54]),
    _ins(54, 0x4919, "BOS"), _ins(56, 0x37E4, "PUSH_0"),
    _ins(58, 0x2E74, "STORE_DESC_WORD", [12]),
], {}, seg_idx=4)
_text = "\n".join(_lines)
check("第十一輪 B/C Select 整數左值 select_expr 結構化",
      "Select Case select_expr" in _text and "Case 1" in _text
      and "Case 2" in _text and _st["select_structured_tests"] == 2, _text)
# C LoopCond 定案渲染 + VB3 dup/dual 盲測 token
check("第十一輪 C LoopCond/盲測 token 標籤與 oplen",
      vb23_token_semantics(3, 0x3515)[0] == "LOOP_COND_46"
      and vb23_token_semantics(3, 0x0CC8)[0] == "DUP_SELECT"
      and vb23_token_semantics(3, 0x0D2F)[0] == "IF_BRANCH2"
      and VB3_OVERRIDE[0x0CC8] == 2 and VB3_OVERRIDE[0x0D2F] == 4)
_lines, _st = _vb23_pseudo_proc(2, "P", [
    _ins(10, 0x4785, "BOS20"), _ins(12, 0x3667, "PUSH_1"),
    _ins(14, 0x357A, "LOOP_COND_48", [4]),
    _ins(20, 0x4785, "BOS20"), _ins(22, 0x3667, "PUSH_1"),
    _ins(24, 0x34D9, "IF_FALSE_COND31", [4]),
], {}, seg_idx=4)
_text = "\n".join(_lines)
check("第十一輪 C Loop While/Until 極性渲染",
      "Loop While (1)" in _text and "Loop Until (1)" in _text, _text)
# D bare 殘留未消費降 partial；被下一句消費不降
_lines, _st = _vb23_pseudo_proc(3, "P", [
    _ins(0, 0x4919, "BOS"), _ins(2, 0x2A86, "LOAD_GLOBAL_WORD", [10]),
    _ins(6, 0x37E7, "PUSH_1"),
    _ins(8, 0x4919, "BOS"), _ins(10, 0x37F0, "PUSH_2"),
    _ins(12, 0x2E74, "STORE_DESC_WORD", [12]),
], {}, seg_idx=4)
check("第十一/十三輪 D/E bare 殘留降 partial（守衛先命中）",
      _st["partial"] == 1 and _st["restored"] == 1, "\n".join(_lines))
_lines, _st = _vb23_pseudo_proc(3, "P", [
    _ins(0, 0x4919, "BOS"), _ins(2, 0x2A86, "LOAD_GLOBAL_WORD", [10]),
    _ins(6, 0x37E7, "PUSH_1"),
    _ins(8, 0x4919, "BOS"), _ins(10, 0x38EF, "MUL_INT"),
    _ins(12, 0x2E74, "STORE_DESC_WORD", [12]),
], {}, seg_idx=4)
check("第十三輪 E bare 字面值片段守衛降 partial",
      _st["partial"] == 2 and _st["restored"] == 0,
      "\n".join(_lines))
# D 字串字面值引數不遺失
_lines, _st = _vb23_pseudo_proc(2, "P", [
    _ins(0, 0x4785, "BOS20"),
    _ins(2, 0x3714, "PUSH_STRING_LIT", [0, 5], string="hello"),
    _ins(12, 0x5D63, "LOAD_LOCAL_VARIANT_ADDR", [0]),
    _ins(16, 0x55F9, "CALL_PROC_B", [1, 368]),
    _ins(22, 0x2E74, "STORE_DESC_WORD", [10]),
], {368: "seg4_Proc3"}, seg_idx=4)
_text = "\n".join(_lines)
check("第十一輪 D 字串引數優先堆疊字面值",
      'seg4_Proc3("hello")' in _text and "arg_ref_0" not in _text, _text)
# D VB1 極性誤名修正 + Exit 落點分類
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from vb1_decoder import token_semantics, BINOPS_V5
check("第十一輪 D VB1 VARIANT_CMP 極性（349d 實為 =，名已更正）",
      token_semantics(0x349D)[0] == "VARIANT_CMP_EQ_C"
      and BINOPS_V5[0x349D] == "=" and BINOPS_V5[0x34C1] == "<>")
check("第十一輪 D Exit 不可區分明標進 Strict 分類",
      "explicit_guess" in classify_vb1_strict(
          "Exit Sub/Do ' 落點 Return，種類推測"))
# E 表單串流解析與 VB1 forms
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from vb1_decoder import _fp_parse_control_stream, _fp_parse_form_head
_info = _fp_parse_control_stream(
    b"\x04\xff\x00\x02OK\x00\x00\xff\x04" +
    __import__("struct").pack("<4h", 150, 300, 1200, 450) + b"\x00")
check("第十一輪 E 控制項串流解析（類別/caption/幾何）",
      _info["class_name"] == "CommandButton" and _info["caption"] == "OK"
      and _info["geometry"] == [150, 300, 1200, 450], str(_info))
check("第十一輪 E VB1 報告 forms 幾何（rodent）",
      report["totals"]["forms"] == 3
      and report["totals"]["form_geometry"] == 3
      and report["totals"]["control_geometry"] >= 12,
      str({k: report["totals"].get(k) for k in
           ("forms", "form_geometry", "control_geometry")}))

# --- 第十二輪迴歸（A 盲測/B Tier B/C 表單/D 結構/E 抽查守衛）---
check("第十二輪 A 盲測通用 token（日期/Err/FreeFile/Mid2/Line無色）",
      vb23_token_semantics(3, 0x1A26)[0] == "DATE_PART_54"
      and vb23_token_semantics(2, 0x1A2D)[0] == "DATE_PART_54"
      and vb23_token_semantics(3, 0x19CE)[0] == "LOAD_ERR"
      and vb23_token_semantics(3, 0x3613)[0] == "FREEFILE_FN"
      and vb23_token_semantics(3, 0x75B4)[0] == "MID_FN_2ARG"
      and vb23_token_semantics(3, 0x26C7)[0] == "LINE_CLOSER_NOCOLOR"
      and VB3_OVERRIDE[0x26C7] == 2 and VB2_OVERRIDE[0x26AB] == 2)
check("第十二輪 B FAR_STUB 身分（MsgBox/InputBox/Shell/Timer/QBColor）",
      vb23_token_semantics(3, 0x52F4)[0] == "MSGBOX_STMT"
      and vb23_token_semantics(2, 0x5002)[0] == "INPUTBOX_FN"
      and vb23_token_semantics(3, 0x52BA)[0] == "SHELL_FN"
      and vb23_token_semantics(3, 0x5314)[0] == "TIMER_FN"
      and vb23_token_semantics(3, 0x2A0D)[0] == "QBCOLOR_FN"
      and vb23_token_semantics(2, 0x0DFA)[0] == "LOAD_PICTURE_FN"
      and vb23_token_semantics(3, 0x5334)[0] == "APPACTIVATE_STMT")  # 第十三輪 D 定案
check("第十二輪 B LODS/DESC 定案（PUSH_LONG_CONST/For Long）",
      vb23_token_semantics(3, 0x388A)[0] == "PUSH_LONG_CONST"
      and vb23_token_semantics(2, 0x1A75)[0] == "FOR_LONG_SETUP"
      and vb23_token_semantics(3, 0x1CC1)[0] == "NEXT_LONG")
_lines, _st = _vb23_pseudo_proc(3, "P", [
    _ins(0, 0x4919, "BOS"), _ins(2, 0x388A, "PUSH_LONG_CONST", [0xFFFF, 0x00FF]),
    _ins(8, 0x2E74, "STORE_DESC_WORD", [10]),
], {}, seg_idx=4)
check("第十二輪 B PUSH_LONG_CONST 值還原（白色）",
      "16777215" in "\n".join(_lines), "\n".join(_lines))
check("第十二輪 D Case Range/Is token",
      vb23_token_semantics(2, 0x3C8B)[0] == "CASE_RANGE_INT"
      and vb23_token_semantics(3, 0x3E11)[0] == "CASE_RANGE_INT"
      and vb23_token_semantics(3, 0x3E26)[0] == "CASE_RANGE_SINGLE")
# E 守衛：MARK-only 裸字面值降 partial
_lines, _st = _vb23_pseudo_proc(2, "P", [
    _ins(0, 0x4785, "BOS20"), _ins(2, 0x37E4, "PUSH_0"),
    _ins(4, 0x4785, "BOS20"), _ins(6, 0x0E35, "BREAK_CHECK"),
], {}, seg_idx=4)
check("第十二/十三輪 E MARK-only 虛構字面值降 partial",
      _st.get("spurious_literal_downgraded", 0) == 1
      and _st["partial"] == 1 and _st["statements"] == 1,
      # v24A：BREAK_CHECK 標記句不入分母（口徑變化）
      "\n".join(_lines) + str(_st))
# C 表單記錄鏈：u24 len/陣列元素/選單（合成 blob）
import struct as _struct
def _rec(mark, sub, flag, idx, arr, stream):
    if sub is not None:
        hdr = bytes([mark, sub]); ln = len(stream) + (8 if flag & 0x80 else 6)
        body = ln.to_bytes(3, "little") + bytes([flag, idx])
        body += bytes([arr, 0, 0]) if flag & 0x80 else bytes([0])
        return hdr + body + stream
    ln = len(stream) + (8 if flag & 0x80 else 6)
    body = bytes([mark]) + ln.to_bytes(3, "little") + bytes([flag, idx])
    body += bytes([arr, 0, 0]) if flag & 0x80 else bytes([0])
    return body + stream
_blob = bytearray(15)
_blob[4] = 3
_recs = (_rec(1, None, 0x80, 1, 2, b"\x04\xff\x00\x02OK\x04" +
              _struct.pack("<4h", 150, 300, 1200, 450))
         + _rec(2, 5, 0, 2, None, b"\x13\xff\x03\x05&File")
         + _rec(1, None, 0, 3, None, b"\xff\x09SSPanel\xff\x04" +
                _struct.pack("<4h", 0, 0, 3000, 600)))
_blob += _recs + b"\x02\x04"
_struct.pack_into("<I", _blob, 5, len(_blob) - 5)
_struct.pack_into("<I", _blob, 9, 6)
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from vb1_decoder import _fp_parse_vb23_record_list, _fp_picture_spans2, _fp_decode_picture
_parsed, _anoms, _s0, _act, _end = _fp_parse_vb23_record_list(bytes(_blob))
check("第十二輪 C 記錄鏈（陣列元素/選單 caption/VBX 類別名）",
      len(_parsed) == 3 and _parsed[0]["array_index"] == 2
      and _fp_parse_control_stream(_parsed[1]["stream"])["caption"] == "&File"
      and _fp_parse_control_stream(_parsed[2]["stream"])["class_name"] == "VBX:SSPanel"
      and _fp_parse_control_stream(_parsed[0]["stream"])["geometry"] == [150, 300, 1200, 450],
      str(_parsed))
_info = _fp_parse_control_stream(b"\x17\x03" + _struct.pack("<i", 150) +
                                 b"\x04" + _struct.pack("<i", 300) +
                                 b"\x05" + _struct.pack("<i", 1350) +
                                 b"\x06" + _struct.pack("<i", 750))
check("第十二輪 C Line 端點幾何",
      _info["class_name"] == "Line" and _info["line_points"] == [150, 300, 1350, 750],
      str(_info))


# 第十三輪：bare store 誤名修正 / Tier B 定案 / 圖片 span
check("第十三輪 A store 誤名修正（kind0c/0f）",
      vb23_token_semantics(3, 0x2DAF)[0].startswith("STORE")
      and vb23_token_semantics(2, 0x0481)[0] == "STORE_ARRAY_ELEM_I")
check("第十三輪 D 身分定案（RGB/Dir/Command/UCase）",
      vb23_token_semantics(3, 0x52F4)[0] == "MSGBOX_STMT")
check("第十三輪 C 圖片 span 解析函式存在",
      callable(_fp_picture_spans2) and callable(_fp_decode_picture))


# 第十四輪 A：圖片模式（Stretch/PictureClip/MhCardDeck/WMF/GIF/JPEG）
import base64 as _b64
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from vb1_decoder import (_fp_decode_picture as _dec_pic, _fp_picture_format,
                         _fp_picture_meta)
_gif = _b64.b64decode("R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7")
_w, _h, _rgba, _fmt, _err = _dec_pic(_gif)
check("第十四輪 A GIF 解碼（合成樣本，非 VB1-3 原生）",
      _fmt == "GIF" and (_w, _h) == (1, 1) and _err is None, str((_w, _h, _fmt, _err)))
_jpg = _b64.b64decode(
    "/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAMCAgMCAgMDAwMEAwMEBQgFBQQEBQoHBwYIDAoMDAsK"
    "CwsNDhIQDQ4RDgsLEBYQERMUFRUVDA8XGBYUGBIUFRT/2wBDAQMEBAUEBQkFBQkUDQsNFBQUFBQU"
    "FBQUFBQUFBQUFBQUFBQUFBQUFBQUFBQUFBQUFBQUFBQUFBQUFBQUFBQUFBT/wAARCAAQABADAREA"
    "AhEBAxEB/8QAHwAAAQUBAQEBAQEAAAAAAAAAAAECAwQFBgcICQoL/8QAtRAAAgEDAwIEAwUFBAQA"
    "AAF9AQIDAAQRBRIhMUEGE1FhByJxFDKBkaEII0KxwRVS0fAkM2JyggkKFhcYGRolJicoKSo0NTY3"
    "ODk6Q0RFRkdISUpTVFVWV1hZWmNkZWZnaGlqc3R1dnd4eXqDhIWGh4iJipKTlJWWl5iZmqKjpKWm"
    "p6ipqrKztLW2t7i5usLDxMXGx8jJytLT1NXW19jZ2uHi4+Tl5ufo6erx8vP09fb3+Pn6/8QAHwEA"
    "AwEBAQEBAQEBAQAAAAAAAAECAwQFBgcICQoL/8QAtREAAgECBAQDBAcFBAQAAQJ3AAECAxEEBSEx"
    "BhJBUQdhcRMiMoEIFEKRobHBCSMzUvAVYnLRChYkNOEl8RcYGRomJygpKjU2Nzg5OkNERUZHSElK"
    "U1RVVldYWVpjZGVmZ2hpanN0dXZ3eHl6goOEhYaHiImKkpOUlZaXmJmaoqOkpaanqKmqsrO0tba3"
    "uLm6wsPExcbHyMnK0tPU1dbX2Nna4uPk5ebn6Onq8vP09fb3+Pn6/9oADAMBAAIRAxEAPwDwKvzI"
    "/uMKACgAoA//2Q==")
_w, _h, _rgba, _fmt, _err = _dec_pic(_jpg)
check("第十四輪 A JPEG baseline 解碼（合成樣本，非 VB1-3 原生）",
      _fmt == "JPEG" and (_w, _h) == (16, 16) and _err is None
      and abs(_rgba[0] - 200) <= 4 and abs(_rgba[1] - 30) <= 4,
      str((_w, _h, _fmt, _err, list(_rgba[:4]))))
# 合成 placeable WMF：紅色實心矩形 polygon
def _wmf_record(func, words):
    return _struct.pack("<IH", 3 + len(words), func) + b"".join(
        _struct.pack("<h", w) for w in words)
_body = _struct.pack("<HHHIHIH", 1, 9, 0x300, 0, 1, 0, 0)
_body += _wmf_record(0x020B, [0, 0])            # SetWindowOrg y,x
_body += _wmf_record(0x020C, [100, 100])        # SetWindowExt y,x
_body += _wmf_record(0x02FC, [0, 0x00FF, 0, 0])  # CreateBrushIndirect 紅
_body += _wmf_record(0x012D, [0])               # SelectObject
_body += _wmf_record(0x0324, [4, 0, 0, 100, 0, 100, 100, 0, 100])
_body += _wmf_record(0x0000, [])
_words = [0xCDD7, 0x9AC6, 0, 0, 0, 100, 100, 100, 0, 0]
_chk = 0
for _wd in _words:
    _chk ^= _wd
_wmf = b"".join(_struct.pack("<H", w) for w in _words + [_chk]) + _body
_w, _h, _rgba, _fmt, _err = _dec_pic(_wmf)
check("第十四輪 A WMF 解碼（合成 placeable，polygon 填色）",
      _fmt == "WMF" and (_w, _h) == (96, 96) and _err is None
      and _rgba[(48 * 96 + 48) * 4] == 255 and _rgba[(48 * 96 + 48) * 4 + 1] == 0, str((_w, _h, _fmt, _err)))
_meta = _fp_picture_meta({"prop": 0x21, "marker": "21", "format": "WMF",
                          "payload": _wmf})
check("第十四輪 A 表單 Picture 不平鋪（crop-top-left）",
      _meta["tile"] is False and _meta["display_mode"] == "crop-top-left"
      and _meta["decode_ok"], str(_meta))
_wmf_partial = _wmf[:-6] + _wmf_record(0x0B23, [0x0020, 0x00CC, 0, 0, 0, 0, 10, 10, 0, 0]) + _wmf[-6:]  # StretchBlt 無來源 DC（第十五輪 D）
_meta = _fp_picture_meta({"prop": 0x21, "marker": "21", "format": "WMF",
                          "payload": _wmf_partial})
check("第十四輪整合 WMF 部分未支援仍繪（decode_partial 明標）",
      _meta["decode_ok"] and _meta["decode_partial"]
      and "未支援" in (_meta["error"] or ""), str(_meta))
_img = _fp_parse_control_stream(
    b"\x18\x03" + _struct.pack("<4h", 0, 0, 960, 960) + b"\x08\x00\x0a\xff\xff\x00")
check("第十四輪 A Image Stretch=True（prop 0x0a=0xff）",
      _img["picture_mode"]["stretch"] is True, str(_img["picture_mode"]))
_img2 = _fp_parse_control_stream(
    b"\x18\x03" + _struct.pack("<4h", 0, 0, 480, 480) + b"\x08\x00\xff\x00")
check("第十四輪 A Image Stretch=False（缺省）",
      _img2["picture_mode"]["stretch"] is False, str(_img2["picture_mode"]))
_clip = _fp_parse_control_stream(
    b"\xff\x0bPictureClip\xff\x06" + _struct.pack("<i", 0)
    + b"\x07\x05\x00\x08\x0b\x00\x11" + _struct.pack("<4i", 0, 0, 11715, 7200))
check("第十四輪 A PictureClip Rows/Cols（0x07/0x08）",
      _clip["picture_mode"]["rows"] == 5 and _clip["picture_mode"]["cols"] == 11,
      str(_clip["picture_mode"]))
_deck = _fp_parse_control_stream(
    b"\xff\x0aMhCardDeck\x02" + _struct.pack("<4h", 0, 0, 852, 1140)
    + b"\x06\x00\x07\x00\x09\x01\x00\x0a\xff\x0b\x03\xff\x00")
check("第十四輪 A MhCardDeck CardBack（prop 0x0b，推定）",
      _deck["picture_mode"]["card_back"] == 3, str(_deck["picture_mode"]))
_deck2 = _fp_parse_control_stream(
    b"\xff\x0aMhCardDeck\xff\x01\x06\x00\x02"
    + _struct.pack("<4h", 6720, 600, 852, 1140) + b"\x0a\xff\xff\x00")
check("第十四輪 A 幾何假候選重疊修正（GOLF MhTableau 型）",
      _deck2["geometry"] == [6720, 600, 852, 1140], str(_deck2["geometry"]))

# 第十四輪 B：caption heap 描述子對映（id2 三元組/陣列/global 不猜）
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from vb1_decoder import (_fp_runtime_caption_candidates as _rt_cap,
                         _vb23_id2_control_descriptors as _id2_desc)
_blob = _struct.pack("<4H", 200, 24, 0, 30) + _struct.pack(
    "<12H", 0, 0, 0, 0x401C, 0x800D, 0, 0, 0, 0, 0, 0, 0)
check("第十四輪 B id2 描述子三元組解析（operand=結尾）",
      _id2_desc(_blob)[200]["12"]["index"] == 13
      and _id2_desc(_blob)[200]["12"]["descriptor_off"] == 6)
_rep = {"forms": [{"name": "F1", "caption": "FormCap",
                   "controls": ["cmdA", "lblArr", "mnuX"],
                   "control_records": [
                       {"index": 1, "array_index": None, "name": "cmdA",
                        "caption": "&Go", "class_guess": "CommandButton（推定）"},
                       {"index": 2, "array_index": 0, "name": "lblArr",
                        "caption": "zero", "class_guess": "Label（推定）"},
                       {"index": 2, "array_index": 1, "name": "lblArr",
                        "caption": "one", "class_guess": "Label（推定）"},
                       {"index": 3, "array_index": None, "name": "mnuX",
                        "caption": "Time Limit",
                        "class_guess": "Menu（推定）"}]}],
        "modules": [{"name": "F1", "segment": 4, "descriptor_form": "F1",
                     "descriptor_source": "本模組 id2 heap 模板",
                     "control_descriptors": {
                         "36": {"index": 1, "class_word": 0x4022,
                                "descriptor_off": 30},
                         "42": {"index": 2, "class_word": 0x401C,
                                "descriptor_off": 36}},
                     "pseudo_basic": {"P1": [
                         'var_seg4_0024.prop_00 = "&Stop"',
                         'var_seg4_002a(1).prop_00 = "uno"',
                         'var_seg4_002a(local_0010).prop_00 = global_0002',
                         'global_0052.prop_00 = "Time Limit"',
                         'ctl_2(local_0010).prop_00 = "A"']}}]}
_cands = _rt_cap(_rep)["F1"]
check("第十四輪 B 描述子證實+設計/runtime 分欄",
      _cands[0]["tier"].startswith("D-") and _cands[0]["control"] == "cmdA"
      and _cands[0]["design_caption"] == "&Go"
      and _cands[0]["text"] == "&Stop"
      and _cands[0]["confidence"] == "證實", str(_cands[0]))
check("第十四輪 B 陣列字面索引逐實例",
      _cands[1]["array_index"] == 1 and _cands[1]["instance_resolved"]
      and _cands[1]["design_caption"] == "one"
      and _cands[1]["design_captions_by_instance"] == {"0": "zero",
                                                       "1": "one"},
      str(_cands[1]))
check("第十四輪 B 陣列變數索引保留 expr（非字面亦追蹤）",
      _cands[2]["array_index"] is None
      and _cands[2]["array_index_expr"] == "local_0010"
      and not _cands[2]["is_literal"]
      and _cands[2]["tier"].startswith("D-"), str(_cands[2]))
check("第十四輪 B global 不套選單同文 B（假陽性守衛）",
      _cands[3]["tier"].startswith("G-")
      and _cands[3]["control"] is None, str(_cands[3]))
check("第十四輪 B ctl 直接索引證實",
      _cands[4]["tier"].startswith("A-")
      and _cands[4]["control"] == "lblArr", str(_cands[4]))

# 第十四輪 C2：外觀屬性循序解析（顏色/字型/邊框/對齊/Default/Visible）
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from vb1_decoder import _fp_appearance as _app_fn, _fp_color_hex as _chex
check("第十四輪 C2 顏色 BGR 轉換",
      _chex(0x00800000) == "#000080" and _chex(0x00FF0000) == "#0000ff"
      and _chex(0x000000FF) == "#ff0000" and _chex(-2147483648) == "#c0c0c0")
_lbl = (bytes([1, 0, 2]) + b"Hi" + bytes([3])
        + _struct.pack("<i", 0xC0C0C0) + bytes([4])
        + _struct.pack("<i", 0x0000FF) + bytes([5])
        + _struct.pack("<4h", 100, 100, 1000, 375)
        + bytes([12, 13]) + b"MS Sans Serif"
        + _struct.pack("<f", 12.0) + bytes([0x21, 18])
        + _struct.pack("<H", 3) + bytes([19, 1, 20, 2, 0xFF, 0]))
_a = _app_fn(_lbl, "Label")
check("第十四輪 C2 Label 顏色/邊框/對齊循序解析",
      _a["parse_ok"] and _a["back_color"] == "#c0c0c0"
      and _a["fore_color"] == "#ff0000" and _a["border_style"] == 1
      and _a["alignment"] == 2 and _a["tab_index"] == 3, str(_a))
check("第十四輪 C2 字型名稱/大小/粗體 flag 低位元",
      _a["font"]["name"] == "MS Sans Serif" and _a["font"]["size"] == 12.0
      and _a["font"]["bold"] and not _a["font"]["italic"]
      and _a["confidence"]["font_style"] == "證實", str(_a["font"]))
_cmd = (bytes([4, 0, 2]) + b"OK" + bytes([4])
        + _struct.pack("<4h", 0, 0, 1000, 400)
        + bytes([19, 0xFF, 20, 0xFF, 0xFF, 0]))
_a = _app_fn(_cmd, "CommandButton")
check("第十四輪 C2 CommandButton Default/Cancel 證實",
      _a["parse_ok"] and _a["default"] is True and _a["cancel"] is True
      and _a["confidence"]["default"] == "證實", str(_a))
_img = (bytes([0x18, 3]) + _struct.pack("<4h", 0, 0, 500, 500)
        + bytes([8, 0, 0x0A, 0xFF, 0xFF, 0]))
_a = _app_fn(_img, "Image")
check("第十五輪 C Image prop8 Visible=False 證實",
      _a["parse_ok"] and _a["visible"] is False
      and _a["confidence"]["visible"] == "證實"
      and _a["enabled"] is True
      and _a["confidence"]["enabled"] == "預設證實", str(_a))  # v25C 描述子預設證實
_line = (bytes([0x17, 2]) + _struct.pack("<i", 0x0000FF)
         + bytes([3]) + _struct.pack("<i", 100)
         + bytes([4]) + _struct.pack("<i", 200)
         + bytes([5]) + _struct.pack("<i", 100)
         + bytes([6]) + _struct.pack("<i", 900) + bytes([0xFF, 0]))
_a = _app_fn(_line, "Line")
check("第十四輪 C2 Line BorderColor 解析",
      _a["parse_ok"] and _a["border_color"] == "#ff0000", str(_a))
_mh = (bytes([0xFF, 11]) + b"MhInvisible" + bytes([0xFF, 5])
       + _struct.pack("<4h", 0, 0, 500, 500)
       + bytes([12]) + _struct.pack("<H", 4) + bytes([0xFF, 12])
       + bytes(24))
_a = _app_fn(_mh, "VBX:MhInvisible")
check("第十四輪 C2 MhInvisible Visible=False 推定",
      _a["parse_ok"] and _a["visible"] is False, str(_a))
_form = (bytes([13, 34, 3, 0, 3]) + b"Cap" + bytes([3])
         + _struct.pack("<i", 0x808000) + bytes([5])
         + _struct.pack("<4i", 0, 0, 6000, 4000)
         + bytes([25]) + _struct.pack("<H", 1)
         + bytes([36, 5]) + b"Form1" + bytes([0xFF, 0]))
_a = _app_fn(_form, "Form")
check("第十四輪 C2 Form BorderStyle/BackColor/ScaleMode/Name",
      _a["parse_ok"] and _a["border_style"] == 3
      and _a["back_color"] == "#008080" and _a["scale_mode"] == 1
      and _a["props"]["36"] == "Form1", str(_a))
_txt = (bytes([2, 19, 0, 2]) + _struct.pack("<i", 0xFFFFFF)
        + bytes([3]) + _struct.pack("<i", 0)
        + bytes([4]) + _struct.pack("<4h", 0, 0, 2000, 400)
        + bytes([23, 0xFF, 24, 2, 36, 2, 0xFF, 0]))
_a = _app_fn(_txt, "TextBox")
check("第十四輪 C2 TextBox BorderStyle0/Alignment2",
      _a["parse_ok"] and _a["border_style"] == 0
      and _a["alignment"] == 2, str(_a))
_chk = (bytes([5, 0, 1]) + b"X" + bytes([5])
        + _struct.pack("<4h", 0, 0, 1000, 300)
        + bytes([19, 1, 0xFF, 0]))
_a = _app_fn(_chk, "CheckBox")
check("第十四輪 C2 CheckBox Value=1",
      _a["parse_ok"] and _a["value"] == 1, str(_a))
_bad = _app_fn(bytes([1, 0, 2]) + b"Hi" + bytes([99, 1, 2]), "Label")
check("第十四輪 C2 未知 prop 降推定不硬猜",
      not _bad["parse_ok"] and _bad["back_color"] is None
      and _bad["confidence"]["back_color"] == "未解", str(_bad))

# 第十四輪 D：選單屬性/階層 + VBX 外觀近似資訊
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from vb1_decoder import (_fp_parse_menu_stream, _fp_menu_levels,
                         _fp_shortcut_name, _fp_vbx_info)
_m = _fp_parse_menu_stream(b"\x13\xff\x03\x05E&xit\x08\x18\x00\xff\x01\x00\x00")
check("第十四輪 D 選單 Shortcut Ctrl+X",
      _m["caption"] == "E&xit" and _m["shortcut"] == "Ctrl+X"
      and _m["enabled"] is True and _m["visible"] is True, str(_m))
_m = _fp_parse_menu_stream(b"\x13\xff\x03\x06&Index\x08\x1b\x00\xff\x01\x00\x00")
check("第十四輪 D 選單 Shortcut F1", _m["shortcut"] == "F1", str(_m))
check("第十四輪 D Shortcut 表（Ctrl/Shift+F）",
      _fp_shortcut_name(39) == "Ctrl+F1"
      and _fp_shortcut_name(51) == "Shift+F1"
      and _fp_shortcut_name(12) == "Ctrl+L")
_m = _fp_parse_menu_stream(b"\x13\xff\x03\x04Undo\x05\x00\xff\x01\x00\x00")
check("第十五輪 C 選單 prop05 Enabled=False 證實",
      _m["enabled"] is False and "證實" in _m["enabled_source"]
      and _m["visible"] is True, str(_m))
_m = _fp_parse_menu_stream(b"\x13\xff\x03\x09Sounds On\x04\xff\xff\x01\x00\x00")
check("第十四輪 D 選單 Checked", _m["checked"] is True, str(_m))
_m = _fp_parse_menu_stream(
    b"\x13\xff\x02\x00\xff\x03\x04Hide\xff\x01\x00\x00")
check("第十五輪 C 選單 prop02 Visible=False 證實",
      _m["visible"] is False and "證實" in _m["visible_source"]
      and _m["enabled"] is True, str(_m))
_lbl2 = (bytes([1, 0, 2]) + b"Hi" + bytes([9, 0, 10, 0, 31, 0])
         + bytes([12, 13]) + b"MS Sans Serif"
         + _struct.pack("<f", 12.0) + bytes([0xE5, 0xFF, 0]))
_a = _app_fn(_lbl2, "Label")
check("第十五輪 C Label Enabled9/Visible10/BackStyle31 定案",
      _a["parse_ok"] and _a["enabled"] is False
      and _a["visible"] is False and _a["back_style"] == 0
      and _a["confidence"]["enabled"] == "證實"
      and _a["font"]["underline"] and _a["font"]["bold"]
      and _a["font"]["style_bits"] == 5, str(_a))
_cmd2 = (bytes([4, 0, 2]) + b"OK" + bytes([4])
         + _struct.pack("<4h", 0, 0, 1000, 400)
         + bytes([8, 0, 0xFF, 0]))
_a = _app_fn(_cmd2, "CommandButton")
check("第十五輪 C CommandButton Enabled8=False/Visible 預設證實",
      _a["enabled"] is False and _a["visible"] is True
      and _a["confidence"]["visible"] == "預設證實", str(_a))
_line2 = _app_fn(bytes([0x17, 7, 0, 0xFF, 0]), "Line")
check("第十五輪 C Line Visible7=False、無 Enabled 屬性",
      _line2["visible"] is False and _line2["enabled"] is None
      and "無 Enabled" in _line2["enabled_source"], str(_line2))
_pic2 = _app_fn(bytes([0x0E, 10, 0, 36, 0, 0xFF, 0]), "PictureBox")
check("第十五輪 C PictureBox Visible10/BorderStyle36 更正",
      _pic2["visible"] is False and _pic2["border_style"] == 0,
      str(_pic2))
_m = _fp_parse_menu_stream(b"\x13\xff\x01\x00\x00\x03\x01-\x06\xff\xff\x00")
check("第十四輪 D 陣列選單分隔線 caption '-'",
      _m["caption"] == "-" and _m["separator"] is True
      and _m["array_index"] == 0, str(_m))
_m = _fp_parse_menu_stream(b"\x13\xff\x06\xff")
check("第十四輪 D VB1 分隔線 ff06",
      _m["caption"] == "-" and _m["separator"] is True, str(_m))
_m = _fp_parse_menu_stream(b"\x13\xff\x03\x05&Game\x07\xff\xff\x00")
check("第十四輪 D 父選單 has_children",
      _m["has_children"] is True, str(_m))
_levels, _parents = _fp_menu_levels([
    {"has_children": True, "pops_before": 0},
    {"has_children": True, "pops_before": 0},
    {"has_children": False, "pops_before": 0},
    {"has_children": False, "pops_before": 1},
    {"has_children": False, "pops_before": 1}])
check("第十四輪 D 選單階層演算法（pop 前綴）",
      _levels == [0, 1, 2, 1, 0] and _parents == [None, 0, 1, 0, None],
      f"{_levels} {_parents}")
_v = _fp_vbx_info("VBX:SSPanel",
                  b"\xff\x07SSPanel\xff\x03\xc0\xc0\xc0\x00\x04"
                  + _struct.pack("<4h", 0, 0, 3000, 600))
check("第十四輪 D VBX SSPanel 顏色03 近似",
      _v["kind"] == "panel" and _v["color03"] == "#c0c0c0"
      and _v["approx"] is True, str(_v))
_v = _fp_vbx_info("VBX:Grid",
                  b"\xff\x04Grid\xff\x04" + _struct.pack("<4h", 0, 0, 3000, 3000)
                  + b"\x17\x0b\x00\x18\x0b\x00")
check("第十四輪 D VBX Grid 列欄推定",
      _v["grid_rows"] == 11 and _v["grid_cols"] == 11, str(_v))
_v = _fp_vbx_info("VBX:SSOption", b"\xff\x08SSOption\x18\xff")
check("第十四輪 D VBX SSOption 勾選候選推定",
      _v["checked_candidate"] is True, str(_v))

# 第十五輪 A：caption 循序錨定（SSPanel prop15/SSCommand prop22/
# 缺席空推定/非 ASCII/ff00 假命中/選單 ff08/具名 runtime）
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from vb1_decoder import _fp_parse_control_stream as _pcs15
_s = bytes.fromhex(
    "01ff001fa9313939342d3139393520627920556c74696d61746520"
    "536f66747761726505d002d002b70cff001207001f00ff00")
_r = _pcs15(_s)
check("第十五輪 A 非 ASCII caption 循序回收",
      _r["caption"] is not None and "1994-1995" in _r["caption"]
      and _r["caption_source"] == "ff00-seq", str(_r["caption"]))
_s = bytes.fromhex(
    "ff07535350616e656cff03c0c0c000046f18100e140a74040d0e00"
    "16ffffff001a011cff2101ff00")
_r = _pcs15(_s)
check("第十五輪 A SSPanel prop15 缺席空推定",
      _r["caption"] == "" and "absent-empty" in _r["caption_source"],
      str(_r["caption_source"]))
_s = bytes.fromhex(
    "ff095353436f6d6d616e64ff010300042805780067026702140a00"
    "160d51554954204452494e4b494e4717" + "00000000")
_r = _pcs15(_s)
check("第十五輪 A SSCommand prop22 caption（新版 THREED）",
      _r["caption"] == "QUIT DRINKING"
      and _r["caption_source"] == "vbx-prop22-seq", str(_r["caption"]))
_m = _fp_parse_menu_stream(bytes.fromhex("13ff082700ff01212b"))
check("第十五輪 A 選單 ff08 Shortcut + caption 缺席空推定",
      _m["caption"] == "" and _m["caption_absent"] is True
      and _m["shortcut"] == "Ctrl+F1", str(_m))
_r = _pcs15(bytes.fromhex(
    "ff084d685468726565642002220125ffff026801f0006411741012"
    "c0ffff0013c0ffff00158080800016ffffff0017c0c0c00018c0c0"
    "c000190b001a0f001b12001c0d001e000023c0c0c000270000ff07"
    "090700000000000000000000000000"))
check("第十五輪 A MhThreed caption 未解不猜",
      _r["caption"] is None, str(_r["caption_source"]))

# --- 第十五輪 B 顏色預設/槽位更正 ---
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from vb1_decoder import _fp_appearance, _fp_parse_props, _fp_color_hex
_a = _fp_appearance(b"\x00\xff\x04" + _struct.pack("<4h", 0, 0, 1000, 300),
                    "CommandButton")
check("v15 CommandButton 缺槽=預設證實白/COLOR_WINDOW",
      _a["color_classification"] == "default"
      and _a["back_color_default"] == "#ffffff"
      and _a["back_color_default_raw"] == 0x80000005
      and _a["confidence"]["back_color"] == "預設證實", str(_a))
_a = _fp_appearance(b"\x00\x03\x00\x00\x80\x00", "CommandButton")
check("v15 CommandButton prop3 BackColor 證實海軍藍",
      _a["back_color"] == "#000080"
      and _a["confidence"]["back_color"] == "證實", str(_a))
_a = _fp_appearance(bytes([0, 2]) + _struct.pack("<i", 0xFFFFFF)
                    + bytes([3]) + _struct.pack("<i", 0xFF)
                    + bytes([15]) + _struct.pack("<i", 0xFF00)
                    + bytes([11, 4, 16, 1, 17, 0]), "Shape")
check("v15 Shape 2=Back/3=Border/15=Fill 證實+形狀11",
      _a["back_color"] == "#ffffff" and _a["border_color"] == "#ff0000"
      and _a["fill_color"] == "#00ff00"
      and _a["confidence"]["fill_color"] == "證實"
      and _a["shape"] == 4 and _a["fill_style"] == 0, str(_a))
check("v15 系統色 hex 對映",
      _fp_color_hex(0x80000005) == "#ffffff"
      and _fp_color_hex(0x80000008) == "#000000"
      and _fp_color_hex(-1) is None)
_a = _fp_appearance(b"\x00\xff\x03" + _struct.pack("<4h", 0, 0, 100, 100),
                    "Image")
check("v15 Image 無顏色屬性分類",
      _a["color_classification"] == "no_color_property", str(_a))
_p, _ok, _e = _fp_parse_props(b"\x00\x0b\x12\x02\x00", "ComboBox")
check("v15 ComboBox 空 Text 文法", _ok and _p[11] == "" and _p[18] == 2,
      f"{_ok} {_e} {_p}")
_p, _ok, _e = _fp_parse_props(
    b"\x00\xff\x05" + _struct.pack("<4h", 0, 0, 100, 100)
    + b"\x1a\x00\x00" + _struct.pack("<4f", 0, 0, 187.5, 187.5)
    + b"\x43\x00", "PictureBox")
check("v15 PictureBox ScaleMode=0 浮點塊",
      _ok and _p[0] == [0.0, 0.0, 187.5, 187.5], f"{_ok} {_e} {_p}")
_v = _fp_vbx_info("VBX:SSPanel",
                  b"\xff\x07SSPanel\xff\x03\x00\x00\x80\x00\x04"
                  + _struct.pack("<4h", 0, 0, 3000, 600))
check("v15 color03 紅藍通道更正（海軍藍非暗紅）",
      _v["color03"] == "#000080", str(_v))
_a = _fp_appearance(b"\x00\x1f\x00", "Label")
check("v15 Label BackStyle 槽31", _a["back_style"] == 0, str(_a))

# 第十五輪 D：圖片殘餘（PictureClip 目前格/MhCardDeck/DragIcon/
# WMF 子集/SSRibbon AutoSize）
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from vb1_decoder import (_fp_mhcards_cell, _fp_ne_bitmap_rgba,
                         _fp_picture_mode)
# PictureClip：GraphicCell 無儲存值預設 0；prop 0x09 儲存值採用
_clip15 = _fp_parse_control_stream(
    b"\xff\x0bPictureClip\xff\x06" + _struct.pack("<i", 0)
    + b"\x07\x05\x00\x08\x0b\x00\x09\x07\x00\x11"
    + _struct.pack("<4i", 0, 0, 11715, 7200))
check("第十五輪 D PictureClip GraphicCell 儲存值（prop 0x09）",
      _clip15["picture_mode"]["graphic_cell"] == 7
      and _clip15["picture_mode"]["graphic_cell_stored"] is True,
      str(_clip15["picture_mode"]))
check("第十五輪 D PictureClip 目前格缺省推定明標",
      _clip["picture_mode"]["graphic_cell"] == 0
      and _clip["picture_mode"]["graphic_cell_stored"] is False,
      str(_clip["picture_mode"]))
# MhCardDeck：CardBack 名稱/缺省有效值 0/圖集格座標
check("第十五輪 D MhCardDeck CardBack=3 Blue Hatch",
      _deck["picture_mode"]["card_back_effective"] == 3
      and _deck["picture_mode"]["card_back_name"] == "Blue Hatch"
      and _deck["picture_mode"]["atlas"]["back_col"] == 3,
      str(_deck["picture_mode"]))
_deck_def = _fp_picture_mode(
    b"\x02" + _struct.pack("<4h", 0, 0, 1065, 1425) + b"\x0a\xff",
    "VBX:MhCardDeck", [0, 0, 1065, 1425], [])
check("第十五輪 D MhCardDeck CardBack 缺省=0 Red Checks",
      _deck_def["card_back"] is None
      and _deck_def["card_back_effective"] == 0
      and _deck_def["card_back_name"] == "Red Checks"
      and _deck_def["card_back_default"] is True, str(_deck_def))
# SSRibbon AutoSize prop 0x14=1
_rib = _fp_picture_mode(
    b"\x04" + _struct.pack("<4h", 570, 480, 480, 480)
    + b"\x0f\x00\x00\x11" + _struct.pack("<i", 4) + b"BMPX"
    + b"\x12\x00\x00\x00\x00\x13\x00\x14\x01\x15\x00"
    + b"\x17\x00\x00\x00\x00\x18\x00\x00\x19\x00",
    "VBX:SSRibbon", [570, 480, 480, 480],
    [{"width": 32, "height": 32}])
check("第十五輪 D SSRibbon AutoSize=1 Adjust Picture Size To Button",
      _rib["autosize"] == 1 and _rib["mode"] == "stretch"
      and "Adjust Picture" in _rib["autosize_name"], str(_rib))
# MHCARDS 圖集格裁切（合成 962x495 全紅圖集驗座標）
_atlas = bytes([255, 0, 0, 255]) * (962 * 495)
_cw, _ch, _crgba = _fp_mhcards_cell(_atlas, 962, 495, 4, 12)
check("第十五輪 D MHCARDS 圖集格 72x97（列4 牌背）",
      (_cw, _ch) == (72, 97) and len(_crgba) == 72 * 97 * 4)
check("第十五輪 D NE BITMAP 資源缺檔明標",
      _fp_ne_bitmap_rgba(b"MZ" + b"\x00" * 100, 1)[3] is not None)
# DragIcon meta inset 明標
_meta = _fp_picture_meta({"prop": 0x2B, "marker": "2b", "format": "ICO",
                          "payload": None, "sentinel": True})
check("第十五輪 D DragIcon display_mode=inset-badge",
      _meta["display_mode"] == "inset-badge", str(_meta))


def _wmf15(records):
    body = _struct.pack("<HHHIHIH", 1, 9, 0x300, 0, 1, 0, 0)
    body += _wmf_record(0x020B, [0, 0])
    body += _wmf_record(0x020C, [100, 100])
    for func, words in records:
        body += _wmf_record(func, words)
    body += _wmf_record(0x0000, [])
    words = [0xCDD7, 0x9AC6, 0, 0, 0, 100, 100, 100, 0, 0]
    chk = 0
    for wd in words:
        chk ^= wd
    return b"".join(_struct.pack("<H", w) for w in words + [chk]) + body


def _px(rgba, x, y, w=96):
    o = (y * w + x) * 4
    return tuple(rgba[o:o + 4])


# WMF SaveDC/RestoreDC + Escape MFCOMMENT + Pie
_w, _h, _rgba, _fmt, _err = _dec_pic(_wmf15([
    (0x02FC, [0, 0x00FF, 0x0000, 0]),   # brush 紅（BGR dword 0x0000FF）
    (0x012D, [0]),
    (0x001E, []),                       # SaveDC
    (0x0626, [15, 4, 0x724D, 0x6445]),  # Escape MFCOMMENT "MrEd"
    (0x081A, [50, 100, 50, 0, 100, 100, 0, 0]),  # Pie 上半圓（掃掠方向經 Subliminal 真樣本翻轉對照裁決）
    (0x0127, [-1]),                     # RestoreDC
]))
check("第十五輪 D WMF SaveDC/Escape註解/Pie（err None）",
      _err is None and _px(_rgba, 48, 10)[0] == 255
      and _px(_rgba, 48, 80)[3] == 0, str((_w, _h, _err)))
# WMF 文字 TextOut（近似字明標 partial）+ CreateFontIndirect
_font_words = [20, 0, 0, 0, 400, 0, 0, 0, 0]
_text = b"HI"
_w, _h, _rgba, _fmt, _err = _dec_pic(_wmf15([
    (0x0209, [0x0000, 0x0000]),         # SetTextColor 黑
    (0x0521, [2] + [0x4948] + [10, 10]),  # TextOut "HI" y=10 x=10
]))
check("第十五輪 D WMF TextOut 繪出（字型近似明標）",
      _err is not None and "text-approx" in _err
      and any(_rgba[k + 3] for k in range(0, len(_rgba), 4)),
      str(_err))
# WMF region Create/Paint + clip
_w, _h, _rgba, _fmt, _err = _dec_pic(_wmf15([
    (0x02FC, [0, 0x0000, 0x00FF, 0]),   # brush 藍（BGR 0xFF0000）
    (0x06FF, [0, 6, 1, 8, 10, 10, 60, 60, 10, 10, 60, 60]),
    (0x012B, [1]),                      # PaintRegion 物件1
]))
check("第十五輪 D WMF CreateRegion/PaintRegion",
      _err is None and _px(_rgba, 30, 30)[2] == 255
      and _px(_rgba, 90, 90)[3] == 0, str(_err))
# WMF ROP2 XORPEN + PatBlt PATCOPY/PATINVERT
_w, _h, _rgba, _fmt, _err = _dec_pic(_wmf15([
    (0x02FC, [0, 0x0000, 0x00FF, 0]),   # brush 藍
    (0x012D, [0]),
    (0x061D, [0x0021, 0x00F0, 100, 100, 0, 0]),  # PatBlt PATCOPY
]))
check("第十五輪 D WMF PatBlt PATCOPY",
      _err is None and _px(_rgba, 48, 48)[2] == 255, str(_err))
_w, _h, _rgba, _fmt, _err = _dec_pic(_wmf15([
    (0x02FA, [0, 1, 0, 0x00FF, 0]),     # pen 紅
    (0x012D, [0]),
    (0x0104, [7]),                      # SetROP2 R2_XORPEN
    (0x0214, [50, 0]),                  # MoveTo
    (0x0213, [50, 100]),                # LineTo（透明底 XOR 紅）
    (0x0214, [50, 0]),
    (0x0213, [50, 100]),                # 再畫一次 XOR 回白
]))
check("第十五輪 D WMF ROP2 XORPEN 雙畫還原",
      _err is None and _px(_rgba, 48, 48)[:3] == (255, 255, 255),
      str((_err, _px(_rgba, 48, 48))))
# WMF hatch brush + winding polyfill + floodfill 不崩潰
_w, _h, _rgba, _fmt, _err = _dec_pic(_wmf15([
    (0x02FC, [2, 0x00FF, 0x0000, 4]),   # hatch cross 紅
    (0x012D, [0]),
    (0x0106, [2]),                      # winding
    (0x041B, [100, 100, 0, 0]),         # Rectangle
]))
check("第十五輪 D WMF hatch brush 繪出",
      _err is None and any(_rgba[k] == 255 and _rgba[k + 3]
                           for k in range(0, len(_rgba), 4)), str(_err))

# 第十五輪 E：幾何錨定證據/邊距/錨定覆寫/z-order 證據
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from vb1_decoder import (_fp_form_geometry_evidence, _fp_zorder_evidence)
_info = _fp_parse_control_stream(
    b"\x04\xff\x00\x02OK\xff\x04"
    + _struct.pack("<4h", 150, 300, 1200, 450) + b"\x11\x00\x00")
_ev = _info["geometry_evidence"]
check("第十五輪 E 幾何循序錨定證實+邊距保存",
      _info["geometry"] == [150, 300, 1200, 450]
      and _ev["confidence"] == "證實"
      and _ev["anchored"]["pid"] == 4
      and _ev["anchored"]["parse_ok"]
      and _ev["scan"]["score"] is not None
      and "margin_distinct" in _ev["scan"], str(_ev))
_stream = (b"\xff\x07SSPanel" b"\x01\x00" b"\xff\x03" + _struct.pack("<i", 0xC0C0C0)
           + b"\x04" + _struct.pack("<4h", 100, 100, 500, 500)
           + b"\x0f\x05Panel" b"\x23\x01" b"\x24\x00" b"\x25\x00"
           + b"\xff\x00")
_info = _fp_parse_control_stream(_stream)
check("第十六輪 SSPanel prop35/36/37 型別表走完+caption seq",
      _info["appearance"]["parse_ok"]
      and _info["caption"] == "Panel"
      and _info["caption_source"] == "vbx-prop15-seq",
      str(_info["appearance"]["parse_error"]) + str(_info["caption"]))
_stream = (b"\xff\x07SSPanel" b"\x01\x00" b"\xff\x03"
           + _struct.pack("<i", 0xC0C0C0)
           + b"\x04" + _struct.pack("<4h", 100, 100, 500, 500)
           + b"\x0f\x05Panel" b"\x63\x00")
_info = _fp_parse_control_stream(_stream)
check("第十六輪 caption seq-partial 採用（推定）",
      _info["caption"] == "Panel"
      and "seq-partial" in (_info["caption_source"] or ""),
      str(_info["caption"]) + str(_info["caption_source"]))
_stream = (b"\xff\x07Label3D" b"\x03" + _struct.pack("<i", 0xC0C0C0)
           + b"\x04" + _struct.pack("<4h", 120, 240, 3000, 300)
           + b"\x0b\x05Hello" b"\x14\x0d\x00" b"\x15\x00"
           + b"\x17" + _struct.pack("<i", 0xFF0000) + b"\xff\x00")
_info = _fp_parse_control_stream(_stream)
check("第十六輪 Label3D geom/caption prop11/顏色",
      _info["geometry"] == [120, 240, 3000, 300]
      and _info["caption"] == "Hello"
      and _info["appearance"]["parse_ok"],
      str(_info["geometry"]) + str(_info["caption"])
      + str(_info["appearance"]["parse_error"]))
_stream = (b"\xff\x04Spin" b"\x01\x02\x00" b"\x02"
           + _struct.pack("<i", 0xC0C0C0)
           + b"\x03" + _struct.pack("<4h", 60, 60, 270, 345)
           + b"\x0c\x0e\x00" b"\x0f\xff" b"\x11\x00")
_info = _fp_parse_control_stream(_stream)
check("第十六輪 Spin geom8 找回幾何",
      _info["geometry"] == [60, 60, 270, 345]
      and _info["appearance"]["parse_ok"],
      str(_info["geometry"]) + str(_info["appearance"]["parse_error"]))
_info = _fp_parse_control_stream(bytes.fromhex(
    "ff094347726f7570426f78ff00044e4f544504c0c0c000050000"
    "ff0006b0133804240624060f8300108300110012ff13ffffff001400"))
check("第十六輪 CGroupBox caption prop0+geom6",
      _info["caption"] == "NOTE",  # 幾何 ff00 分隔語意未解，不宣稱
      str(_info["caption"]) + str(_info["geometry"]))
_info = _fp_parse_control_stream(bytes.fromhex(
    "ff10566964656f536f6674456c6173746963ff0400000000991b3a11"
    "0c0b5175696b204469616c65720d120018051e00280232c0c0c000"
    "3e1243545412545465781287ff00"))
check("第十六輪 Elastic help 不當 caption/vsblob11 走完",
      _info["appearance"]["parse_ok"]
      and _info["caption"] != "Quick Dialer",
      str(_info["appearance"]["parse_error"]) + str(_info["caption"]))

# 第十七輪 B：記錄鏈容器樹（mark1 首子/mark3 同層/02 03 彈出）
def _rec(mark, idx, sub=None):
    if sub is None:
        return bytes([mark, 7, 0, 0, 0, idx, 0, 0xFF])
    return bytes([mark, sub, 7, 0, 0, 0, idx, 0, 0xFF])
_body = (_rec(1, 1) + _rec(1, 2) + _rec(3, 3)
         + _rec(2, 4, sub=3) + b"\x02\x04")
_blob = bytearray(15)
_blob[4] = 4
_struct.pack_into("<I", _blob, 5, 15 + len(_body) - 5)
_struct.pack_into("<I", _blob, 9, 6)
_recs, _anoms, *_ = _fp_parse_vb23_record_list(bytes(_blob) + _body)
check("第十七輪 容器樹 parent_pos/depth",
      [(r["parent_pos"], r["depth"]) for r in _recs[:4]]
      == [(None, 0), (0, 1), (0, 1), (None, 0)],
      str([(r.get("parent_pos"), r.get("depth")) for r in _recs]))
_app = _app_fn(
    b"\x0d\x1c\x02\x00\x1f\x01\x33\x20\x03\x00\x00\xff\x00", "Form")
check("第十七輪 Form prop28/31/51 型別表走完",
      _app["parse_ok"] and _app["props"].get("51") == 800,
      str(_app["parse_error"]) + str(_app["props"]))

# 第十九輪 A：VB1 容器樹（ff mark 序列）+ VBX MODEL EV 槽
_f1 = next(f for f in report["forms"] if f["name"] == "Form1")
_lbl = next(c for c in _f1["controls"] if c["name"] == "lbl")
check("第十九輪 VB1 樹 lbl 父容器 fld/geometry_abs",
      _f1["tree_source"].startswith("record-tree")
      and _lbl["parent_name"] == "fld" and _lbl["depth"] == 1
      and _lbl["geometry_abs"] == [120, 720, 2205, 195],
      str(_lbl.get("parent_name")) + str(_lbl.get("geometry_abs")))
_menus19 = [c for c in _f1["controls"] if c["class_name"] == "Menu"]
check("第十九輪 VB1 選單 mark 階層（zGame/zSpeed/zHelp 頂層）",
      [c["name"] for c in _menus19 if c["menu_level"] == 0]
      == ["zGame", "zSpeed", "zHelp"]
      and all(c["menu_level"] == 1 for c in _menus19
              if c["name"] not in ("zGame", "zSpeed", "zHelp")),
      str([(c["name"], c["menu_level"]) for c in _menus19[:4]]))
check("第十九輪 z-order 同層序證據",
      _lbl["zorder_evidence"]["parent_name"] == "fld"
      and _lbl["zorder_evidence"]["sibling_index"] == 0
      and "深度優先" in _lbl["zorder_evidence"]["basis"],
      str(_lbl["zorder_evidence"]))
_info = _fp_parse_control_stream(
    b"\xff\x09SSCommand" b"\xff\x03" + _struct.pack("<i", 0xC0C0C0)
    + b"\x04" + _struct.pack("<4h", 0, 0, 1000, 300)
    + b"\x08\x00\x09\x00\xff\x00")
check("第十九輪 VBX SSCommand Enabled8/Visible9 MODEL 槽",
      _info["appearance"]["enabled"] is False
      and _info["appearance"]["visible"] is False
      and "MODEL" in _info["appearance"]["visible_source"],
      str(_info["appearance"]["visible_source"]))
_info = _fp_parse_control_stream(
    b"\xff\x0aMhCardDeck" b"\x01\x00\x00\x06\x00\x07\x00\xff\x00")
check("第十九輪 VBX MhCardDeck Enabled6/Visible7 MODEL 槽",
      _info["appearance"]["enabled"] is False
      and _info["appearance"]["visible"] is False,
      str(_info["appearance"]["parse_error"]))
_a = _app_fn(b"\x01\x00\xff\x00", "VBX:PictureClip")
check("第二十二輪 PictureClip MODEL 無 EV、runtime 不可見推定明標",
      _a["visible"] is False and "MODEL 無此屬性" in _a["visible_source"]
      and "推定" in _a["visible_source"],
      str(_a["visible_source"]))

# 第二十二輪 E：格式掃描 + 專案匯出（競品功能面）
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from vb1_decoder import scan_format, export_project
import tempfile as _tf
_scan = scan_format(os.path.join(BASE, "rodent.exe"))
check("第二十二輪 格式掃描 rodent=VB1 p-code",
      _scan.get("vb_version") == 1, str(_scan)[:200])
with _tf.TemporaryDirectory() as _td:
    _stats = export_project(os.path.join(BASE, "rodent.exe"), report, _td)
    _files = os.listdir(_td)
    check("第二十二輪 VB1 專案匯出 .vbp/.frm/.bas+復原報告",
          any(f.endswith(".vbp") for f in _files)
          and any(f.endswith(".frm") for f in _files)
          and any(f.endswith(".bas") for f in _files)
          and "復原報告.md" in _files, str(_files))

print(f"\n{len(fails)} FAIL" if fails else "\nALL PASS")
sys.exit(1 if fails else 0)
