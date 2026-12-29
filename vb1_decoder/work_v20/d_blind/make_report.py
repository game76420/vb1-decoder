#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""由 sources.json + quantify(.json/_after) 產生 report.md 表格段，
敘述段在本檔內維護，避免手抄數字錯誤。"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
src = json.load(open(os.path.join(HERE, "sources.json")))
b = json.load(open(os.path.join(HERE, "quantify.json")))
a = json.load(open(os.path.join(HERE, "quantify_after.json")))
cmp_ = json.load(open(os.path.join(HERE, "compare_quantify.json")))
dims = b["meta"]["headline_dimensions"]
DIM_ZH = {"coord_control": "座標", "size_control": "尺寸",
          "caption_control": "Caption", "color_render": "顏色",
          "font_render": "字型", "border_render": "邊框",
          "zorder_instance": "Z-order", "picture_mode": "圖片模式",
          "menu_render": "選單呈現"}
L = []
w = L.append
w("# VB 解碼器第二十輪研究 D：新盲測一批（34 支全新樣本）")
w("")
w("日期：2026-12-29。工作目錄 `work_v20/d_blind/`。樣本與 runtime "
  "只靜態分析、絕不執行；樣本不打包；本地交付、未上傳 GitHub；"
  "主程式未修改（修法只在 `patched/` 副本，patch 見下）。")
w("")
w("## 結論先行")
w("")
w("- 新找 VB1 12 支、VB2 12 支、VB3 10 支，共 34 支，遊戲 13／"
  "應用 10／工具 11，全部以 NE import（VBRUN100/200/300）驗證版本，"
  "exe SHA-256 不在既有盤點 303 個 hash 中（比只避開正式 92 支語料更嚴）。")
w("- v19 本體盲測：restored 43,587/52,051 = 83.74%，desync 13/4,158 程序，"
  "表單預覽九維度等權 proven 48.34%、coverage 99.92%。")
w("- 通用缺口主因不是容器，而是新 VBX 類別屬性文法未登錄"
  "（ctCHECK/ctTIPS/SpinButton/MListBox 等）與 VB2/VB3 少數 token "
  "operand 長度模擬缺口。")
w("- 副本修法後：desync 13→0，restored 45,942/54,716 = 83.96%"
  "（分母因失步段解出而增加，分子 +2,355），九維度等權 proven "
  "48.34→49.32%、coverage 99.92→99.95%，座標 proven 94.37→98.32%。")
w("- patch：`work_v20/d_blind/vb_decoder_v20_blind.patch`"
  "（175 行，SHA-256 ff211f4338e7517359bd49da98ad95b7004852807f9a80166c1bce36a3c0700a）；"
  "副本在 `work_v20/d_blind/patched/`。主檔 hash 未變："
  "vb1_decoder.py a79af7cd…3774、vb1_gui.py 89a98764…67f3。")
w("")
w("## 方法")
w("")
w("比照第十六輪盲測：archive.org 真樣本、NE import 驗版本、來源 URL／"
  "zip 與 exe bytes+SHA-256 登記 `sources.json`；先以 v19 本體盲測"
  "（restored、desync、表單預覽九維度 metric v4，proven/inferred/"
  "unresolved 分開，近似不計 proven），再分類通用缺口、只在副本修"
  "通用問題並同口徑量化修前修後。既有盤點見 `existing_inventory.json`"
  "（303 個 exe/dll/vbx hash、84 個已用 archive ID）。VB1 單一應用"
  "項目稀少，部分取自 archive ID `630-windows-3x-games` 內個別遊戲 zip，"
  "完整 URL 與內層路徑在 `sources.json`。")
w("")
w("## 樣本清單（34 支）")
w("")
w("| 樣本 | 版 | 類別 | Archive ID | 主 exe | exe bytes | NE import |")
w("|---|---|---|---|---|---:|---|")
for s in src["selected"]:
    w("| %s | VB%d | %s | %s | %s | %d | %s |" % (
        s["name"], s["vb_version"], s["category"], s["archive_id"],
        s["exe"], s["exe_bytes"], s["ne_import"]))
w("")
w("排除候選（詳見 `sources.json` excluded_candidates）：WinSimon"
  "（無 VBRUN，非 VB）、MemoryGame（hash 已下載過）、NorskTranslator／"
  "WizFormat／WordGrid／BudgetMaker／WinKillr／PrintersApprentice"
  "（主程式壓縮未展開或只有 SETUP/INSTALL）。")
w("")
w("## 盲測數字（v19 本體）")
w("")
w("| 群組 | 樣本 | 程序 | desync | restored | 九維等權 proven% | coverage% |")
w("|---|---:|---:|---:|---|---:|---:|")
for g in ["VB1", "VB2", "VB3", "all", "game", "app", "tool"]:
    v = cmp_["groups"][g]["code_before"]
    gg = cmp_["groups"][g]
    w("| %s | %d | %d | %d | %d/%d=%.2f%% | %.2f | %.2f |" % (
        g, b["groups"][g]["samples"], v["procs"], v["desyncs"],
        v["pseudo_restored"], v["pseudo_statements"], v["restored_pct"],
        gg["equal_proven_before"], gg["equal_coverage_before"]))
w("")
w("九維度（分母、proven/inferred/unresolved、proven%）：")
w("")
for g in ["VB1", "VB2", "VB3", "all"]:
    w("### %s" % g)
    w("")
    w("| 維度 | 分母 | proven | inferred | unresolved | proven% |")
    w("|---|---:|---:|---:|---:|---:|")
    for d in dims:
        dv = cmp_["groups"][g]["dims"][d]
        p, i, u, pct = dv["before"]
        w("| %s | %d | %d | %d | %d | %.2f |" % (
            DIM_ZH[d], dv["denom"], p, i, u, pct))
    w("")
w("字型／邊框／Z-order／選單呈現 proven 0% 是既有 metric 設計："
  "字型族替代、邊框語意、記錄序 Z-order、選單呈現皆計 inferred，"
  "不計 proven；coverage 接近 100% 表示多數已有推定呈現。")
w("")
w("### 逐支數字（盲測）")
w("")
w("| 樣本 | 版/類別 | 表單 | 視覺 | 選單 | 圖片 | VBX | 座標% | Caption% | 顏色% | 圖片% | restored | desync/程序 | 完成度% |")
w("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|")
cat = {s["name"]: s["category"] for s in src["selected"]}
for x in b["per_sample"]:
    c, m, code = x["counters"], x["metrics"], x["code"]
    w("| %s | VB%d/%s | %d | %d | %d | %d | %d | %.2f | %.2f | %.2f | %.2f | %d/%d=%.2f%% | %d/%d | %.1f |" % (
        x["name"], x["version"], cat[x["name"]], c.get("forms", 0),
        c.get("visual", 0), c.get("menus", 0), c.get("pictures", 0),
        c.get("vbx_instances", 0), m["coord_control"]["proven_pct"],
        m["caption_control"]["proven_pct"], m["color_render"]["proven_pct"],
        m["picture_mode"]["proven_pct"], code["pseudo_restored"],
        code["pseudo_statements"], code["restored_pct"], code["desyncs"],
        code["procs"], code["completion_pct"]))
w("")
w("HomersDoe restored 0/2 不是解碼 bug：只有 2 個空／註解程序，"
  "完成度 85.0 為小樣本組成效應。HebrewCalendar 一支占 VB3 多數缺口"
  "（ctCHECK 68、ctTIPS 46、SpinButton 24、desync 8），屬組成集中，"
  "但暴露的文法／token 缺口皆為通用型。")
w("")
w("## 缺口分類")
w("")
w("1. **新 VBX 屬性文法未登錄（最大宗）**：parse_error 共 306 例。"
  "ctCHECK prop1 60＋prop2 8、ctTIPS prop4 46、SpinButton prop1 20＋"
  "prop2 18、MMControl prop0 11、SSRibbon prop66 12、MListBox prop25 5、"
  "BL3DPush prop2 4 等。幾何因此多計 inferred，少數 unresolved"
  "（全批僅 8 例：MListBox 3、BLCtl3D 2、CommDlg/StatusBar/vsViewPort 各 1）。")
w("2. **標準類別屬性缺口**：TextBox prop21 21（InContact）、"
  "ComboBox prop30 7、OptionButton prop25 8、Label prop22 3、"
  "VScrollBar prop18 5、DirListBox prop25 4、TextBox prop41 3。")
w("3. **同 class/pid 版本或廠商變體衝突**：MMControl prop1 在 VB1 "
  "MissileMaster 為 u8 鏈、表內為 u16；CommonDialog prop5/8 在 "
  "SoundStage 為 str 鏈、表內為 u8 鏈。型別表目前只有 class 維度，"
  "硬改會傷既有語料，未採，待版本感知型別表。")
w("4. **顏色推定**：inferred 900 例中近似硬編碼配色 535、預設繪製推定 "
  "346；CatsCount 顏色 proven 僅 21.88%（24 例落近似配色）。")
w("5. **圖片模式推定**：inferred 113 例中表單圖示 fit 假設 104 例；"
  "圖片解碼本身 447/448 proven。SSRibbon prop66 疑第二張 pic 長度"
  "對齊差，未解。")
w("6. **Caption 推定**：預設名 seq 缺席 296 例、VBX prop11/15 缺席空 "
  "146 例；本批未出現新的 caption 槽型別。")
w("7. **token operand 長度／desync**：VB3 HebrewCalendar 8、"
  "WordsearchMania 1、Notebook23 1；VB2 WealthPartner 2、PrintVB 1；"
  "VB1 0。根因見修法。")
w("8. **偽 Basic 長尾**：partial 主因 unknown/未解 620 行、堆疊殘留、"
  "DISPATCH_20_GUESS、FILE_PRINT_SETUP_GUESS、TABLE_DISPATCH_GUESS 等"
  "Tier B；本輪未動，避免灌分。")
w("")
w("## 修法（只在副本）")
w("")
w("屬性文法（`_fp_*` 共用段，decoder/gui 同步插入相同文字；"
  "證據：對齊求解唯一最佳且全走完，或整鏈走到 ff 尾段的位元組判讀，"
  "見 `solve_props_v20.py`／`proposed_props.json`／`dump_blocked.py`）：")
w("")
w("- 標準類別：ComboBox30=str、Label22=str、TextBox21=str、"
  "TextBox34=u8、OptionButton25=u8、VScrollBar18=u8（鏡像 HScrollBar）。")
w("- 新 VBX：ctCHECK（幾何4、顏色2/3/30、字型17、caption24、"
  "help 字串12 等）、ctTIPS（幾何4、字型6、顏色12 等）、"
  "SpinButton（幾何2、字串12 等）、MListBox（幾何16、顏色11/64/70/71 等）、"
  "BL3DPush（幾何2、caption12）、BLFormEx／BLCtl3D（幾何2）、"
  "Grid3=color、MMControl 16/18/20–25/27/29/35=u8、17=u16、39/40=str。")
w("- caption 槽新增 ctCHECK=24、BL3DPush=12。語意未定名者只定寬度。")
w("- 未採求解器的過擬合候選：SpinButton font/str 鏈、CommonDialog79/"
  "BLCtl3D2 geom16、Grid3 同寬 color/i32 邊際不足等，改以位元組判讀定案；"
  "單例（Editor/MsgHook/DBTTip/vsViewPort/vsPrinter/Ctl3D 等）不採。")
w("")
w("token operand override（只在 decoder）：")
w("")
w("- VB3 0x686D/0x6877/0x6895=4、0x6926/0x692D=2：ARG_FRAME_B 家族"
  "變體（handler mov dx,imm/mov cx,n/jmp 共通段，同已證 0x6845 型態）；"
  "HebrewCalendar desync 8→0。未觀察的家族成員 0x6881/0x688B 未加入。")
w("- VB3 0x1CBE=4、0x1AA6=4：handler 尾 `mov si,es:[si]` 消費分支"
  "目標字，模擬器未計；WordsearchMania/Notebook23 desync 1→0。"
  "0x1AA6 長度 2/4 皆重同步，採分支目標判讀 4，明標未證。")
w("- VB2 0x28E3=2：3 例 operand 恆 0x4000；WealthPartner/PrintVB "
  "desync 3→0。語意未解，不命名。")
w("- 上述 VB3 語意身分標 GUESS Tier B，不計 restored，避免灌分。")
w("")
w("## 修前修後量化（同 34 支、同 metric v4）")
w("")
w("| 群組 | desync | restored 修前 | restored 修後 | 等權 proven% | coverage% |")
w("|---|---:|---|---|---|---|")
for g in ["VB1", "VB2", "VB3", "all"]:
    gg = cmp_["groups"][g]
    cb, ca = gg["code_before"], gg["code_after"]
    w("| %s | %d→%d | %d/%d=%.2f%% | %d/%d=%.2f%% | %.2f→%.2f | %.2f→%.2f |" % (
        g, cb["desyncs"], ca["desyncs"], cb["pseudo_restored"],
        cb["pseudo_statements"], cb["restored_pct"], ca["pseudo_restored"],
        ca["pseudo_statements"], ca["restored_pct"],
        gg["equal_proven_before"], gg["equal_proven_after"],
        gg["equal_coverage_before"], gg["equal_coverage_after"]))
w("")
w("restored 分母增加是失步段解出的誠實結果：VB2 百分比 85.61→85.41 "
  "但分子 +532、desync 歸零；全批分子 +2,355、分母 +2,665。")
w("")
w("九維度變化（全批）：座標／尺寸 proven 5,047→5,258"
  "（94.37→98.32%，unresolved 8→5）、Caption 3,173→3,180"
  "（87.56→87.75%）、顏色 4,748→4,791（83.95→84.71%）、"
  "邊框／Z-order unresolved 8→5；字型、圖片模式、選單呈現不變。"
  "VB3 座標 88.22→97.11% 為最大改善（ctCHECK/ctTIPS/SpinButton/"
  "MListBox 幾何錨定）。parse_error 306→94 例"
  "（`probe_defects.json`→`probe_defects_after.json`）。")
w("")
w("受影響樣本（code 層）：HebrewCalendar desync 8→0、"
  "restored 3,806/5,488=69.35%→5,592/7,468=74.88%、完成度 92.1→95.7；"
  "PrintVB 1→0、836/1,120→1,276/1,646、95.0→96.6；"
  "WealthPartner 2→0、1,245/1,563→1,337/1,685、96.6→96.8；"
  "WordsearchMania 1→0、2,694/3,351→2,721/3,374、96.0→96.6；"
  "Notebook23 1→0、1,588/1,847→1,598/1,861、97.2→97.4。")
w("")
w("回歸 sanity：patched 副本跑既有語料每版 3 支（rodent/FONTER/VBDIAL、"
  "HANGEM/DBLMATCH/KINGCORN、3DXWD/SWATM/BCRYP，`regression_patched.py`），"
  "版本判定、desync 0、完成度下限、form_preview_data 皆 PASS，"
  "`_fp_*` 新增區塊兩檔同步。未跑完整 92 支回歸，整合前建議補跑。")
w("")
w("## 未解／未採")
w("")
w("- MMControl prop1、CommonDialog prop5/8 版本／廠商變體衝突，"
  "需版本感知型別表；MissileMaster 11 例、SoundStage CommonDialog "
  "仍 parse_error。")
w("- SSRibbon prop66（12 例）第二張 pic 對齊、ComboBox str-overrun 4／"
  "prop116 4、DirListBox prop25 4、MListBox prop54 4（修後新暴露）、"
  "Grid prop5/0/41（修後新暴露）等未解。")
w("- 0x28E3 語意、0x1AA6 operand 2 vs 4、ARG_FRAME 家族身分皆未定案，"
  "已明標 GUESS／不命名。")
w("- 單例 VBX（Editor、MsgHook、DBTTip、vsViewPort、vsPrinter、Ctl3D、"
  "CommDlg、PicBtn、StatusBar 等）依慣例不以單例入表。")
w("- 字型族替代、邊框語意、Z-order、選單呈現、表單圖示 fit、"
  "預設 caption 等 inferred 層未動。")
w("")
w("## 產出檔案")
w("")
w("- `sources.json`：34 支來源 URL、zip/exe bytes+SHA-256、NE import、排除候選。")
w("- `quantify.json`／`quantify_after.json`／`compare_quantify.json`：修前修後量化。")
w("- `probe_defects.json`／`probe_defects_after.json`：缺口探針。")
w("- `solve_props_v20.py`／`proposed_props.json`／`dump_blocked.py`：屬性求解與位元組判讀。")
w("- `apply_patch_v20.py`、`patched/vb1_decoder.py`、`patched/vb1_gui.py`：副本與套用腳本。")
w("- `vb_decoder_v20_blind.patch`：對主檔的 patch（未套用主檔）。")
w("- `regression_patched.py`／`regression_patched.json`：回歸 sanity。")
w("- 樣本在 `samples/`，只供本地盲測，不打包、不上傳。")
open(os.path.join(HERE, "report.md"), "w", encoding="utf-8").write(
    "\n".join(L) + "\n")
print("report.md", len(L), "lines")
