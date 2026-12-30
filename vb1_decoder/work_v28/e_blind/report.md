# VB 解碼器第二十八輪 E 路：新盲測／回歸量化

日期：2026-12-30。工作目錄 `work_v28/e_blind/`，只改副本
`vb1_decoder.py`（SHA-256 `a78f0d76…a712`），根目錄 v27 本體
未改（SHA-256 `62d37d1f…3263`，與 `backup_v27_decoder.py`
相同）。修法以 `vb_decoder_v28_e.patch`（130 行，
`apply_patch.py` 套回 v27 基線逐位相同已驗 PATCH_REPRO_OK）
交付。樣本/runtime 只靜態分析、絕不執行、不打包、不上傳
公開包；來源全登記 `sources.json`。

## 結論先行

1. **新盲測 21 支**（VB1 7／VB2 7／VB3 7，exe SHA-256 不在
   既有 1,790 hash 盤點內、exe basename 不在既有語料、
   archive ID 不在歷輪已用 506 ID 內）：v27 本體 restored
   **27,453/29,518＝93.00%**、**desync 0**、表單 167、
   控制項 3,170、parse_error 17（全 VB1 VBX，見 §2）。
2. **缺口已修**：VB2 Mid$ 二引數指派（0x6996/0x699F
   id138）、陣列 Long 元素 load/store 本體入口＋operand
   4（0x6513/0x65AF）、記錄元素複製 Tier B（0x65FA）、
   dispatch id42 Tier B（0x6B1E）、GET_PROP_DESC_D
   （0x4EBC）；VB3 陣列 Long kind 本體入口（0x0126/
   0x01E6）、STORE_LOCAL_RECORD（0x2FB1）、
   LOAD_FIELD_ADDR_B（0x70B8）、LOAD_ERL（0x19E9）。
   修後 **27,528/29,518＝93.26%**（+75）、desync **0**、
   unknown **110→8**、family **72→46**。
   BLINC 97.38→**98.98%**、setuser 77.33→**82.67%**、
   ECNEUQES 99.67→**99.93%**、WEREWOLF 93.76→94.31%、
   LUNARBBL 94.44→95.22%。
3. **quant 腳本已備**：`quant_v28.py <decoder> <out.json>`
   跑 248＋新 21＝**269 支**（plan 已驗 269，VB1 89／
   VB2 88／VB3 92），agg 含 all185/all206/all227/all248/
   all269、blind25/26/27/28 及各版別與歷輪組，供整合後
   同口徑對照。本路未跑全語料（整合後跑）。

## 1. 新盲測選樣與量化

選樣：archive.org `win3_*`（未用 1,368，sorted 每 13 取 1、
offset 3/10/1/5 四批）＋`win31_festival_*`（未用 97，
每 3 取 1，三 residue 全覆蓋；offset 10/1 的 festival
批重複），共試取 502 批次／470 個不重複 archive ID
（`candidates_*.json`、`fetch*.log`；VBRUN*_ZIP 單品池
已枯竭，`search_*.json`）。NE import 驗版本
（VBRUN100/200/300），來源 URL／archive id／zip 與 exe
bytes+SHA-256 全登記 `sources.json`（含排除 570 項：
non-VB 495、hash 已在語料 55、basename 已見 11、
installer 3、exe>2MB 3、批內重複 3）。選樣規則量測前
定案（`make_sources.py`）：fresh hash、basename 未見、
distinct zip+basename 取最大 exe、非 installer、
exe≤2MB、每版依 exe bytes 排序等距取 7 支
（pool distinct VB1 18／VB2 8／VB3 17）。

| 樣本 | 版 | v27 restored | 修後 restored | desync | 表單/控制項 | parse_err | 來源 |
|---|---|---|---|---|---|---|---|
| EDM10 | VB1 | 20/27 74.07% | 同 | 0→0 | 1/8 | 0→0 | win3_EDM10VGA |
| modman | VB1 | 72/117 61.54% | 同 | 0→0 | 3/24 | 1→1 | win3_modman |
| STARBAR | VB1 | 153/242 63.22% | 同 | 0→0 | 3/26 | 0→0 | win31_festival_STRBAR14 |
| ICONWAR | VB1 | 281/357 78.71% | 同 | 0→0 | 5/195 | 0→0 | win3_ICONWAR |
| SEXTANT | VB1 | 424/652 65.03% | 同 | 0→0 | 12/134 | 0→0 | win31_festival_SEXTANT1 |
| JOURNAL | VB1 | 1538/2111 72.86% | 同 | 0→0 | 6/119 | 0→0 | win31_festival_JNAL10 |
| BONDS | VB1 | 2598/3049 85.21% | 同 | 0→0 | 15/183 | 16→16 | win3_bonds20 |
| setuser | VB2 | 116/150 77.33% | 124/150 82.67% | 0→0 | 5/44 | 0→0 | win3_setuser |
| getset | VB2 | 693/702 98.72% | 同 | 0→0 | 3/51 | 0→0 | win3_getset |
| WCPD | VB2 | 759/800 94.88% | 同 | 0→0 | 4/26 | 0→0 | win31_festival_WCPD15 |
| WEREWOLF | VB2 | 1713/1827 93.76% | 1723/1827 94.31% | 0→0 | 15/152 | 0→0 | win3_UCS1V100 |
| qfcs | VB2 | 1887/1908 98.90% | 同 | 0→0 | 24/699 | 0→0 | win3_qfcs |
| BLINC | VB2 | 2676/2748 97.38% | 2720/2748 98.98% | 0→0 | 20/558 | 0→0 | win3_blinc205 |
| davedude | VB2 | 8203/8402 97.63% | 同 | 0→0 | 15/382 | 0→0 | win3_dave-dude-in-the-holiday-story-95 |
| Lvledit | VB3 | 163/168 97.02% | 同 | 0→0 | 2/20 | 0→0 | win3_blobfact |
| tri-yach | VB3 | 492/492 100.0% | 同 | 0→0 | 2/62 | 0→0 | win3_TRI_YACH |
| TAILGUN | VB3 | 605/606 99.83% | 同 | 0→0 | 6/102 | 0→0 | win3_TAIL |
| ECNEUQES | VB3 | 1507/1512 99.67% | 1511/1512 99.93% | 0→0 | 5/72 | 0→0 | win3_ecneuq11 |
| LUNARBBL | VB3 | 969/1026 94.44% | 977/1026 95.22% | 0→0 | 2/52 | 0→0 | win3_LNRBBL |
| FISHAT3 | VB3 | 612/626 97.76% | 同 | 0→0 | 16/225 | 0→0 | win3_FISHAT30 |
| PDHPRO97 | VB3 | 1972/1996 98.80% | 1973/1996 98.85% | 0→0 | 3/36 | 0→0 | win3_PDHunt97 |
| **合計 21** | | **27,453/29,518＝93.00%** | **27,528/29,518＝93.26%** | **0→0** | **167/3,170** | **17→17** | |

分版修前→修後：VB1 5,086/6,555＝77.59%（不變，VB1
reasons 口徑未記錄）、VB2 16,047/16,537＝97.04%→
16,109/16,537＝**97.41%**、VB3 6,320/6,426＝98.35%→
6,333/6,426＝**98.55%**。表單覆蓋：167 表單、3,170
控制項、生成控制項名 0。tri-yach 100% 已核：
statements 492、reasons 空（名稱層不在 restored
口徑，明標）。

## 2. 系統性錯誤分類（修前 reasons）

- **desync 0**：本批無段截斷。parse_error 17 全 VB1：
  BONDS 16（Sheridan VBX SSList/SSMenu/SSCombo/SSDrive/
  SSDir/SSFile unknown prop）、modman 1（CommonDialog
  prop 76），屬表單/VBX 路範疇，本路未修、明標。
- **unknown 110**（VB2 81／VB3 29）：BLINC 46
  （0x6996×42、0x699F×2、0x27CC/0x22E4 各 1）、
  WEREWOLF 25（0x6B1E×10、0x6513×9、0x65AF×6）、
  LUNARBBL 16（0x0126×10、0x01E6×6）、PDHPRO97 9、
  setuser 8（0x4EBC）、ECNEUQES 4（0x2FB1）、
  getset 2（0x65FA）。修後 unknown **110→8**
  （PDHPRO97 6 operand 誤讀、BLINC 2 handler 中段）。
- **operand 誤讀 family**：0x6513/0x65AF 的
  [dim,desc] 第二字被誤讀為 ARRAY_FAMILY token
  （18+6），override 4 後 family 72→46。
- **既有長尾（本輪未修，非新系統性錯誤）**：
  underflow:prop_idx 146（davedude 全批，索引屬性
  堆疊模型）、call_indirect_unresolved 80、
  expr_operand_lost 64、underflow:store 55、
  PRINT_DISPATCH_GUESS 37、underflow:call_arg 24、
  VB1 未 restored 1,469（77.59%）。皆 A 路／Tier B
  範疇，本路不以推定灌分。

## 3. 修法（handler 證據，副本驗證）

證據：VBRUN200/300 handler segment 靜態反組譯
（`probe_handler.py`、`probe_handler.log`、
`handler_windows.log`，objdump i8086）、盲測敘述上下文
（`probe_ctx*.log`、`probe_unknown*.log`）。

1. **VB2 0x6996/0x699F MID_ASSIGN_STMT_2ARG**：69E7
   MID_ASSIGN_STMT（dispatch id139，ax=0x8B）同尾
   家族 ax=0x8A（id138）入口；長度槽 [E56]=-1、
   [E58]=0 常數不入堆疊（69E7 則 pop 兩槽），堆疊
   start,source,target_ref 三項，渲染
   `Mid$(target, start) = source`。699F 為 pop ax
   本體入口（6996 xor ax jmp 69A0 pop bx 同尾）。
   BLINC +44。
2. **VB2 0x6513/0x65AF LOAD/STORE_ARRAY_ELEM_LONG_B**
   ＋VB2_OVERRIDE operand 4：陣列 kind13/14 家族，
   63F9 lods dim+desc（sim 只讀 0/2 字，6587/659F
   已 override 4 同例）；6513 kind13 08 push
   [bx+4..0] 3w、65AF kind14 08 pop [bx]/[bx+2]
   dword（659F kind14 04 Integer pop 1w 同族）。
   堆疊 base 在頂，渲染 `base(idx)`／`base(idx)=val`。
   WEREWOLF +10（含 operand 誤讀消除）。
3. **VB2 0x65FA RECORD_ELEM_LOAD_GUESS**：kind14 00，
   call 63F9 後 push ds、記錄描述子解析 jmp 6099
   rep movsw 複製；身分未定案 Tier B 明標不計
   restored，僅消 unknown＋operand 誤讀（getset）。
4. **VB2 0x6B1E DISPATCH_42_GUESS**：6B03 入口鏈
   push type&3、mov ax,0x138 後本體 pop [1E2]，
   call 4055/11EA 轉換、push 3 引數 call 6C1B，
   id byte 0x29（dispatch id42）；身分未證 Tier B
   明標（WEREWOLF unknown 10→explicit）。
5. **VB2 0x4EBC GET_PROP_DESC_D**：4EBA push 0 後
   本體 pop bx/es、sub sp,4 暫存、ax=0x34
   call 49CA vtable 分派（49F7 GET_PROP_DESC_C
   ax=8 同形）；渲染彈 prop 參照+索引、push 參照。
   setuser +8。
6. **VB3 0x0126/0x01E6 LOAD_ARRAY_ELEM_LONG／
   STORE_ARRAY_ELEM**：kind 入口 0124/01E4 後
   mov ax,0E/0F 本體入口，同 0129/01E9 既有語意。
   LUNARBBL +8（16 unknown 中 8 敘述另有 underflow）。
7. **VB3 0x2FB1 STORE_LOCAL_RECORD**：kind 0C 00
   入口 2FAF 後 lods desc、di=[desc]+bp、
   bx=[desc-2]、push ss jmp 6DBC 記錄複製
   rep movsw；通用 STORE_ 渲染 `desc = val`。
   ECNEUQES +4。
8. **VB3 0x70B8 LOAD_FIELD_ADDR_B**：kind 11 1C
   入口 70B3 後 lods desc、pop base、push
   base+[desc+6] 與 [desc-2] far 位址（70D5
   LOAD_FIELD_STRING 同形但多 call 793F id18
   字串複製）；渲染彈 base 推 `base.field_xxxx`。
   PDHPRO97 該 2 敘述另有 0x0000 operand 誤讀，
   restored 未增。
9. **VB3 0x19E9 LOAD_ERL**：19CE LOAD_ERR
   push [DD6]／19D7 STORE_ERR 同族，19E7
   mov dl,0 後 push 0+push [DD8] Long（Erl）。
   PDHPRO97 +1。

## 4. quant 腳本（整合後跑）

`quant_v28.py <decoder_path> <out.json>`：v27
`quant_v27.py` plan248＋本路 `sources.json` 21 支
＝269 支，Pool(4) 平行，agg 含 all185/all206/all227/
all248/all269、blind25/26/27/28、各版別、main31 與
歷輪盲測組，每支含 restored/desync/forms/controls/
parse_error/reasons。plan 已驗證 269 支（VB1 89／
VB2 88／VB3 92，未跑全語料，待整合本體）。

## 5. 交付物與測試

- `vb_decoder_v28_e.patch`（130 行）＋`vb1_decoder.py`
  副本＋`apply_patch.py`（基線重跑逐位相同）＋
  `apply_edits.py`（錨點編輯腳本，可重現副本）。
- `sources.json`（21 支來源/zip/exe bytes+SHA-256/NE
  import、排除 570 項）、`existing_inventory.json`
  （1,790 hash/506 ID/630 已用 628）、
  `blind_before/after.json`＋`.log`、`candidates_*.json`、
  `search_*.json`、`fetch*.log`、`probe_*.py/.log`、
  `handler_windows.log`、`quant_v28.py`、
  `measure_blind.py`、`make_sources.py`、`inventory.py`、
  `search_sources.py`、`search_pools.py`、
  `fetch_candidates.py`。
- 回歸：`test_decoder.py`（副本、路徑調整）**254 PASS、
  ALL PASS**（`test_decoder.log`，與 v27 同數）。GUI
  未改；整合時 GUI 若有共用 token 表須同步本路
  VB2 7 token（0x6996/0x699F/0x6513/0x65AF/0x65FA/
  0x6B1E/0x4EBC）與 VB3 5 token（0x0126/0x01E6/
  0x2FB1/0x70B8/0x19E9）語意及 4 個渲染分支
  （MID_ASSIGN_STMT_2ARG、LOAD/STORE_ARRAY_ELEM_
  LONG_B、LOAD_FIELD_ADDR_B、GET_PROP_DESC_D、
  LOAD_ERL）。

## 6. 未解

1. unknown 殘 8：PDHPRO97 6（0x74E1×2 dispatch stub
   中段、0x70B8 後 0x0000×2、0x2A69/0x4000 operand
   誤讀）、BLINC 2（0x27CC/0x22E4 handler 中段非
   乾淨入口），皆待 A 路證據。
2. parse_error 17（VB1 Sheridan VBX SS*／CommonDialog
   prop 未解）屬表單路；underflow:prop_idx 146
   （davedude）等既有長尾未動；VB1 77.59% reasons
   口徑未記錄，根因未分。
3. 全語料 269 支量化待整合後以 `quant_v28.py` 跑；
   本路修法對既有 248 支的影響未量（新 token 語意
   可能使舊 VB2/VB3 樣本 unknown 下降，整合 quant
   須對照）。
4. 來源池：win3_* 未用約 900（本輪試取 470 ID 後）、
   festival 未用 0（三 residue 全試取）、VBRUN*_ZIP
   單品池已枯竭；後續盲測可續用 win3 不同 offset。
