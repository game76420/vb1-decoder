# VB 解碼器第三十九輪 F 路：新盲測 21 支（含 VB4，v38 本體量測）

日期：2026-12-31。工作目錄 `work_v39/f_blind/`。本路只做盲測
選樣與 v38 本體量測，**未改主程式**（根目錄 `vb1_decoder.py`
SHA-256 `ec398775…090a`，與 `backup_v38_decoder.py` 相同；
修法建議只寫本報告）。樣本/runtime 只靜態分析、絕不執行、
不打包、不上傳；來源全登記 `sources.json`（selected 21、
excluded 6,074 exe 項）。交付：`blind_before.json/.log`、
`probe_blind.json/.log`、`probe_vb4_forms.json/.log`、
`sources.json`、樣本 `samples/<archive_id>/`（含未選候選，
約 4.7GB，整合量化用 selected 路徑即可）。

## 結論先行

1. **新盲測 21 支**（VB1 2／VB2 7／VB3 6／VB4 6；VB1 不足
   原因見 §1，不放寬 basename 未見規則，配額改 VB2/VB3 補足
   至 21）。exe SHA-256 不在既有 15,612 hash 盤點、basename
   不在既有語料、archive ID 不在歷輪已用 13,143 ID；21 支
   zip/exe hash、NE import 版本逐支複驗（`verify_selected.log`
   ALL OK）。
2. VB1–VB3（15 支）v38 本體 restored
   **13,701/13,917＝98.45%**、**desync 0**、表單 83、
   控制項 1,771、parse_error **0**、unknown（敘述 reason）
   **0**、family（敘述 reason）**44**、comment_only 143。
   對照 v38 盲測 92.32%/desync 1，本批無 desync、無
   unknown 指令；低分全在 VB1 comment_only 長尾。
3. 分版：VB1 **69.51%**（326/469，comment_only 143 全佔
   未還原）、VB2 **99.32%**（9,957/10,025，family 44）、
   VB3 **99.85%**（3,418/3,423）。VB2 略低於語料 99.79%
   主因 ONETOUCH/THUNKVB family；VB3 與語料 99.83% 相當。
4. VB4 16-bit（6 支，另列分母不混敘述口徑）：辨識 **6/6**
   （NE import VB40016 證實、scan vb_version=4）、表單
   **56/63**（_IID_ 63、ffcc2d 原始 blob 亦 63，缺 7 張
   見根因 N1）、控制項 **676 全命名**、幾何 666、
   caption 443、選單 4、表單 caption 52/56、表單幾何
   56/56、字串字面值 2,743、公開成員 84、Declare 候選
   50（推定）、匯出 6/6、未知類別 0xff 控制項 4；
   **p-code 敘述 0% 未解**（已知，desync/unknown/family
   token 不適用、不填 0 冒充）。

## 1. 選樣

盤點（`inventory.py`）：v38 e_blind 盤點＋掃 work_v38 全體
（含 e_blind 已試取、f_vb4 11 支）＋work_v39 其他路啟動時
狀態＝hash 15,612、archive ID 13,143。來源池未用數
（`search_pools.log`）：zip9294b 500、ziploweronly9194b
422、zip9596 1,456、zip97_98 354，其餘 VB 密度池枯竭；
新池 zip8991 未用 55、descvb40016 5（CD 映像）、
zipwin9194 22、subjvb9194 6、idvb9194 29、id16zip9597 23。
試取批次（量測前定案，pool 不足於量測前追加並登記）：
zip8991 全取 55＋zip9294b 全取 500＋ziploweronly9194b
全取 422＋zip9596 off0/stride2 728＋zip97_98 全取 354
＋zipwin9194 22＋subjvb9194 6＋idvb9194 29（此時 pool
distinct VB1 2／VB2 8／VB3 41／VB4 3）→ 追加 zip9596
off1/stride2 728＋id16zip9597 23＋descvb49596 2
（VB4 6、VB1 仍 2）→ 再追加新查詢 zip9194lower2 未試
770＋zip9596lower 未試 651（`EXCLUDE_TRIED=1`，
archive.org wildcard 查詢回傳集與歷輪快照不同，確為
未試 ID）。共試取 4,290 筆候選（唯一 archive ID 4,269，
`candidates_*.json` 13 檔、`fetch_batch*.log`；錯誤 145
筆多為 no small zip）。**VB1 pool distinct 始終只有 2**
（TIDALWAV/HCALC；另 4 支 fresh hash 因 basename 已見
排除：ARCSHELL/MCLOCK/Measure/TTINSTAL），VB1 密度
枯竭明標，不放寬規則，配額改 VB1×2/VB2×7/VB3×6/VB4×6。
選樣規則量測前定案（`make_sources.py`）：fresh hash、
basename 未見、distinct zip+basename 取最大 exe、非
installer（SETUP/INSTALL/UNINSTAL/PATCH 前綴）、競品/
runtime 排除、exe≤2MB、每版依 exe bytes 排序等距取樣
（pool distinct VB1 2／VB2 10／VB3 104／VB4 8，
`pool_check_final.log`）。

| 樣本 | 版 | v38 restored | desync | 來源 |
|---|---|---|---|---|
| TIDALWAV | VB1 | 31/52 59.62% | 0 | TIDALWAV_ZIP |
| HCALC | VB1 | 295/417 70.74% | 0 | HCALC_ZIP |
| THUNKVB | VB2 | 109/123 88.62% | 0 | WTJ208_ZIP |
| RNDSETUP | VB2 | 312/312 100% | 0 | RNDTASK1_ZIP |
| SEEDEE | VB2 | 225/227 99.12% | 0 | SEEDEE10_ZIP |
| TREKDEMO | VB2 | 392/392 100% | 0 | TREKDEMO_ZIP |
| ONETOUCH | VB2 | 1442/1477 97.63% | 0 | OT170_ZIP |
| NAVSIM | VB2 | 1110/1123 98.84% | 0 | NAVSIM2_ZIP |
| GLVIDEO | VB2 | 6367/6371 99.94% | 0 | GLVIDEO_ZIP |
| MailQuot | VB3 | 38/38 100% | 0 | MAILQT10_ZIP |
| AIRPORT | VB3 | 291/293 99.32% | 0 | AIRPORT_ZIP |
| ARF32 | VB3 | 1171/1172 99.91% | 0 | ARF32_ZIP |
| 1STALERT | VB3 | 213/213 100% | 0 | 1STALERT_ZIP |
| NUMGAME | VB3 | 1397/1399 99.86% | 0 | NUMGAM_ZIP |
| PLAYDEMO | VB3 | 308/308 100% | 0 | PLAYDEMO_demu_zip |
| CALC1_1 | VB4 | 表單 3/3、控制項 91 | — | SCPMCC11_ZIP |
| RUNONTOP | VB4 | 表單 2/2、控制項 15 | — | RUNONTOP_ZIP |
| HIDDEN | VB4 | 表單 6/7、控制項 27 | — | SM31HIDN_ZIP |
| iqan | VB4 | 表單 15/17、控制項 181 | — | IQAN31_ZIP |
| selabd | VB4 | 表單 15/17、控制項 181 | — | SELABD31_ZIP |
| prayers | VB4 | 表單 15/17、控制項 181 | — | PRAY31_ZIP |
| **合計 VB1–3** | | **13,701/13,917 98.45%** | **0** | 表單 83／控制項 1,771／perr 0 |
| **合計 VB4** | | **表單 56/63、控制項 676** | p-code 未解 | 匯出 6/6 |

量測分塊執行（`blind_chunk_*.json`，單跑逾時；合併
`blind_before.json/.log`，與單跑同口徑）。注意 VB4
iqan/selabd/prayers 為同族變體（表單名/控制項數/
缺表單完全相同，HIDDEN 為其子集），basename 不同故
選樣未擋下；VB4 實質多樣性約 3–4 個程式，整合計數
請明標，勿當 6 個獨立程式灌水。

## 2. 量化明細（blind_before.json、probe_blind.json）

敘述 reason（VB1–3 全 15）：comment_only 143（全 VB1：
HCALC 122、TIDALWAV 21）、family 44（全 VB2：ONETOUCH
30、THUNKVB 14）、bare_residual_unconsumed 13（NAVSIM
11、AIRPORT 2）、explicit:DISPATCH_126_GUESS 8（NAVSIM）、
GRAPHICS_ARC_FRAME_GUESS 4（ONETOUCH）、exit_ambiguous
4（GLVIDEO）、DISPATCH_26_GUESS 3（ONETOUCH 2、SEEDEE
1）、call_indirect_unresolved 2（NUMGAME）、
expr_operand_lost 1（SEEDEE）、PRINT_ITEM_GUESS 1
（ONETOUCH）、FAR_STUB_GUESS 1（ARF32）。unknown
reason 0。partial 計數與 reason 口徑不同勿混加
（ONETOUCH partial 35、THUNKVB 14、NAVSIM 13）。

指令層普查（probe，與敘述 reason 口徑不同）：unknown
指令 VB1/VB2/VB3 皆 **0**；family 指令 VB1 7
（TIDALWAV LOAD_ADDR_FAMILY 0x284a×2、HCALC
RUNTIME_FAMILY 0x30bf×2/0x30d2/0x30e3、STORE_FAMILY
0x2670；敘述 reason 為 0，多已渲染）、VB2 44（與敘述
family 同數：ONETOUCH BRANCH/FOR_FAMILY 0x1182×18、
CALL/LOCAL_FAMILY 0x5b34×7/0x509f/0x50a6、ARRAY_FAMILY
0x0e85×2/0x0ed6；THUNKVB ARRAY_FAMILY 0x0720×12/
0x0ed6×2）、VB3 0。desync 15 支全 0。

VB4 明細：class 普查 Label 244、CommandButton 200、
TextBox 74、Frame 55、OptionButton 40、ComboBox 31、
ListBox 8、PictureBox 5、Menu 4、未知 0xff 4、CheckBox
3、Line 3、Data 3、Timer 2。控制項幾何缺 10（Menu/
Timer 無幾何為正常）、caption 缺 233（多 Label/TextBox
型式未提取或本無 caption，不全是錯誤）。p-code
segment 20 個 272,868 B。CALC1_1 project_name 誤判
`vbKeyF15`（TYPELIB 名稱分類推定已知限制）。

## 3. 根因分類清單

### 已知長尾（v38 已明標，本批再現）
- K1 VB1 comment_only 143（69.51% 主因）：VB1 敘述
  還原長尾，語料 VB1 81.17% 同型；本批 2 支皆小程式，
  分母小、比例更低。
- K2 VB2 ARRAY_FAMILY 17（0x0720/0x0ed6/0x0e85）：
  v38 盲測 ARRAY_FAMILY 25 同族，kind 入口/鏈首未標
  形態延續。
- K3 explicit GUESS 群（DISPATCH_26/126、GRAPHICS_ARC_
  FRAME、PRINT_ITEM、FAR_STUB 共 17）：Tier B 明標
  不計 restored，既有口徑。
- K4 bare_residual 13、exit_ambiguous 4、expr_operand_
  lost 1、call_indirect 2：既有 reason 長尾。
- K5 VB4 p-code 敘述 0%、OCX class 255（4 控制項）、
  完整屬性 propmap、FRX 圖片（pictures 0）、project
  名/公開成員歸屬推定、Declare 候選推定：v38 F 路
  未解清單原樣。
- K6 MailQuot 表單 0/控制項 0（模組型程式，38 敘述
  100%）：非錯誤，表單分母勿誤讀。

### 新問題／本批新證據
- **N1（優先）VB4 主表單整張被丟棄 7/63**：HIDDEN
  frmMain、iqan/selabd/prayers frmMain+frmRegister 的
  ffcc2d blob 存在（raw 計數＝_IID_ 63），但
  `_vb4_parse_form_blob` 因 record-list anomaly 整張
  回 None（`probe_vb4_forms.log`）。拒絕點形態：
  frmMain 在 Menu 記錄（mnuFile，class 0x13）後出現
  `03 02 22 00 00 80 0f/13 01 00 07 00 mnuMain 00 13…`
  記錄頭變體，現行文法把 03 當 pop 前綴條件不合
  （blob[i+5]=0x80≠0）後誤讀 ln=8706/idx=128 觸發
  range anomaly；frmRegister 在 `03 03 01 00 00 06
  0b 00 lblRegister 00 01…` 記錄頭變體誤讀 ln=1。
  v38 VB4 11 支 anomalies 0 未見此型。修法建議
  （交 VB4 路/整合，不在本路 patch）：① record-list
  文法加 03 前綴＋flag 0x80 選單記錄/03 03 記錄頭
  變體（以 mnuMain/lblRegister 名稱錨點驗證）；
  ② 或至少 `_vb4_parse_form_blob` anomaly 時保留
  已解析 records 部分表單，不要整張丟棄（frmMain
  已解析 21/29 records）。影響：主表單（選單所在）
  缺失，控制項/選單計數系統性低估。
- N2 VB2 ONETOUCH family 新 token 群：BRANCH/FOR_
  FAMILY 0x1182×18（ctx IF_FALSE/LOAD_LOCAL_LONG 後、
  FPU_SAVE 前）、CALL/LOCAL_FAMILY 0x5b34×7；
  v38 盲測 family token 無此二者，單支佔 VB2 未還原
  近半，建議 c_tail 以 handler kind 入口法查。
- N3 THUNKVB 88.62%（family 14/123）：thunk/陣列
  工具型小程式 ARRAY_FAMILY 密度高，0x0720×12
  ctx 固定 PUSH_0/PUSH_0B 後 CALL_DESC。
- N4 VB4 同族變體重複（iqan/selabd/prayers/HIDDEN）：
  選樣 distinct 規則（zip+basename）擋不住同族改名，
  下批 VB4 選樣建議加表單名集合相似度排除；本批
  整合請明標有效多樣性。

## 4. 給整合／後續

- 本 21 支併入語料：VB1–3 479→494 支、VB4 11→17 支
  （同族變體明標）。整合 quant 請加 `v39blind21` 組
  （sources.json 格式同歷輪：name/exe_path/vb_version；
  category 已設 `v39blind21`；VB4 另列分母）。
- 優先序建議：N1 VB4 主表單記錄頭變體（7/63 表單、
  影響所有含選單主表單的 VB4 程式）、N2 ONETOUCH
  0x1182/0x5b34、K2 ARRAY_FAMILY 0x0720、NAVSIM
  bare_residual 11。
- 來源池尚餘：VB1/VB2 密度池基本枯竭（本批試取
  4,269 ID，VB1 distinct 2）；未試僅 descvb40016 CD
  映像 5、vbtitle9198 9（多 VB5/6）、collwin3all 9、
  descvbrun 38（多 CD）、zip9194upper2 與 lower2
  大量重疊未單獨試。下一批盲測須靠新來源
  （非 archive.org *_ZIP 池）或放寬 basename 規則
  並明標，否則 VB1 配額無法維持。
