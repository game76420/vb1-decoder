# VB 解碼器第四十輪 F 路：新盲測 21 支（含 VB4，v39 本體量測）

日期：2026-12-31。工作目錄 `work_v40/f_blind/`。盲測先用 v39 本體
（`work_v40/backup_v39_decoder.py` SHA-256 `bdb7b3ec…a9cc`，與根目錄
`vb1_decoder.py` 相同）量測，**未改主程式、未改版號**；發現一個通用
bug（N1 零控制項 VB4 表單整張丟棄），副本修法附 `vb1_decoder_patch.py`
＋`patch_decoder.diff`（相對 backup_v39），供整合裁決。樣本/runtime
只靜態分析、絕不執行、不打包、不上傳；來源全登記 `sources.json`
（selected 21、excluded 4,798 exe 項）。交付：`blind_before.json/.log`、
`probe_blind.json/.log`、`sources.json`、`verify_selected.log`、
`patch_decoder.diff`、樣本 `samples/`（含未選候選，整合量化用
selected 路徑即可）。

## 結論先行

1. **新盲測 21 支**（VB1 4／VB2 5／VB3 6／VB4 6）。exe SHA-256 不在
   既有 20,300 hash 盤點（v39 盤點＋v39 f_blind 試取/已選＋work_v39
   其他路＋work_v40 其他路啟動時狀態，`inventory.py`）、basename 不在
   既有語料、archive ID 不在歷輪已用 17,412 ID（CD 內層樣本另排除
   inner630 已用 inner zip basename）；21 支 zip/exe hash、NE import
   版本逐支複驗（`verify_selected.log` ALL OK）。
2. VB1–VB3（15 支）v39 本體 restored **38,815/41,305＝93.97%**、
   **desync 0**、表單 80、控制項 1,898、parse_error **6**（全 DW8000）、
   unknown（敘述 reason）**9**、family（敘述 reason）**163**、
   comment_only 701。低於 v39 盲測 98.50% 主因兩支大程式：
   WINGEN（VB3，33,254 敘述佔 VB1–3 分母 80%，call_indirect/
   call_unresolved 1,453）與 VLIBVB（VB2 family 123/312）；
   其餘 13 支多在 98–100%（VB1 除外，見分版）。
3. 分版：VB1 **83.07%**（3,426/4,124，comment_only 696 全佔未還原
   主體，高於語料 VB1 81.15%）、VB2 **97.21%**（3,343/3,439，
   family 163 全在 VLIBVB 123＋FIGURPIC 40）、VB3 **94.97%**
   （32,046/33,742；扣 WINGEN 後其餘 5 支 488/488＝100%，
   SA_SETUP 無程序敘述不計分母，見 K6）。
4. VB4 16-bit（6 支，另列分母不混敘述口徑）：辨識 **6/6**
   （NE import VB40016 證實、scan vb_version=4）、表單 **12/15**
   （_IID_ 15；缺 3＝CTR-TEXT 零控制項表單整張丟棄 N1＋ADDIN2
   兩個 class module 名列 iid_forms，見 N2）、控制項 **155 全命名**、
   幾何 128、caption 87、選單 23、表單 caption 11/12、表單幾何
   12/12、圖片 5、字串字面值 814、公開成員 7、Declare 完整
   name+dll **120/123**、匯出 6/6、未知類別 0xff 控制項 15（全 SAMS
   13＋MCI 1＋其餘 1，見 blind_before class_census）；
   程序 thunk 131、resolved **124（94.7%）**、unresolved 7（全 SAMS）、
   desync 程序 **0**；token 6,994、proven-oplen **6,994（100%）**、
   inferred 0（runtime-live 口徑，VB40016.DLL 靜態讀取）；
   語意證實 5,187（74.2%）/推定 1,581/未知 226；偽 Basic restored
   **32/175（18.3%，BOS 切分嚴口徑）**；描述子 131（證實匹配 89/
   推定 30/歧義 12）、事件綁定 58/59（命名證實 37）、屬性串流
   整鏈 134/167、props 命名 646/725、partial 表單 0。
   注意多樣性：VB4 6 支中 5 支來自同一本書附 CD（VB4 Unleashed
   章節範例，8–19KB 小程式）＋SAMS 為同書大範例、MIDIIN1 來自
   Multimedia Adventure；非 shareware 實務程式，整合計數請明標，
   勿當 6 個獨立實務程式灌水（VB4 shareware 密度見 §1）。

## 1. 選樣

盤點（`inventory.py`）：hash 20,300、archive ID 17,412、inner630 628。
來源池查詢（`search_pools*.py/.log`）：歷輪 *_ZIP 池基本枯竭，殘餘
zip9194_idasc 未用 195、zip9598_idasc 99；新角度 iddotzip9196
（identifier `*.ZIP` 點號鏡像）未用 489、idexe9196（`*_EXE`）425、
idvb9598 66、zip9900vb 51、desc16bitvb 47、descvb4all 28 等。
試取批次（量測前定案，pool 不足於量測前追加並登記）：
zip9194_idasc 195＋zip9598_idasc 99＋iddotzip9196 489
（idexe9196 試取中 OOM 被 kill、約 69 筆已下載但無 candidates
檔，未入 pool，明標）＋針對性小池 11 個（idvb9598/zip9900vb/
desc16bitvb/descvb4all/subjvb9598/iddotexe9196/descvb30/
titlevb9598/descvbrun/collwin3all/vbtitle9198）→ 此時 pool
distinct VB1 2／VB2 0／VB3 7／VB4 0，VB2/VB4 密度枯竭 →
追加 **CD 內層來源**（新來源型態，量測前定案）：archive.org CICA
shareware CD ISO 經 IA view-archive 內層 URL 下載單一 inner zip
（不下載整片 ISO，`fetch_cd.py`；inner zip 路徑排序、排除
inner630 basename、stride 切片）：cica199603d1 stride3/off0 551、
cica199702d1 全 553、cica199702d2 全、cica199608d1 stride2/off0
457、cica199603d2 stride3/off0 455 → VB1/VB2/VB3 pool 大幅補足，
但 **VB4 在 5 片 CICA CD 共約 2,000 inner zip 中 fresh hits 0**
（VB4 16-bit shareware 密度近乎零，開發者多編 32-bit）→ 再追加
**VB4 書籍附 CD 內層 exe 全取**（`fetch_cd_exe.py`）：vb4ultimate
（VB4 fresh 0，範例多 VB3 編譯）、vb4unleashed（VB4 fresh 14）、
vb4multimedia（VB4 fresh 2 distinct）。共試取 3,981 筆候選
（`candidates_*.json` 22 檔、`fetch_*.log`）。
選樣規則量測前定案（`make_sources.py`）：fresh hash、basename
未見、distinct zip+basename 取最大 exe、非 installer
（SETUP/INSTALL/UNINSTAL/PATCH 前綴）、競品/runtime 排除、
exe≤2MB、每版依 exe bytes 排序等距取樣、VB4 表單名集合
Jaccard≥0.8 同族跳過（v39 N4 教訓，本批未觸發）；
pool distinct VB1 9／VB2 10／VB3 205／VB4 15
（`pool_check4.log`），配額 VB1×4/VB2×5/VB3×6/VB4×6＝21。
VB1 本批不再枯竭（CD 內層補足），但 VB4 只能靠書籍範例 CD，
實務程式來源枯竭明標。

| 樣本 | 版 | v39 restored | desync | 來源 |
|---|---|---|---|---|
| DDEUTIL | VB1 | 56/72 77.78% | 0 | CICA 1996-03 d2 disc2/programr/vbasic/ddeuti.zip |
| LASERLBL | VB1 | 574/673 85.29% | 0 | LSRLBL.ZIP |
| DW8000 | VB1 | 721/957 75.34% | 0 | CICA 1996-03 d1 disc1/sounds/dw8000.zip |
| NMR | VB1 | 2075/2422 85.67% | 0 | CICA 1996-03 d1 disc1/misc/nmr_an.zip |
| VBSOURCE | VB2 | 26/26 100% | 0 | CICA 1996-03 d1 disc1/util/netwx100.zip |
| QWIKDEMO | VB2 | 240/242 99.17% | 0 | Ultimate VB4 CD DEMOS/…/QWIKDEMO.EXE |
| POCPOKER | VB2 | 302/302 100% | 0 | CICA 1996-03 d1 disc1/games/ppoker11.zip |
| VLIBVB | VB2 | 263/312 84.29% | 0 | CICA 1996-03 d2 disc2/programr/vlib250.zip |
| FIGURPIC | VB2 | 2512/2557 98.24% | 0 | CICA 1996-03 d1 disc1/games/figurpic.zip |
| SA_SETUP | VB3 | —（無程序） | — | VB4 Unleashed CD MABRY/…/SA_SETUP.EXE |
| BLSAMPLE | VB3 | 45/45 100% | 0 | VB4 Unleashed CD MABRY/…/BLSAMPLE.EXE |
| WEB | VB3 | 294/294 100% | 0 | CICA 1996-03 d2 disc2/winsock/webindx2.zip |
| togtest | VB3 | 136/136 100% | 0 | CICA 1996-03 d2 disc2/programr/vbasic/togvb20.zip |
| SPRITE1 | VB3 | 13/13 100% | 0 | VB4 Multimedia CD VBMAGIC/OLDBOOK/SPRITE1.EXE |
| WINGEN | VB3 | 31558/33254 94.90% | 0 | CICA 1996-03 d2 disc2/pim/wgnupdt4.zip |
| CTR-TEXT | VB4 | 表單 0/1、控制項 0 | 0 | VB4 Unleashed CD SOURCE/CHAP12/CTR-TEXT.EXE |
| LONGDISS | VB4 | 表單 1/1、控制項 11 | 0 | VB4 Unleashed CD SOURCE/CHAP09/…/LONGDISS.EXE |
| MIDIIN1 | VB4 | 表單 1/1、控制項 4 | 0 | VB4 Multimedia CD VBMAGIC/MIDIIN1/MIDIIN1.EXE |
| ADDIN2 | VB4 | 表單 1/3、控制項 2 | 0 | VB4 Unleashed CD SOURCE/CHAP17/ADDIN2.EXE |
| MCI | VB4 | 表單 1/1、控制項 7 | 0 | VB4 Unleashed CD SOURCE/CHAP09/CDPLYR/MCI.EXE |
| SAMS | VB4 | 表單 8/8、控制項 131 | 0 | VB4 Unleashed CD SOURCE/CHAP35/SAMS.EXE |
| **合計 VB1–3** | | **38,815/41,305 93.97%** | **0** | 表單 80／控制項 1,898／perr 6 |
| **合計 VB4** | | **表單 12/15、控制項 155、token 6,994/6,994** | **0** | 匯出 6/6、Declare 120/123 |

量測單跑完成（`blind_before.json/.log`，約 14.5 分鐘；NMR/WINGEN
analyze 各數分鐘，見 N5 效能問題）。

## 2. 量化明細（blind_before.json、probe_blind.json）

敘述 reason（VB1–3 全 15）：call_indirect_unresolved 1,133＋
call_unresolved 320（全 WINGEN）、comment_only 701（VB1 696：
NMR 345、DW8000 236、LASERLBL 99、DDEUTIL 16；VB2 2、VB3 3）、
bare_residual_unconsumed 193（全 WINGEN）、family 163（全 VB2：
VLIBVB 123、FIGURPIC 40）、underflow:mid 13、expr_operand_lost 9、
unknown 9（FIGURPIC 3、WINGEN 6）、underflow:call_arg 4、
exit_ambiguous 3、underflow:array_desc_base 3、underflow:binop 3、
spurious_literal 3、partial_unrestored 2、bare_var_ident 2。

指令層普查（probe，與敘述 reason 口徑不同）：unknown 指令
VB1 4（NMR 單一 proc 尾段連續 4 個垃圾 token 0x6b18/0xe036/
0xd318/0x7a0a，形態像局部錯位、desync 未觸發）、VB2 3
（FIGURPIC 0x27a8×3）、VB3 6（WINGEN 0x05a9×4、0x0706×2）；
family 指令 VB1 94（CTRL_FAMILY 0x29a2×24、RUNTIME_FN_FAMILY
0x484b×16 等，多已渲染、敘述 reason 為 0）、VB2 163（與敘述
family 同數：CALL/LOCAL_FAMILY **0x5b34×123 全 VLIBVB**、
0x5faf×20、ARRAY_FAMILY 0x01bd×14/0x06e5×6 全 FIGURPIC）、
VB3 0。desync 15 支全 0。

VB4 明細：class 普查 Label 48、TextBox 28、CommandButton 23、
Menu 23、未知 0xff 15、Data 8、PictureBox 3、ComboBox 2、
Image 2、ListBox 1、Timer 1、Line 1。控制項幾何缺 27
（Menu/Timer 無幾何為正常、0xff 類別幾何推定）、caption 缺 68。
p-code segment 10 個 79,124 B。SAMS project_name None
（其餘 5 支有值）；MCI Declare 候選 112 幾乎全定案
（CD 播放器範例大量 Declare），SAMS Declare 0。

## 3. 根因分類清單

### 已知長尾（v39 已明標，本批再現）
- K1 VB1 comment_only 696（83.07% 主因）：語料 VB1 81.15% 同型。
- K2 VB2 CALL/LOCAL_FAMILY 0x5b34：v39 盲測 ONETOUCH 同 token
  ×7，本批 VLIBVB ×123 密度爆發（ctx 固定 PUSH_DOUBLE 後、
  CALL_DESC 前，函式庫型程式），VLIBVB 未還原 49 敘述全由此
  family 構成（123 指令），佔 VB2 未還原 96 的一半；
  建議 c_tail 優先以 handler kind 入口法查此 token。
- K3 VB2 ARRAY_FAMILY 20（FIGURPIC 0x01bd/0x06e5）：v39
  ARRAY_FAMILY 同族、token 不同。
- K4 WINGEN call_indirect/call_unresolved 1,453＋bare_residual
  193：大型 VB3 程式（1.4MB、2,577 procs）間接呼叫長尾，
  佔本批 VB1–3 未還原 2,490 的 66%；非新 opcode
  （unknown 指令僅 6）。
- K5 VB4 程序名/簽名未解、0xff 類別 15、屬性未命名 79、
  描述子歧義 12、unresolved thunk 7（SAMS）：v39 未解清單原樣。
- K6 SA_SETUP 表單 1/控制項 6 但 modules/procs 0、totals 無
  pseudo 欄位（量測記 None、agg 以 0 計）：form-only stub，
  非錯誤，敘述分母勿誤讀；整合 quant 若直接取 totals
  pseudo_* 需防 KeyError/None。
- K7 DW8000 parse_error 6（控制項 appearance 解析失敗）：
  本批唯一 parse_error 來源，VB1 表單長尾。

### 新問題／本批新證據
- **N1（優先，附 patch）VB4 零控制項表單整張被丟棄**：
  CTR-TEXT Form1 ffcc2d blob 存在、head 可驗證（name/caption/
  幾何俱全），但 record-list 為空（`_fp_parse_vb23_record_list`
  回 recs=[]、anoms=[]、actual-end=1），`_vb4_parse_form_blob`
  因 `if not recs: return None` 整張丟棄，表單 0/1、控制項 0。
  v39 N1 partial 保留修法只涵蓋 anomaly 且有 recs 的情況。
  副本修法（`patch_decoder.diff`）：`if not recs and anoms`
  才回 None，零控制項且無 anomaly 時走 head 驗證保留表單
  （partial 明標，因 actual-end=1 不在 2..3）。副本實測：
  CTR-TEXT 表單 0→1，其餘 5 支 VB4 表單/控制項數不變。
  未跑全語料回歸，整合套用前請跑 quant 對照（預期僅新增
  零控制項表單、控制項數不變）。
- N2 VB4 iid_forms 含 class module 名：ADDIN2 iid 3 名中
  ADDINCLASS/CONNECTOR 為 class module（project.class_modules
  亦列），表單實為 1/1；以 iid 為表單分母會系統性低估含
  class module 的 VB4 程式。建議 totals 另列 iid_class_modules
  或表單分母扣除 class 名。CTR-TEXT project.class_modules
  誤列 ['Form1']（表單被丟棄後歸類推定），N1 修復後應複查。
- N3 VB2 FIGURPIC unknown token 0x27a8×3（ctx GRAPHICS_COORD
  後、BOS48 前）＋VB3 WINGEN unknown 0x05a9×4/0x0706×2：
  新 unknown token，量小，交 c_tail 普查。
- N4 NMR unknown 4 連續垃圾 token（單 proc 尾段）：desync
  未觸發、敘述計入 comment_only；局部錯位形態，量小。
- N5 analyze 效能：NMR（VB1 131KB）analyze 約 7 分鐘、
  WINGEN（VB3 1.4MB）數分鐘，faulthandler 定位 NMR 熱點在
  `_walk_from`/`walk_procs`（backup_v39 line 1069/1092）；
  全批 measure 約 14.5 分鐘、probe 約 11.7 分鐘。疑 proc
  walk 指數/重複走訪，整合 quant 若併入此二支需預留時間，
  建議 c_tail/效能路查 memoization。非正確性 bug 明標。

## 4. 給整合／後續

- 本 21 支併入語料：VB1–3 494→509 支、VB4 17→23 支
  （VB4 書籍範例多樣性明標）。整合 quant 請加 `v40blind21` 組
  （sources.json 格式同歷輪：name/exe_path/vb_version；
  category 已設 `v40blind21`；VB4 另列分母；SA_SETUP totals
  無 pseudo 欄位需防 None；NMR/WINGEN analyze 慢）。
- 優先序建議：N1 零控制項表單 patch（附 diff，先跑回歸）、
  K2 0x5b34 CALL/LOCAL_FAMILY（VLIBVB 123）、N2 iid class
  module 分母、N5 _walk_from 效能、K4 WINGEN 間接呼叫。
- 來源池尚餘：CICA CD 內層仍大量未試（1996-03 d1/d2 stride
  其餘 offset、1993/1994 CICA、Simtel CD、其他 shareware CD
  inner zip）、iddotzipall 未用 2,854、zip1999/2000 未用
  約 4,613、subjwin31 未用 1,521、idwin31 549、idexe9196
  未完成（OOM，約 356 未試）。下一批盲測建議續用 CD 內層
  （VB1/VB2/VB3 密度證實）＋VB4 書籍/範例 CD 或 Power Pack
  .bin（IA view-archive 不支援 .bin，需另行解析）；VB4
  shareware 實務程式在 CICA 5 片約 2,000 inner zip 中為 0，
  配額維持須靠範例型來源並明標。
