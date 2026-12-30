# VB 解碼器第三十三輪 D 路：新盲測／回歸量化

日期：2026-12-30。工作目錄 `work_v33/d_blind/`，只改副本
`vb1_decoder.py`（SHA-256 `a7c19ea9…78be`），根目錄 v32 本體
未改（SHA-256 `0361dcad…4d16e`，與 `backup_v32_decoder.py`
相同）。修法以 `patch_decoder.diff`（86 行，相對 backup_v32，
`apply_patch.py` 套回基線逐位相同已驗 PATCH_REPRO_OK；
`apply_edits.py` 錨點編輯亦可重現副本）交付。樣本/runtime
只靜態分析、絕不執行、不打包、不上傳公開包；來源全登記
`sources.json`。競品只學公開宣稱，未拆核心、未找破解。

## 結論先行

1. **新盲測 21 支**（VB1 7／VB2 7／VB3 7，exe SHA-256 不在
   既有 6,639 hash 盤點內、exe basename 不在既有語料、
   archive ID 不在歷輪已用 4,755 ID 內）：v32 本體 restored
   **16,127/17,627＝91.49%**、**desync 0**、表單 97、
   控制項 1,585、parse_error 5、unknown 11、family 26。
   VB1 占比高（6,944/17,627 敘述、comment_only 1,382）
   拉低總率，分版 VB1 79.75%／VB2 98.91%／VB3 99.33%。
2. **缺口已修**：VB3 NEXT_SINGLE kind 入口（0x1D60，
   operand 2→4，原 LOCAL_CLEANUP_B 標籤更正）、NEXT_LONG
   kind 入口（0x1D05，operand 4）、VARIANT_FIX_B
   （0x4744，型別表 470C，NEG/ABS/INT 同族）、
   VARIANT_XOR 入口（0x4290，落入 4293 本體）、HEX_FN
   （0x74EE，dispatch id184 同 VB2 定案）、ENVIRON_FN
   （0x52A9，dispatch id8，原 DISPATCH_8_GUESS 升級）；
   VB2 INT_TO_SINGLE（0x0E88，同 VB3 同址）、NEXT_SINGLE
   code 入口（0x1D49）、NEG_LONG（0x3929）、POINT_FN／
   MARK_POINT_B（0x2A1A／0x4000）。修後
   **16,160/17,627＝91.68%**（restored +33）、desync
   **0**、unknown **11→2**、family **26→0**、
   DISPATCH_8_GUESS 10→0。DIGITIZE 97.15→98.02%、
   EMAIL 99.60→99.96%、SSAIRBUS 98.94→99.35%、
   PWBROWSE 98.73→99.36%、SCHNEEM 99.62→99.81%、
   CP_TAPE 98.44→98.61%。
3. **quant 腳本已備並全量跑修後**：`quant_v33.py <decoder>
   <out.json>` 跑 353＋新 21＝**374 支**（plan 已驗 374，
   VB1 124／VB2 123／VB3 127），agg 含 all185…all374、
   blind25–33 及各版別與歷輪組。既有 353 逐支對照 v32
   整合 `work_v32/quant_v32.json`（v32 本體同口徑）
   **退步 0 支**（見 §4）。

## 1. 新盲測選樣與量化

選樣：archive.org `description:(VBRUN300)` 未用全取
（114 支）＋`"VBRUN100.DLL"`／`"Visual Basic 2"`／
`"Visual Basic 3"` 未用全取（2＋2＋3 支）＋
`*_ZIP` 1991–1992 池（未用 967 支）stride 0–1/4
（兩批）＋`*_ZIP` 1992–1994 無 title 過濾池（未用
4,443 支）stride 0–1/10（兩批；第二批因第一批後 VB2
pool 僅 5 支 <7，於選樣／量測前追加），共試取 1,495 筆
候選紀錄（`candidates_*.json` 8 檔、`fetch_*.log`；另搜
reqvbrun200/vb1txt 未用 0、descvbx/vbrun300txt/zip97_98/
zip9596 池未取，`search_*.json`）。NE import 驗版本
（VBRUN100/200/300），來源 URL／archive id／zip 與 exe
bytes+SHA-256 全登記 `sources.json`（含排除 1,505 項：
non-VB 1,454、hash 已在語料 23、basename 已見 17、
installer 8、批內 dup 3）。選樣規則量測前定案
（`make_sources.py`）：fresh hash、basename 未見、
distinct zip+basename 取最大 exe、非 installer、競品工具
與 runtime 包排除、exe≤2MB、每版依 exe bytes 排序等距
取 7 支（pool distinct VB1 18／VB2 11／VB3 19）。

| 樣本 | 版 | v32 restored | 修後 restored | desync | 表單/控制項 | parse_err | 來源 |
|---|---|---|---|---|---|---|---|
| TRAN | VB1 | 14/27 51.85% | 同 | 0→0 | 1/4 | 0→0 | TRAN02_ZIP |
| TYPEVIEW | VB1 | 107/160 66.88% | 同 | 0→0 | 4/31 | 0→0 | TYPEVW10_ZIP |
| TRUEVIEW | VB1 | 89/133 66.92% | 同 | 0→0 | 3/21 | 0→0 | TVIEW_ZIP |
| SOLAR | VB1 | 854/1031 82.83% | 同 | 0→0 | 5/104 | 0→0 | SOLRSZ10_ZIP |
| UNIVERSE | VB1 | 965/1153 83.69% | 同 | 0→0 | 6/102 | 0→0 | UNIV20_ZIP |
| WORDS | VB1 | 1236/1694 72.96% | 同 | 0→0 | 7/133 | 4→4 | WORDS_ZIP |
| BARS3 | VB1 | 2273/2746 82.77% | 同 | 0→0 | 11/120 | 1→1 | BARS3_ZIP |
| FCCTST | VB2 | 168/169 99.41% | 同 | 0→0 | 1/28 | 0→0 | FCC110_ZIP |
| WALLPEEP | VB2 | 408/409 99.76% | 同 | 0→0 | 3/39 | 0→0 | WALLPEEP_ZIP |
| WMF2BMP | VB2 | 298/299 99.67% | 同 | 0→0 | 2/89 | 0→0 | WMF2BMP_ZIP |
| RUMMAGE | VB2 | 325/325 100.0% | 同 | 0→0 | 4/176 | 0→0 | RUMMGE20_ZIP |
| CP_TAPE | VB2 | 567/576 98.44% | 568/576 98.61% | 0→0 | 4/41 | 0→0 | CPTAPE13_ZIP |
| DIGITIZE | VB2 | 1570/1616 97.15% | 1584/1616 98.02% | 0→0 | 7/201 | 0→0 | DIGI135_ZIP |
| QUICLICK | VB2 | 1903/1903 100.0% | 同 | 0→0 | 10/134 | 0→0 | QUICL20_ZIP |
| N-SWITCH | VB3 | 147/150 98.0% | 同 | 0→0 | 1/2 | 0→0 | NSWITCH2_ZIP |
| PWBROWSE | VB3 | 310/314 98.73% | 312/314 99.36% | 0→0 | 4/67 | 0→0 | winmag-version-browser-1.2 |
| EMAIL | VB3 | 2261/2270 99.60% | 2269/2270 99.96% | 0→0 | 10/148 | 0→0 | EMAIL300_ZIP |
| SSAIRBUS | VB3 | 1674/1692 98.94% | 1681/1692 99.35% | 0→0 | 6/62 | 0→0 | airbus-screensaver-2 |
| SCHNEEM | VB3 | 526/528 99.62% | 527/528 99.81% | 0→0 | 4/42 | 0→0 | schneemann_202310 |
| RYUSAVE | VB3 | 253/253 100.0% | 同 | 0→0 | 2/27 | 0→0 | ryusav12 |
| X-Files Screensaver | VB3 | 179/179 100.0% | 同 | 0→0 | 2/14 | 0→0 | win95_xf-them2106_202005 |
| **合計 21** | | **16,127/17,627＝91.49%** | **16,160/17,627＝91.68%** | **0→0** | **97/1,585** | **5→5** | |

分版修前→修後：VB1 5,538/6,944＝79.75%（不變，VB1
reasons 口徑未記錄、comment_only 1,382）、VB2
5,239/5,297＝98.91%→5,254/5,297＝**99.19%**、VB3
5,350/5,386＝99.33%→5,368/5,386＝**99.67%**。
表單覆蓋：97 表單、1,585 控制項。TRAN exe 4,865 B
僅 27 敘述，樣本本身敘述極少明標；RUMMAGE/QUICLICK/
RYUSAVE/X-Files Screensaver 100% 已核 reasons 空。

樣本存放：`work_v33/d_blind/samples/<archive_id 正規化>/`
（zip 原檔＋`extracted/` 解出檔，1,453 目錄約 628MB，含
未選候選；比照歷輪慣例不放主目錄根層、不打包不上傳）。
選中 21 支 exe 路徑見 `sources.json` 的 `exe_path`
（相對 ROOT，含 `category: v33blind21`）。

## 2. 系統性錯誤分類（修前 reasons）

- **desync 0、parse_error 5**（WORDS VB1 4、BARS3 VB1 1，
  本輪未動）。
- **unknown 11**：VB3 PWBROWSE 0x74EE×2、EMAIL 0x52A3×1、
  SSAIRBUS 0x4744×2＋0x0BD2/0x16BA/0x1D05/0x106E（後四者
  為 Next kind 入口 operand 目標字誤讀）、SCHNEEM
  0x4290×1；VB2 CP_TAPE 0x6993×1。修後 unknown
  **11→2**（殘 EMAIL 0x52A3、CP_TAPE 0x6993，身分未證
  不硬命名，見 §6）。
- **family 26**（VB2 DIGITIZE）：0x0E88×13、0x1D49×4、
  0x2A1A×4、0x4000×4；CP_TAPE 0x3929×1。修後 family
  **26→0**。
- **DISPATCH_8_GUESS 10**（EMAIL 0x52A9）：Environ$
  定案升級，修後 **10→0**（VB2 同 id token 0x4FDF 等
  未在本輪盲測出現，未一併升級，quant 全語料仍有
  DISPATCH_8_GUESS 15，屬 VB2 側待證）。
- **既有長尾（本輪未修，非新系統性錯誤）**：
  call_indirect_unresolved 48、partial_unrestored 24、
  underflow:array_idx 6、bare_residual_unconsumed 2、
  underflow:mid 2、spurious_literal 2、expr_operand_lost
  2、DISPATCH_26/66_GUESS、FAR_STUB_GUESS 各 1、
  VB1 未 restored 1,406（79.75%）。推定類（*_GUESS）
  不計 restored，維持 Tier B。

## 3. 修法（handler 證據，副本驗證）

證據：VBRUN200/300 handler segment 靜態反組譯
（`probe_windows.py`、`probe_windows*.log`，objdump
i8086）、盲測敘述上下文與 pseudo（`probe_ctx*.log`、
`probe_pseudo*.log`、`probe_unknown.log`、
`probe_family.log`、`probe_strings.log`）。

1. **VB3 0x1D60 NEXT_SINGLE（kind 4E 入口）**：mov
   ax,004E 落入 1D63 本體（lods frame、flds [bp+di]、
   fadds [bx]、fsts、flds limit、fcompp，尾 mov
   si,es:[si] 消費分支目標字），operand 2→4。原
   LOCAL_CLEANUP_B 標籤（v25A operand=-38 猜測）更正；
   SSAIRBUS FOR_SINGLE_SETUP frame 值與 operand 首字
   對應、目標字（0x0BD2/0x16BA）原誤讀 unknown。
   **0x1D05 NEXT_LONG_B（kind 4E 入口）**：落入 1D08
   本體，operand 4；SSAIRBUS FOR_VARIANT 後 frame 對應、
   目標字 0x106E 原誤讀 unknown。NEXT_SINGLE 渲染分支
   補入 NEXT 族（Next var）。
2. **VB3 0x4744 VARIANT_FIX_B**：pop tag、jmp 型別表
   470C，與 4720 NEG_B／472C ABS_B／4738 INT_B 同族
   同形；Single/Double 路徑 call 15A4 後符號測試截尾，
   異於 INT 地板路徑；SSAIRBUS Variant 除法後 COERCE
   存 int 語境。渲染沿用既有 VARIANT_FIX_B 分支。
3. **VB3 0x4290 VARIANT_XOR**：call 41EF 後落入 4293
   VARIANT_XOR 本體（call 4264、xor ss:[bx] 兩 word）；
   SCHNEEM Asc(Mid$(…)) Xor typed local 後 Chr$ 語境。
   binop 表既有 `Xor`。
4. **VB3 0x74EE HEX_FN**：xor ax、push ax、push bx、
   mov ax,00B8（dispatch id184）call 793F，與 VB2
   67B2/67BA Hex$ 定案同 id；PWBROWSE Asc 後存字串、
   Len=1 補 "0"、逐字元 hex 拼接語境。渲染沿用既有
   HEX_FN 分支。
5. **VB3 0x52A9 ENVIRON_FN**：dispatch id8、字串引數
   （handler 前段 pop tag cmp 8 字串 tag coerce）；
   EMAIL 八處引數皆環境變數名（EMAD/EMAH/EMAF/EMAT/
   EMAP/EMAS/EMAW/USR）、回字串與 "YES"/"INT" 比較或
   存入，Environ$ 定案，原 DISPATCH_8_GUESS 升級。
   新增渲染分支 Environ$(arg) 寬 2。
6. **VB2 0x0E88 INT_TO_SINGLE**：mov ax,006A、mov
   bx,sp、filds ss:[bx]、pop ax，與 VB3 同址定案同形；
   DIGITIZE LOAD_LOCAL_INT 後 FMUL 語境 ×13。
   **0x1D49 NEXT_SINGLE**：lods di、flds/fadds/fsts/
   fcompp 分支目標（kind 入口 1D46），operand 4 模擬
   已計；DIGITIZE LOAD_LOCAL_ADDR 後 ×4。
7. **VB2 0x3929 NEG_LONG**：pop ax/dx、jmp 3908
   neg ax／not dx／adc 無條件 Long 取負，異於 3902
   ABS_LONG 條件取負；CP_TAPE PUSH_LONG_CONST 1 後
   作 SendMessage 引數（-1）語境。新增渲染分支寬 2。
8. **VB2 0x2A1A POINT_FN／0x4000 MARK_POINT_B**：
   GFX_FRAME_OPEN＋TYPE_DESC_78 後 x/y 兩 int，結果
   Long 存入或與 QBColor(11) 比較，DIGITIZE
   Point(x,y) 語境 4 處；handler 2A1A mov di,0010
   call 21F8 圖形 helper、4000 型別表分派尾。新增
   渲染分支 Point(x, y) 寬 2，4000 為 MARK identity。

## 4. quant 全量（修後）與既有 353 無退步對照

`quant_v33.py <decoder_path> <out.json>`：v32 quant
plan353＋本路 `sources.json` 21 支＝374 支，Pool(8)
平行，agg 含 all185/all206/all227/all248/all269/
all290/all311/all332/all353/all374、blind25–33、各
版別、main31 與歷輪盲測組，每支含
restored/desync/forms/controls/parse_error/reasons。
plan 已驗證 374 支（VB1 124／VB2 123／VB3 127）。
註：quant 腳本 `all332` agg 沿用舊定義（排除
v32blind21），本輪含 v33 盲測共 353 支，勿與 v32
all332 混比；`all353` 為排除 v33blind21 的既有 353。

修後全量（`quant_after.json`，errors 0）：all374
**584,630/620,121＝94.28%**、desync **0**、表單 2,745、
控制項 50,799、parse_error 50；blind33
16,160/17,627＝91.68%（與 §1 修後同口徑一致）。

既有 353 逐支對照 v32 整合基準
（`work_v32/quant_v32.json`，decoder SHA-256
`0361dcad…4d16e`＝v32 本體，同口徑）：all353
568,444→**568,470/602,494＝94.35%**（+26）、desync
0→0。逐支 353 支全比對（`quant_compare.log`）：
**退步 0 支**、同分 339 支、進步 14 支（ViaPrint15
+8、PictureThis10 +3、WordsearchMania/GradeBook302/
SECURE 各 +2、InvestorsToolkit/IconWorks/Notebook23/
DISKERS/FONTMAN/chqbook/qfcs/invoice/PGTW 各 +1；
主因 NEXT_SINGLE kind 入口 operand 與 Environ$/
Hex$/Fix/Xor token 覆蓋舊樣本）。

## 5. 交付物與測試

- `patch_decoder.diff`（86 行）＋`vb1_decoder.py` 副本
  ＋`apply_patch.py`（基線重跑逐位相同）＋
  `apply_edits.py`（錨點編輯腳本，可重現副本）。
- `sources.json`（21 支來源/zip/exe bytes+SHA-256/NE
  import/category、排除 1,505 項）、
  `existing_inventory.json`（6,639 hash/4,755 ID）、
  `blind_before/after.json`＋`.log`、`quant_after.json`
  ＋`.log`、`quant_compare.log`、`candidates_*.json`、
  `search_*.json`、`fetch_*.log`、`probe_*.py/.log`、
  `quant_v33.py`、`measure_blind.py`、`make_sources.py`、
  `inventory.py`、`search_pools.py`、`search_pools2.py`、
  `fetch_extra.py`。
- 回歸：`test_decoder.py`（副本、路徑調整）**254 PASS、
  ALL PASS**（`test_decoder.log`，與 v32 整合同數）。
  GUI 未改；整合時 GUI 若有共用 token 表須同步本路
  VB3 6 token 與 VB2 5 token 語意（新渲染分支
  ENVIRON_FN/POINT_FN/NEG_LONG/NEXT_SINGLE，其餘沿用
  既有 mnemonic 渲染）。

## 6. 未解

1. unknown 殘 2：EMAIL VB3 0x52A3（dispatch id176，
   字串+int 引數回字串，Left$ 類未證不硬命名）、
   CP_TAPE VB2 0x6993（kind 8A 入口，InStr 語境
   Variant 字串處理未證）。family 本輪盲測已清零；
   殘 partial 主體為既有長尾：call_indirect_unresolved
   48、VB1 79.75% reasons 口徑未記錄、parse_error 5
   （VB1）未動、DISPATCH_26/66_GUESS 等 Tier B 推定
   （不計 restored）。VB2 dispatch id8 token（0x4FDF
   等）未在本輪盲測出現、未一併升級 Environ$，
   quant 全語料 DISPATCH_8_GUESS 殘 15 待 VB2 語境證據。
2. 來源池：descvbrun300 與 vbrun100txt/vb2txt/vb3txt
   未用已全數試完；`*_ZIP` 1991–1992 池尚餘 stride
   2–3/4（約 480 支）、1992–1994 池尚餘 stride 2–9/10
   （約 3,550 支）、zip9596 池（未用 2,181 支）、
   zip97_98 池（未用 354 支）、descvbx/vbrun300txt
   （多雜誌 CD 合輯）可供後續盲測。
