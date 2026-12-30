# VB 解碼器第三十二輪 E 路：新盲測／回歸量化

日期：2026-12-30。工作目錄 `work_v32/e_blind/`，只改副本
`vb1_decoder.py`（SHA-256 `9fa4f200…95c8`），根目錄 v31 本體
未改（SHA-256 `f2ee3842…e30d`，與 `backup_v31_decoder.py`
相同）。修法以 `patch_decoder.diff`（57 行，相對 backup_v31，
`apply_patch.py` 套回基線逐位相同已驗 PATCH_REPRO_OK；
`apply_edits.py` 錨點編輯亦可重現副本）交付。樣本/runtime
只靜態分析、絕不執行、不打包、不上傳公開包；來源全登記
`sources.json`。競品只學公開宣稱，未拆核心、未找破解
（VBDIS/runtime 包排除規則同 v31）。

## 結論先行

1. **新盲測 21 支**（VB1 7／VB2 7／VB3 7，exe SHA-256 不在
   既有 4,230 hash 盤點內、exe basename 不在既有語料、
   archive ID 不在歷輪已用 2,875 ID 內）：v31 本體 restored
   **36,211/39,590＝91.47%**、**desync 0**、表單 126、
   控制項 1,957、parse_error 9、unknown 5、family 33。
   VB1 占比高（24,018/39,590 敘述）拉低總率，分版
   VB1 86.68%／VB2 97.49%／VB3 99.09%。
2. **缺口已修**：VB3 MARK_ARRAY_CLEANUP_B（0x0E2A，同 VB2
   同址定案）、FCMP_LT kind 入口（0x3C73，ax=00E3 收斂
   3C76 本體，DAEDALUS 4 處）；VB2 Currency desc
   load/store（0x2A9B kind 0B14／0x2D70 kind 0C14，
   OHEAD-22 23 處）、Currency 加法（0x3B00，同 VB3
   3C86 CURRENCY_ADD_ID155 thunk 形）、Currency 整數
   定標（0x0E9D，同 VB3 同址 CURRENCY_FROM_INT）、
   SetAttr/GetAttr（0x50F3 push 1／0x50E9 push 0，
   dispatch id90 mode，同 VB3 53F3/53EB 定案；50E9 原
   DISPATCH_90_GUESS 升級）、Integer 等值比較
   （0x37E1 CMP_EQ_INT_B）、Single 捨入 identity
   （0x1009 DOUBLE_TO_SINGLE_TMP_B＋渲染分支）。
   修後 **36,236/39,590＝91.53%**（restored +25）、
   desync **0**、unknown **5→0**、family **33→0**、
   underflow:format 8→0。OHEAD-22 98.28→99.71%、
   WMCSAVE 94.80→96.01%、AGE 97.39→97.60%、
   DAEDALUS 99.05→99.07%。
3. **quant 腳本已備並全量跑修後**：`quant_v32.py <decoder>
   <out.json>` 跑 332＋新 21＝**353 支**（plan 已驗 353，
   VB1 117／VB2 116／VB3 120），agg 含 all185…all353、
   blind25–32 及各版別與歷輪組。既有 332 逐支對照
   v31 整合 `work_v31/quant_v31.json`（v31 本體同口徑）
   無退步（見 §4）。

## 1. 新盲測選樣與量化

選樣：archive.org `*_ZIP AND title:(windows)` 1992–1994
池剩餘未用全取（126 支，v31 報告 §6.3 餘池）＋同池
1995–1996 剩餘未用全取（224 支）＋1997–1998（10 支）＋
`"requires VBRUN300"` 未用全取（20 支）＋
`description:(VBRUN100)` 未用全取（23 支）＋
`*_ZIP` 1992–1994 無 title 過濾池（未用 6,005 支）
stride 0–4/20 五批（1,505 支），共試取 1,908 筆候選
紀錄（`candidates_*.json` 11 檔、`fetch_*.log`；另搜
descvbrun200/vbrun200txt 未用 0、vbtitle 未用 0、
zip9596 池未取，`search_*.json`）。NE import 驗版本
（VBRUN100/200/300），來源 URL／archive id／zip 與 exe
bytes+SHA-256 全登記 `sources.json`（含排除 2,254 項：
non-VB 2,190、basename 已見 24、hash 已在語料 24、
installer 16）。選樣規則量測前定案（`make_sources.py`）：
fresh hash、basename 未見、distinct zip+basename 取最大
exe、非 installer、競品工具與 runtime 包排除、exe≤2MB、
每版依 exe bytes 排序等距取 7 支（pool distinct
VB1 20／VB2 7／VB3 30；VB2 恰 7 支全取）。

| 樣本 | 版 | v31 restored | 修後 restored | desync | 表單/控制項 | parse_err | 來源 |
|---|---|---|---|---|---|---|---|
| PLAYNOW | VB1 | 1/5 20.0% | 同 | 0→0 | 0/0 | 0→0 | PLAYNOW_ZIP |
| PFTIME | VB1 | 193/260 74.23% | 同 | 0→0 | 2/6 | 0→0 | PFTIME04_ZIP |
| WAIS | VB1 | 481/634 75.87% | 同 | 0→0 | 8/61 | 0→0 | WWAIS103_ZIP |
| VIEWBDF | VB1 | 273/343 79.59% | 同 | 0→0 | 3/18 | 0→0 | WINBDF_ZIP |
| WMDREDIT | VB1 | 618/819 75.46% | 同 | 0→0 | 10/78 | 8→8 | WMDR10_ZIP |
| ROUTE1 | VB1 | 3726/4699 79.29% | 同 | 0→0 | 12/152 | 1→1 | ROUTE122_ZIP |
| Einstein | VB1 | 15526/17258 89.96% | 同 | 0→0 | 31/547 | 0→0 | EINST500_ZIP |
| NIFTODEM | VB2 | 14/14 100.0% | 同 | 0→0 | 1/6 | 0→0 | NIFTOM_ZIP |
| WSEND11 | VB2 | 44/44 100.0% | 同 | 0→0 | 1/14 | 0→0 | WSEND11_ZIP |
| QRUN31 | VB2 | 133/133 100.0% | 同 | 0→0 | 3/45 | 0→0 | QRUN31_ZIP |
| EQUATOR | VB2 | 294/295 99.66% | 同 | 0→0 | 2/21 | 0→0 | EQUATOR1_ZIP |
| ZIPDODA | VB2 | 196/205 95.61% | 同 | 0→0 | 9/97 | 0→0 | ZDODA105_ZIP |
| WMCSAVE | VB2 | 547/577 94.80% | 554/577 96.01% | 0→0 | 9/54 | 0→0 | WMC11_ZIP |
| OHEAD-22 | VB2 | 1028/1046 98.28% | 1043/1046 99.71% | 0→0 | 16/665 | 0→0 | MBBOOT51_ZIP |
| STAFF | VB3 | 31/31 100.0% | 同 | 0→0 | 1/12 | 0→0 | STAFFS1_ZIP |
| WQB200 | VB3 | 297/303 98.02% | 同 | 0→0 | 1/9 | 0→0 | WQB200_ZIP |
| AGE | VB3 | 486/499 97.39% | 487/499 97.60% | 0→0 | 5/80 | 0→0 | AGE30_ZIP |
| BALL | VB3 | 86/86 100.0% | 同 | 0→0 | 1/6 | 0→0 | BALLSS |
| MADONNA | VB3 | 47/47 100.0% | 同 | 0→0 | 2/13 | 0→0 | Ssver |
| DAEDALUS | VB3 | 10474/10574 99.05% | 10476/10574 99.07% | 0→0 | 3/35 | 0→0 | DAEDFIX1_ZIP |
| 20SQR | VB3 | 1716/1718 99.88% | 同 | 0→0 | 6/38 | 0→0 | 20-Squares |
| **合計 21** | | **36,211/39,590＝91.47%** | **36,236/39,590＝91.53%** | **0→0** | **126/1,957** | **9→9** | |

分版修前→修後：VB1 20,818/24,018＝86.68%（不變，VB1
reasons 口徑未記錄、comment_only 3,167）、VB2
2,256/2,314＝97.49%→2,278/2,314＝**98.44%**、VB3
13,137/13,258＝99.09%→13,140/13,258＝**99.11%**。
表單覆蓋：126 表單、1,957 控制項。PLAYNOW exe 3,365 B
僅 5 敘述（0 表單），樣本本身敘述極少明標；
NIFTODEM/WSEND11/QRUN31/STAFF/BALL/MADONNA 100%
已核 reasons 空；20SQR reasons 空但 2 敘述未 restored
（口徑外，見 §6）。

樣本存放：`work_v32/e_blind/samples/<archive_id 正規化>/`
（zip 原檔＋`extracted/` 解出檔，1,880 目錄約 1.2GB，含
未選候選；比照 v31 慣例不放主目錄根層、不打包不上傳）。
選中 21 支 exe 路徑見 `sources.json` 的 `exe_path`
（相對 ROOT，含 `category: v32blind21`）。

## 2. 系統性錯誤分類（修前 reasons）

- **desync 0、parse_error 9**（WMDREDIT VB1 8、ROUTE1
  VB1 1，本輪未動）。
- **unknown 5**（VB3）：DAEDALUS 0x3C73×4、AGE
  0x0E2A×1。修後 unknown **5→0**。
- **family 33**（VB2）：OHEAD-22 28（0x2A9B×16、
  0x2D70×7、0x3B00×4、0x0E9D×1）、WMCSAVE 5
  （0x50F3×2、0x37E1×2、0x1009×1）。修後 family
  **33→0**；連帶 underflow:format 8→0（Currency
  load/store 寬度未建模的 Format underflow）。
- **既有長尾（本輪未修，非新系統性錯誤）**：
  call_indirect_unresolved 39（DAEDALUS 38）、
  expr_operand_lost 38、bare_residual_unconsumed 27
  （ZIPDODA 9、WMCSAVE 12）、DISPATCH_52_GUESS 6、
  bare_array_fragment 4、DISPATCH_69_GUESS 3、
  bare_var_ident 2、underflow:binop 2、GRAPHICS
  guess 2、DISPATCH_8_GUESS 1、exit_ambiguous 1、
  VB1 未 restored 3,200（86.68%）。推定類（*_GUESS）
  不計 restored，維持 Tier B。

## 3. 修法（handler 證據，副本驗證）

證據：VBRUN200/300 handler segment 靜態反組譯
（`probe_windows.py`、`probe_windows*.log`，objdump
i8086）、盲測敘述上下文與 pseudo
（`probe_ctx*.log`、`probe_pseudo*.log`、
`probe_unknown1.log`、`probe_family.log`）。

1. **VB2 0x2A9B LOAD_DESC_CURRENCY_B／0x2D70
   STORE_DESC_CURRENCY_B**：kind 0B14/0C14，lods desc、
   deref 後 push [bx+6]/[bx+4]/[bx+2]/[bx]（load）或
   pop 四 word 存 [bx]..[bx+6]（store），與 VB3
   2AB7/2D89 定案同形（位址差 0x1C）；OHEAD-22 語境
   `desc = desc * 0.0825`（MARK_CURRENCY_DOUBLE_B、
   PUSH_DOUBLE、FMUL、CURRENCY_FROM_DOUBLE 後 store）
   及 Currency+Currency 後 store 證實。渲染沿用既有
   LOAD_DESC_CURRENCY_B 分支（寬 4）與通用 STORE。
2. **VB2 0x3B00 CURRENCY_ADD_ID155**：dispatch thunk
   位元組形 `e8 … 9a f7 00 e8 … 9c f9 00 e8 … 9b` 與
   VB3 3C86 定案同形，語境恆兩 Currency desc load
   之間、結果存 Currency desc；binop 表既有 `+`。
3. **VB2 0x0E9D CURRENCY_FROM_INT**：pop ax、farcall
   x10000 定標、jmp 續段，與 VB3 同址定案位元組同形
   （farcall selector 差）；語境 PUSH_0 後存 Currency
   desc（歸零）。渲染沿用既有 identity 寬 4 分支。
4. **VB2 0x50F3 SETATTR_STMT／0x50E9 GETATTR_FN**：
   dispatch id90 push 1/0 mode，與 VB3 53F3/53EB 定案
   同形；WMCSAVE 語境字串（Variant coerce／addr）＋
   屬性 int、敘述後 Err=0，FileCopy 後 SetAttr 流程
   證實。0x50E9 原 DISPATCH_90_GUESS（Tier B）升級
   GETATTR_FN。渲染沿用既有 GetAttr/SetAttr 分支。
5. **VB2 0x37E1 CMP_EQ_INT_B**：mov ax,26/a6 kind 鏈後
   pop ax、pop cx、xor bx、cmp cx,ax、jne 跳 dec bx、
   push bx，Integer 等值比較本體；語境 `If global = 0/1`
   後 IF_BRANCH2。binop 表既有 `=`。
6. **VB2 0x1009 DOUBLE_TO_SINGLE_TMP_B**：sub sp,4、
   fstps/flds ss:[bx]、add sp,4，Single 捨入 identity；
   語境 FMUL 後 FADD_SINGLE。新增渲染分支（寬度收 2，
   比照 CURRENCY_FROM_* identity 分支）。
7. **VB3 0x0E2A MARK_ARRAY_CLEANUP_B**：or ss:[1F8E],4
   後 jmp，與 VB2 同址定案位元組同形；AGE 語境錯誤
   處理標籤後、PROC_CLEANUP 前。**0x3C73 FCMP_LT**：
   kind 2900 後 mov ax,00E3 收斂 3C76 FCMP_LT 本體
   （call 比較、jb push -1），DAEDALUS PUSH_SINGLE_10
   後 IF 語境；binop 表既有 `<`。

## 4. quant 全量（修後）與既有 332 無退步對照

`quant_v32.py <decoder_path> <out.json>`：v31 quant
plan332＋本路 `sources.json` 21 支＝353 支，Pool(8)
平行，agg 含 all185/all206/all227/all248/all269/
all290/all311/all332/all353、blind25–32、各版別、
main31 與歷輪盲測組，每支含 restored/desync/forms/
controls/parse_error/reasons。plan 已驗證 353 支
（VB1 117／VB2 116／VB3 120）。

修後全量（`quant_after.json`，errors 0）：all353
**567,636/602,479＝94.22%**、desync **0**、表單 2,648、
控制項 49,214、parse_error 57；blind32
36,236/39,590＝91.53%（與 §1 修後同口徑一致）。

既有 332 逐支對照 v31 整合基準
（`work_v31/quant_v31.json`，decoder SHA-256
`f2ee3842…e30d`＝v31 本體，同口徑）：all332
531,358→**531,400/562,889＝94.41%**（+42）、desync
0→0；分版 VB1 118,426/146,511＝80.83%（不變）、VB2
200,923→200,965/202,889＝99.05%（+42）、VB3
212,009/213,489＝99.31%（不變）。逐支 332 支全比對
（`quant_compare.log`）：**退步 0 支**、同分 320 支、
進步 12 支（全 VB2：WealthPartner +13、Cloner +6、
GroceryManager202 +4、GroceryMgr200 +4、circular +4、
Quick10 +3、SNW +2、WCPD +2、GradeBook/WavSorter/WOL/
HEXVIEW 各 +1；主因 0x50E9 GETATTR 升級與 Currency
desc token 覆蓋舊樣本）。

## 5. 交付物與測試

- `patch_decoder.diff`（57 行）＋`vb1_decoder.py` 副本
  ＋`apply_patch.py`（基線重跑逐位相同）＋
  `apply_edits.py`（錨點編輯腳本，可重現副本）。
- `sources.json`（21 支來源/zip/exe bytes+SHA-256/NE
  import/category、排除 2,254 項）、
  `existing_inventory.json`（4,230 hash/2,875 ID）、
  `blind_before/after.json`＋`.log`、`quant_after.json`
  ＋`.log`、`quant_compare.log`、`candidates_*.json`、`search_*.json`、
  `fetch_*.log`、`probe_*.py/.log`、`quant_v32.py`、
  `measure_blind.py`、`make_sources.py`、`inventory.py`、
  `search_pools.py`、`search_pools2.py`、`fetch_extra.py`。
- 回歸：`test_decoder.py`（副本、路徑調整）**254 PASS、
  ALL PASS**（`test_decoder.log`，與 v31 整合同數）。
  GUI 未改；整合時 GUI 若有共用 token 表須同步本路
  VB2 8 token 與 VB3 2 token 語意（新渲染分支僅
  DOUBLE_TO_SINGLE_TMP_B identity，其餘沿用既有
  mnemonic 渲染）。

## 6. 未解

1. unknown/family 本輪盲測已清零；殘 partial 主體為
   既有長尾：DAEDALUS call_indirect_unresolved 38＋
   expr_operand_lost 22、ZIPDODA/WMCSAVE
   bare_residual_unconsumed 21、DISPATCH_52/69_GUESS
   等 Tier B 推定（不計 restored）、VB1 86.68%
   reasons 口徑未記錄、parse_error 9（VB1）未動、
   20SQR 2 敘述 reasons 空未 restored 口徑未查。
2. 來源池：winsharezip 1992–1996 windows-title 池與
   reqvbrun300/descvbrun100 未用已全數試完；
   `*_ZIP` 1992–1994 無 title 池尚餘 stride 5–19/20
   （約 4,500 支，VB 命中率低、VB2 尤其稀少）與
   zip9596 池（未用 2,345 支）、descvbrun300 池
   （未用 134 支，多為雜誌 CD 合輯）可供後續盲測。
