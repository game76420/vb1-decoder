# VB 解碼器第二十三輪 E 路：VB1 真名＋散裝 .FRM 真檔＋Tier B/表單＋新盲測

日期：2026-12-29。工作目錄 `work_v23/e_vb1_blind/`，只改副本
`vb1_decoder.py`（SHA-256 `72ff34b1…cc70`），根目錄本體未改
（SHA-256 `732558a0…3963`，與基線副本相同）。樣本/runtime/VBX
只靜態分析、絕不執行、不打包；競品只對照公開宣稱，未拆核心。

## 結論先行

1. **VB1 程序真名已高於競品宣稱口徑**：48 支 VB1 語料程序名
   4,579/4,591＝99.74% → 修後 **4,582/4,591＝99.80%**
   （競品宣稱 99.5%，宣稱未實測、分母未知）。參數 98.90%、
   Declare 名 100%、Declare 參數 91.71%、常數 100%、
   slot operand 99.99%、偽 Basic 未命名佔位出現 0。
2. **真散裝二進位 .FRM 找到並修好**：archive.org 真 IDE 存檔
   VB3 2 支＋VB1 2 支。VB3 修前屬性真名 **0/0、控制項全
   UnknownClass/生成名** → 修後 **288/358＝80.45%、控制項
   68/68 真名真類別**。根因是散裝檔含名稱欄、舊版假設無名稱。
3. **匯出口徑擴大到全 147 支**：真名匯出 102,980/125,304
   ＝82.18% → 102,974＝82.18%（VB1 真 propmap 更正使 6 個
   借 VB2 表誤名者誠實移出，見 §1.3）；新增「名稱已知」
   口徑 108,602/125,304＝**86.67%**（含 runtime-only/哨兵
   註解保留者，名稱其實已解析）。
4. **新盲測 19 支**（VB1 6/VB2 6/VB3 7，hash 不在既有
   633 個盤點內）：v22 本體 restored 13,041/14,407
   ＝90.52%、**desync 0**；本路修法不改變 restored
   （命名/匯出/散裝層），修後同值，無退步。

## 1. VB1 真名

### 1.1 量化（48 支 VB1，147 語料子集，同口徑修前修後）

| 類別 | 修前 | 修後 |
|---|---|---|
| 程序名 | 4,579/4,591＝99.74% | **4,582/4,591＝99.80%** |
| 參數名（entry params slot） | 2,254/2,279＝98.90% | 同左 |
| Declare 名 | 489/489＝100% | 同左 |
| Declare 參數名 | 1,029/1,122＝91.71% | 同左 |
| 常數/純量賦值名 | 1,447/1,447＝100% | 同左 |
| slot operand 命名 | 54,974/54,979＝99.99% | 同左 |
| 呼叫目標命名 | 3,261/3,263＝99.94% | 同左 |
| 偽 Basic `slot_/proc_/desc_/prop_/field_` 佔位 | 0 occ | 0 occ |
| restored（epilogue 新口徑） | 62,626/78,388＝79.89% | 同左，desync 0 |

證據：`census.py`＋`census_before.json`/`census_after.json`
（147 支全跑，errors 0）。程序名來源：程序描述子表 field40
4,578→4,581、逐模組名池 1、未命名 12→9。

### 1.2 未命名程序根因與修法（+3）

12 支各 1 個未命名程序，field40 指標指向符號記錄變體
`[len][name][00 00 00]`（路徑記錄之後、後接 `ff ff` 或含
空白長度前綴字串如 `Immediate Window`），舊單例掃描的
next-record 檢查全拒（實測 BBRRW `TheLetter_Change`、
SOTCALC `OfferResponse`）。修法：(a) `symbol_records` 放寬
此變體；(b) `discover_global_proc_table` 對未解析 desc 以
field40 指標錨定直解（指標本身即證據）。剩 9 個未命名
（各樣本 1 個）field40 不指向此變體，列未解不猜。

參數未命名 25（Register 18、Empire15 4 等）、Declare 參數
未命名 93（SOTCALC 18、MissileMaster 18、LabStats 15 等）
本輪未解：symoff 不在合併 GLB symmap，疑屬表單模組池或
另一 symbase，未取得跨模組對應證據前不猜。

Type/區域變數：偽 Basic 佔位 0 occ 表示已渲染敘述內
區域/Type 欄位皆以真名呈現；未渲染（partial）敘述內的
名稱涵蓋未另計，明標。

### 1.3 VB1 真 propmap（匯出真名證據升級）

舊版 VB1 匯出借 VB2 屬性名表推定。本輪以 VBRUN100.DLL
類別表靜態解析（segment 106，header+10 陣列，
`probe_vb1_classes.py`）取得 **17 類真 propmap** 並入表：
名稱多與 VB2 同，但 `CtlName`/`FormName`（非 `Name`）、
表較短（無 HelpContextID/WordWrap/Data* 等 VB2+ 屬性）、
Menu pid6=`Separator`。Shape/Line/Image/MDIForm/Data 在
VBRUN100 無類別字串（VB2+ 類別），不列。影響：VB1 匯出
真名 25,155→25,149（−6，借表誤名誠實移出），證據等級
由推定升為 runtime 證實。

### 1.4 匯出真名擴大口徑（全 147 支，v22 為 8 支 83.5%）

| 組 | 解析屬性 | 真名匯出 修前→修後 | 名稱已知（新口徑） | 遺失 |
|---|---|---|---|---|
| VB1（48） | 31,000 | 81.15%→81.13% | 26,305＝84.85% | 41 |
| VB2（48） | 45,969 | 82.86%→82.86% | 40,119＝87.27% | 0 |
| VB3（51） | 48,335 | 82.21%→82.21% | 42,178＝87.26% | 0 |
| 全 147 | 125,304 | 82.18%→82.18% | 108,602＝86.67% | 41 |

嚴格口徑（扣 VBX 推定名 9,977）74.22%。「名稱已知」為
新增 `_ExpStats.name_known`（真名匯出＋runtime-only＋
圖片哨兵等註解保留但名稱已解析者），與真名匯出分開計，
不灌水。未真名主因（主 31 分類，`probe_unresolved.py`）：
unnamed 2,042（PictureBox/Form prop66 u8 416、MhCardDeck
372、Menu pid6/7 190、SSRibbon 各 pid 55×8 等）、
runtime-only 670（Index 為主）、圖片哨兵 159。prop64/66/98
不在 runtime propmap 內（Form 表長 56），語意未解不命名；
VBX 屬性名需 MODEL 全表，未取得前維持推定/未解明標。

## 2. 散裝二進位 .FRM 真檔驗證

來源（`sources.json` 登記 hash）：

| 檔 | 版 | 來源 | bytes | 修前 | 修後 |
|---|---|---|---:|---|---|
| ATTABOUT.FRM | VB3 | ATT302AL_ZIP（All the Time 3.02） | 5,933 | 15 控制項全 UnknownClass、屬性 0/0 | Form3，15 真名控制項、100/113 |
| ATTSET.FRM | VB3 | 同上 | 31,176 | 53 全 UnknownClass、0/0 | Settings，53 真名、188/245 |
| MIDPLAY.FRM | VB1 | 630 合輯 KIDPLAY.ZIP | 5,170 | 7 控制項、22/30 | 同左 |
| PLAYWAV.FRM | VB1 | 同上 | 2,752 | 3 控制項、14/18 | 同左 |

根因（與同程式 ATT.EXE 內 blob 逐記錄對照證實）：散裝
IDE 存檔在表單頭 +14 有表單名長度欄、名稱緊接其後；
控制項記錄 header 末 byte 為控制項名長度（exe 內恆 0，
名稱在名稱 RCDATA），名稱在 header 後、屬性串流在其後。
舊版固定 `data[15:]` 且不讀名稱，VB3 真檔全失。修法：
`_fp_parse_vb23_record_list` 解析名稱欄（exe name_len=0
行為不變）、`convert_binary_frm` 讀表單名並以真名渲染。
設計段後另有模組段（ATTABOUT 2,724 B、ATTSET 12,676 B，
含程序/符號字串），本轉換未解碼，復原報告明標未遺失
原檔——舊報告「無程式碼段」說法已更正。產出在
`loose_frm_before/`、`loose_frm_after/`。同包另有文字
.FRM 6 支與 .MAK/.BAS（真專案檔，可作 MAK/FRM 格式對照，
本輪未用於改匯出格式）。

## 3. Tier B / 表單

- Tier B：新盲測 19 支 GUESS occ 268（TABLE_DISPATCH 113、
  STR_REGISTER 31、VARIANT_UNARY 18、DISPATCH_94 14、
  RUNTIME_STMT_AL61 13、INT_BINOP 12、DISPATCH_86 11 等），
  另 unknown 104、family 103。本輪未取得新 handler 證據
  定案任何一類，不以推定灌 restored；分類清單供下輪
  逐類攻（優先 TABLE_DISPATCH/unknown 的 WinFin28、
  SuperClock13 集中樣本）。
- 表單重疊/溢出：本路修法不觸繪製/幾何（exe 記錄
  name_len=0 路徑不變），147 支 census 表單/控制項數
  修前修後全同（1,262 表單、23,486 控制項、生成名 56）。
  重疊 2,062/溢出 3.51%（v22 B 路 92 支口徑）本輪未重測，
  不宣稱下降；未調模型。

## 4. 新盲測 19 支（先 v22 本體盲測，後修通用缺口）

選樣：archive.org，NE import 驗版本，exe SHA-256 不在
既有盤點 633 hash/159 archive ID 內（`existing_inventory.json`，
全目錄掃描）。VB1 單品稀少，取 630 合輯未用內層
（試取 145 個內層 zip，VB1 命中率低，排除清單 136 項在
`sources.json`）。入選 VB1 6/VB2 6/VB3 7：

| 樣本 | 版 | restored | desync |
|---|---|---|---|
| RolleZ_Dice / ClickIt / PokerMat / AceyDucy / FirstMate / KidPlay_MidPlay2 | VB1 | 131/209、329/452、1,137/1,269、165/227、1,188/1,525、155/188（合計 80.23%，epilogue 新口徑） | 0 |
| Quick10 / DancinBears / StartupSwapper201 / WinFin28 / CapacitorCalc / Trasher10 | VB2 | 合計 6,245/6,568＝95.08% | 0 |
| CapClock25 / SuperClock13 / PrClip / TemplateLauncher15 / VidSwitch14 / HotButton / WinPass11 | VB3 | 合計 3,691/3,969＝93.00% | 0 |
| **合計 19** | | **13,041/14,407＝90.52%** | **0** |

修後同值（本路修法在命名/匯出/散裝層，restored 不變，
逐支相同，`blind_before.json`/`blind_after.json`）。
parse_error 1（FirstMate，VB1）。通用缺口即 §2 散裝名稱
欄與 §1.2 符號變體，皆已修；盲測本身未暴露 desync/
operand 缺口。

## 5. 交付物與測試

- `vb1_decoder.py` 副本、`vb_decoder_v23_e.patch`（218 行，
  diff 對 v22 基線）、`apply_patch.py`＋`apply_patch2.py`
  （基線重跑逐位相同，已驗 REPRO_OK）。
- `sources.json`（19 支來源/zip/exe bytes+SHA-256/NE import、
  散裝 FRM 4 支、排除 136 項）、`census_before/after.json`、
  `blind_before/after.json`、`probe_unresolved.log`、
  `loose_frm_before/after/`。
- 回歸：`test_decoder.py`（路徑調整後於副本跑）**254 PASS、
  ALL PASS**（`test_decoder.log`）。147 支 census errors 0、
  export errors 0、desync 0。GUI 未改（共用 `_fp_*` 段
  記錄名稱欄為新增欄位，GUI 同步整合時需確認相容）。

## 6. 未解

1. VB1 未命名程序 9、參數 25、Declare 參數 93（跨模組
   symbase 對應未證實）。
2. 散裝 FRM 模組段（程序/符號）未解碼；VB2 散裝真檔
   未取得（本輪 VB3/VB1 各 2 支，VB2 同格式推定）。
3. 匯出未真名：prop64/66/98 語意、VBX 屬性名全表
   （MhCardDeck/SSRibbon 等）、Menu pid6/7（VB2/3）、
   VB1 圖片遺失 41。
4. Tier B GUESS 長尾（§3 分類）、表單重疊/溢出未重測。
5. IDE 可開、FRX StdPicture 序列化仍未實測（沿 v22）。
