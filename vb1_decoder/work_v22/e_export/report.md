# v22-E 競品功能面：專案匯出 / 散裝 FRM / 格式掃描 / 復原報告 / UPX

工作目錄 `work_v22/e_export/`。主目錄原檔未改（`cmp` 主目錄
`vb1_decoder.py` 與 `work_v22/backup_v21/vb1_decoder.py` 相同）。
樣本/runtime/VBX 只靜態分析、未執行、未打包未上傳；競品只學公開
宣稱功能面，未拆核心、未找破解；推定/生成名皆明標，不宣稱超越
未實測競品。

## 產出

- `vb1_decoder.py`：v21 副本 + 匯出段（單檔維持，GUI 可直接
  `from vb1_decoder import export_project, scan_format,
  convert_binary_frm`；GUI 匯出鈕未做，整合點即此三函式 +
  既有 `decode_file` report）。
- `vb_decoder_v22_export.patch`：`diff -u` 對 v21（見下行數）。
- `export_section.py` / `prop_names_literal.py`：匯出段與屬性名表
  原始檔（已併入副本，留作審查）。
- `validate_export.py` + `validation.json`：量化驗證。
- `exports/<8 支>/`：匯出實例（含復原報告.md、export_stats.json）。
- `loose_frm/`：散裝二進位 FRM 切出測試檔 + 轉文字結果。
- `test_decoder_e.log`：既有回歸 252 PASS（路徑調整後於副本跑）。

## 1. 專案匯出（CLI `--export-project <目錄>`）

- VB2/VB3：`<proj>.MAK`（表單/BAS 清單 + ExeName/Name）+ 文字
  `.FRM`（`VERSION 2.00`，Begin/End 容器樹、選單階層、陣列
  Index）+ `.FRX`（圖片 payload）+ `.BAS`（非表單模組分檔，
  偽 Basic；表單程序附在各自 FRM）。
- VB1：VB6 格式 `.vbp` + `.frm`（`VERSION 5.00`、`VB.` 類別、
  `BeginProperty Font`、Attribute 行）+ `.frx` + `.bas`
  （Attribute VB_Name）。
- 屬性值照解析值（`appearance.props` 原始 prop id→值）；屬性名依
  runtime propmap（`work_v15/color/runtime_classes.json`，VB2/VB3
  證實、VB1 借 VB2 表推定並明標）。幾何展開 Left/Top/Width/
  Height、字型展開 FontName/Size/Bold/Italic/Strikethru/
  Underline、顏色 `&H........&`、布林 -1/0、圖片
  `Picture = "x.FRX":OFFSET`。
- 生成名/推定/未解以 ASCII 註解明標：`[generated-name]`
  `[generated-class]` `[inferred]` `[inferred VBX prop name]`
  `[unresolved]` `[runtime-only]` `[lost]` `[no-picture]`
  `[event-tail]`。FRM/MAK/VBP 以 latin1 寫出保留原字串位元組
  （FRM 內偽 Basic 中文註解降為 `?`，報告明標）；BAS 為 UTF-8。
- 本輪修補的圖片遺失：SSCommand prop23(0x17)/SSRibbon prop17 等
  掃描器（`_fp_picture_spans2`）漏的 payload，以循序屬性解析
  位置（pid+len 錨定）補回（`_exp_stream_pictures`）。

### 量化（8 支：主31 VB1/VB2/VB3 各1 + 盲測5）

| 樣本 | 表單 | 控制項 | 解析屬性 | 真名匯出 | 註解保留 | 遺失 | 程序 | 圖片 |
|---|---|---|---|---|---|---|---|---|
| main31 VB1 rodent | 3 | 38 | 144 | 110 (76.4%) | 34 | 0 | 58/58 | 6 |
| main31 VB2 Hangem | 4 | 47 | 191 | 171 (89.5%) | 20 | 0 | 28/28 | 3 |
| main31 VB3 Bogle | 13 | 132 | 686 | 619 (90.2%) | 67 | 0 | 62/62 | 6 |
| blind VB1 CodeBreaker | 7 | 152 | 1295 | 956 (73.8%) | 339 | 0 | 88/88 | 75 |
| blind VB2 Nails | 4 | 41 | 263 | 212 (80.6%) | 51 | 0 | 17/17 | 9 |
| blind VB3 WordsearchMania | 24 | 267 | 1439 | 1279 (88.9%) | 160 | 0 | 275/275 | 62 |
| blindold VB2 PIM | 1 | 50 | 297 | 261 (87.9%) | 36 | 0 | 13/13 | 2 |
| blindold VB3 CalendarMaster | 9 | 165 | 927 | 768 (82.9%) | 159 | 0 | 67/67 | 14 |
| **合計** | **65** | **892** | **5242** | **4376 (83.5%)** | **866 (16.5%)** | **0** | **608/608** | **177 張/641,946 B** |

口徑注意（不可與競品 99.9% 直接比）：
- 分母 = 已解析屬性（`appearance.props` + 選單 stored 欄位）；
  匯出率（真名+註解）100% 只證明匯出步驟不遺失已解析值，
  不證明解析涵蓋原設計全部屬性（串流未走完的後段屬性不在分母）。
- 真名 4376 中含 VBX 推定屬性名 340（CodeBreaker 90、
  WordsearchMania 248 等）；嚴格 propmap 真名 4036/5242 = 77.0%。
- 註解保留 866 = 未解 prop id（如 prop_64/66/98）+ runtime-only
  （hWnd/Parent 等）+ 無圖哨兵，原始值都在 FRM 註解內。
- 程序匯出 608/608 指偽 Basic 程序全數寫入檔案；VB2/VB3 程序名
  除事件處理器外為生成名、簽名/參數未還原（包裝 Sub 明標）。
- 回讀驗證：8 支 FRM 以 `parse_text_frm` 回讀，控制項數與 stats
  全吻合、未閉合區塊 0、FRX offset 全在檔案範圍、專案檔清單
  檔案全存在。回讀具名屬性行數 > 真名匯出數，因幾何/字型展開
  與推定行（Index/掃描幾何等）。

未宣稱：VB3/VB6 IDE 可直接開啟。FRX 為原始 payload 串接而非
StdPicture 序列化；MAK/VBP 無 VBX/OCX Reference 行（格式未
驗證不捏造）；VBX 控制項保留類別名（VB6 無對應）。競品宣稱
「VB3 可開」在此仍是差距。

## 2. 散裝二進位 .FRM 轉文字

- 偵測魔數 VB1 `23cc`、VB2 `ffcc2b00`、VB3 `ffcc2c00`
  （與 exe 內表單資源相同）；CLI 輸入為二進位表單時自動轉換，
  或 `--frm-to-text <目錄>`。
- 驗證：由 rodent/Hangem/Bogle exe 切出表單段當散裝檔（靜態）：
  VB1 30 控制項/88 屬性真名 66、VB2 0 控制項（Intro 表單）/
  9 屬性真名 7、VB3 4 控制項（生成名 4，無名稱清單）/29 屬性
  真名 27；遺失皆 0、回讀吻合。
- 明標：真散裝 .FRM（VB IDE 存檔）未實測，僅 exe 表單段切出
  驗證；散裝檔無名稱清單時控制項名生成、無程式碼段。

## 3. 格式掃描器（CLI `--scan`）

辨識：NE/PE/ELF/MZ-DOS/文字 FRM/二進位 FRM；VB 版本
（NE import VBRUN100/200/300、PE import MSVBVM50/60、
VB40016/32）；p-code（VB1-3 架構即 p-code；VB5/6 native vs
p-code 無樣本，明標未判定）；非 VB；UPX 特徵（`UPX!` 標記/
packed 字串/UPX 區段名）；DLL（NE flags 0x8000 / PE
characteristics 0x2000）/VBX（NE DLL + .vbx）/OCX（PE DLL +
.ocx）；VB runtime 本體。

準確率：語料 126 支（main31 31 + blind_old/new 8 + v15new9 9 +
v16 44 + v20blind34 34）版本+p-code 全對；非 VB 6/6（Win3.1
遊戲 4 + PE otvdm/libwine）、VBX 3/3、runtime 3/3，合計
**138/138**。合成 UPX PE 表頭（明標合成、非真封裝檔）偵測正確。

## 4. 復原報告

每次匯出附 `復原報告.md` + `export_stats.json`：表單/BAS/控制項
（生成名/VBX/未知類別）、解析屬性真名/註解/遺失計數與比率、
推定行、事件尾段、圖片張數/位元組、程序、Declare（含註解
保留）、偽 Basic restored 口徑、逐檔清單、明標與未解。

## 5. UPX 自動解包：評估（未實作解包）

- 可行性：UPX 不封裝 NE/Win16，VB1-3 exe 不會是 UPX 封裝；
  競品 UPX 解包應針對 VB5/6 PE。語料無 UPX 樣本、無 VB5/6
  樣本，本輪只做偵測（掃描器）+ 明標。
- 技術路徑（下一輪）：PE UPX 靜態解包需 NRV2B/UCL 解壓器
  （純 Python 可行，約數百行）+ UPX 表頭解析（l_info/p_info/
  b_info）+ import 重建（UPX import 表格式）+ 重定位/區段
  還原；驗證需自製 UPX 封裝 PE 樣本（封裝自有程式、靜態
  解包比對原檔雜湊），不可執行樣本。風險：UPX 版本/參數
  （--brute、LZMA 模式）分支多，無樣本矩陣不宣稱通用。

## 競品對照素材（公開宣稱 vs 本輪實測，不宣稱超越）

| 功能 | 競品宣稱 | 我們 v22-E |
|---|---|---|
| VB2/VB3 匯出 .MAK+文字.FRM+.FRX+.BAS | VB3 可開 | 已匯出同組合；IDE 可開未實測（FRX 原始 payload、無 VBX Reference） |
| VB1 匯出 VB6 .vbp/.frm/.frx/.bas | 有 | 已匯出同組合；同上未實測 IDE |
| 屬性值 | 99.9% | 已解析屬性匯出 100%（真名 83.5%/嚴格 77.0%、註解保留 16.5%）；分母不同不可比 |
| 程序/敘述 | 敘述發出 98.1% | 程序寫入 608/608（8 支）；敘述 restored 沿用 v21 90.06%（126 支） |
| 散裝二進位 .FRM 轉文字 | 有 | 有（exe 表單段切出驗證；真散裝檔未實測） |
| 格式掃描器 | 有 | 有，138/138（語料+非VB+VBX+runtime） |
| UPX 自動解包 | 有 | 僅偵測；解包未實作（路徑見上） |
| DLL/OCX 輸入 | 有 | 掃描辨識 DLL/VBX/OCX；解碼輸入仍限 VB1-3 exe（VBX 本體不解碼） |
| 復原報告 | 有 | 有（逐項真值/生成/遺失計數） |
| VB1 真名 99.5% / VB3 事件真名+簽名 / Declare 56/58 | 宣稱 | 沿用既有解碼口徑，未在本輪重測；Declare 簽名 VB2/VB3 仍多為註解保留（8 支中 VB23 Declare 全註解） |

## 仍未解

1. FRX StdPicture 序列化與 VB3/VB6 IDE 實開驗證（需 IDE 環境）。
2. MAK/VBP 的 VBX/OCX Reference 行格式（需真專案檔對照）。
3. UPX 靜態解包（NRV2B + import 重建）與 VB5/6 支援。
4. 真散裝 .FRM（IDE 存檔）格式差異驗證。
5. VB2/VB3 Declare 簽名、程序簽名/參數、VBX 屬性名全表
   （MODEL pprops 名稱盤點可補）。
6. GUI 匯出鈕（整合點已備，未做）。
