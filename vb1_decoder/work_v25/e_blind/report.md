# VB 解碼器第二十五輪 E 路：新盲測／回歸量化

日期：2026-12-29。工作目錄 `work_v25/e_blind/`，只改副本
`vb1_decoder.py`（SHA-256 `2cf53332…ef22`），根目錄本體未改
（SHA-256 `84433804…8864`，與 `work_v25/backup_v24_decoder.py`
相同）。修法以 `vb_decoder_v25_e.patch`（96 行，diff 對
backup_v24，`apply_patch.py` 套回基線逐位相同已驗
PATCH_REPRO_OK）交付。樣本/runtime/VBX 只靜態分析、絕不
執行、不打包、不上傳公開包；來源全登記 `sources.json`。

## 結論先行

1. **新盲測 21 支**（VB1 7／VB2 7／VB3 7，exe SHA-256 不在
   既有 1,146 hash 盤點內、archive ID 不在歷輪 224 個已用
   ID 內、630 內層未用）：v24 本體 restored
   **39,029/42,181＝92.53%**、**desync 1**、表單 180、
   控制項 3,113、parse_error 4。
2. **缺口已修**：VB3 token 0x1D63 NEXT_SINGLE operand
   2→4（PictureThis10 desync **1→0**，段尾被截斷的後續
   程序全找回，分母 524→1,357）；比較族 kind 入口 6 token
   定案（Ultima21 87.84→96.41%、Scat101 74.85→91.31%）；
   StatusBar VBX 型別表（Vegas parse_error **4→0**）。
   修後 **40,586/43,014＝94.36%**、desync **0**、
   parse_error **0**（分母 +833 為 desync 截斷段找回，
   非口徑變更；restored +1,557）。
3. **quant 腳本已備**：`quant_v25.py <decoder> <out.json>`
   跑 185＋新 21＝**206 支**（plan 已驗 206，VB1 68／
   VB2 67／VB3 71），agg 含 all185/all206/blind25 及
   各版別與歷輪組，供整合後同口徑對照（v24 全 185
   91.50%、v24 新盲 94.74%）。本路未跑全語料（整合後跑）。

## 1. 新盲測選樣與量化

選樣：archive.org advancedsearch VBRUN100/200/300 未用單品
（VB1/VB2 的 `*_ZIP` 未用池已枯竭，僅 VB3 有新單品
PTTD10_ZIP 入選）＋630 合輯未用內層（已用 367/631，
本輪試取 132 個：start1/step4 與 start2/step4 各 66）。
NE import 驗版本（VBRUN100/200/300），來源 URL／archive
id／zip 與 exe bytes+SHA-256 全登記 `sources.json`
（含排除候選 149 項；批內重複 hash 如 AZTEC/3DXWD
已去重）。

| 樣本 | 版 | v24 restored | 修後 restored | desync | 表單/控制項 | parse_err | 來源 |
|---|---|---|---|---|---|---|---|
| WinBattleship | VB1 | 1474/1791 82.3% | 1474/1791 82.3% | 0→0 | 9/140 | 0→0 | 630/BTLSHP.ZIP |
| VBSlots | VB1 | 583/750 77.73% | 同 | 0→0 | 2/54 | 0→0 | 630/VBSLOTS.ZIP |
| WinCraps21 | VB1 | 1052/1346 78.16% | 同 | 0→0 | 18/195 | 0→0 | 630/WINCRP21.ZIP |
| CSBTutor | VB1 | 625/781 80.03% | 同 | 0→0 | 5/50 | 0→0 | 630/CSBT.ZIP |
| Target | VB1 | 228/295 77.29% | 同 | 0→0 | 4/93 | 0→0 | 630/TARGET.ZIP |
| Vegas | VB1 | 268/339 79.06% | 同 | 0→0 | 2/56 | 4→0 | 630/VEGAS.ZIP |
| YahtC | VB1 | 1524/1779 85.67% | 同 | 0→0 | 6/218 | 0→0 | 630/YAHT_C.ZIP |
| Aztec | VB2 | 3737/3737 100.0% | 同 | 0→0 | 4/53 | 0→0 | 630/AZTEC.ZIP |
| GPoker10 | VB2 | 1478/1635 90.4% | 同 | 0→0 | 7/192 | 0→0 | 630/GPOK10.ZIP |
| Hurri101 | VB2 | 2102/2345 89.64% | 同 | 0→0 | 6/181 | 0→0 | 630/HURRI101.ZIP |
| Zanti12b | VB2 | 1304/1334 97.75% | 同 | 0→0 | 10/97 | 0→0 | 630/ZANTI1.ZIP |
| FS101 | VB2 | 1102/1118 98.57% | 同 | 0→0 | 7/97 | 0→0 | 630/FS101.ZIP |
| Missile | VB2 | 1197/1245 96.14% | 同 | 0→0 | 5/374 | 0→0 | 630/MIMA250.ZIP |
| WinYahtzee11 | VB2 | 1128/1223 92.23% | 同 | 0→0 | 4/271 | 0→0 | 630/WINYZ11.ZIP |
| 3DXWord124 | VB3 | 8430/8481 99.4% | 同 | 0→0 | 3/89 | 0→0 | 630/3DXWD124.ZIP |
| Wingo130 | VB3 | 1098/1194 91.96% | 1110/1194 92.96% | 0→0 | 5/68 | 0→0 | 630/WINGO130.ZIP |
| IconRmbr | VB3 | 4798/4811 99.73% | 同 | 0→0 | 4/196 | 0→0 | 630/ICONRMBR.ZIP |
| MatchIt | VB3 | 340/352 96.59% | 同 | 0→0 | 5/42 | 0→0 | 630/MATCHIT.ZIP |
| Scat101 | VB3 | 982/1312 74.85% | 1198/1312 91.31% | 0→0 | 5/77 | 0→0 | 630/SCAT101.ZIP |
| Ultima21 | VB3 | 5085/5789 87.84% | 5581/5789 96.41% | 0→0 | 60/467 | 0→0 | 630/ULTMA17B.ZIP |
| PictureThis10 | VB3 | 494/524 94.27% | 1327/1357 97.79% | 1→0 | 9/103 | 0→0 | PTTD10_ZIP |
| **合計 21** | | **39,029/42,181＝92.53%** | **40,586/43,014＝94.36%** | **1→0** | **180/3,113** | **4→0** | |

分版修前→修後：VB1 5,754/7,081＝81.26%（不變，修法在
表單層）、VB2 12,048/12,637＝95.34%（不變）、VB3
21,227/22,463＝94.50%→22,784/23,296＝**97.80%**。
表單覆蓋：180 表單、3,113 控制項、生成控制項名 0；
parse_error 修後 0。Aztec 100% 已核：tokens known
24,613/24,613、partial 0（slot_true_named 0，名稱層
不在 restored 口徑，明標）。

## 2. 系統性錯誤分類（修前 reasons）

- **unknown 865**（VB3 861，集中 Ultima21 530／Scat101
  240／Wingo130 72）：主因比較族 kind 入口 token 未入表
  （0x3967 Int = 277、0x3DBD String = 206、0x3C11
  Single = 15）＋定長字串陣列存取（0x73FE 228、0x73EF
  29）＋物件描述子載入（0x4DEA 46）。修後 unknown
  **865→63**。
- **desync 1**（PictureThis10）：0x1D63 operand 長度模擬
  少計分支目標字，段解碼截斷、後續程序全失（分母被
  低估 833 句）——本輪最嚴重系統性錯誤。
- **parse_error 4**（Vegas）：VBX:StatusBar 型別表缺
  prop2 起整鏈。
- **既有長尾（本輪未修，非新系統性錯誤）**：VB2 family
  465（Hurri101 178／WinYahtzee11 217）、expr_operand_lost
  210→217（分母找回後略增）、comment_only 100→104、
  GRAPHICS_COORD_GUESS 51、CSTR_GUESS 26、VB1 未
  restored 1,327（81.26%，reasons 口徑 VB1 未記錄）。
  皆 A 路／Tier B 範疇，本路不以推定灌分。

## 3. 修法（handler/MODEL 證據，副本驗證）

證據：VBRUN300 handler segment 靜態反組譯
（`probe_handler.py/.log`，objdump i8086）、STATUS.DLL
MODEL 靜態解析、串流整鏈走完（`probe_vegas.log`）。

1. **0x1D63 NEXT_SINGLE**：lods di→flds [bp+di]→fadds
   [bx]→fsts→flds [bp+di+4]→fcompp，尾 `mov si,es:[si]`
   消費分支目標字（同 v20 0x1CBE 型態）；VB3_OVERRIDE
   2→4。PictureThis10 desync 1→0、known
   4,249/4,265→10,181/10,204。
2. **比較族 kind 入口**（mov ax,tag 前綴落入已知本體）：
   3967 CMP_EQ_INT_B、397C CMP_NE_INT_B（本體 3980）、
   39A3 CMP_GE_INT_B（ax=DE、本體 39A6）、39C9
   CMP_LT_INT_B（ax=E3）、3C11 FCMP_EQ_B（ax=26/A6、
   本體 3C14）、3DBD STR_EQ（ax=26、call 3D53 字串
   比較 je dec、本體 3DC0）。
3. **0x73FE STORE_ARRAY_STRING**（ax=14 dispatch id20
   定長字串存入，陣列元素位址語境，同 0586/05A8）；
   **0x73EF LOAD_ARRAY_STRING_GUESS**（ax=13 dispatch
   id19 載入形未證，Tier B 明標不計 restored）；
   **0x4DEA LOAD_DESC_OBJECT_GUESS**（物件描述子載入
   形未證，Tier B）。
4. **StatusBar 型別表**：隨包 STATUS.DLL（18,592 B，
   SHA-256 f2afb9bd…b918）MODEL pprops 19 槽；4 條串流
   整段走完定案 2=color（0xC0C0C0）/3=geom8/7=u8/
   10=str Caption/18=u8 Drawing Mode；1=u16 Index/
   9=str Tag/11=font FontName 為共通代碼語意（串流
   未儲存，明標）；17（common-24）型別未證不入表、
   匯出名留空，18 含空白名留空。匯出補 caption pid
   10、屬性名表、類別檔 STATUS.DLL、font pid 11。
   Vegas 串流 60/60 parse_ok（修前 StatusBar 4/4 錯）。

## 4. quant 腳本（整合後跑）

`quant_v25.py <decoder_path> <out.json>`：以
`work_v24/collect185.py:plan166()`（實 185 支）＋
本路 `sources.json` 21 支＝206 支，Pool(4) 平行，
agg 含 all185/all206/blind25、各版別（all185_VB*／
all206_VB*／blind25_VB*）、main31 與歷輪盲測組，
每支含 restored/desync/forms/controls/parse_error/
reasons。plan 已驗證 206 支（未跑全語料，待整合本體）。

## 5. 交付物與測試

- `vb_decoder_v25_e.patch`（96 行）＋`vb1_decoder.py`
  副本＋`apply_patch.py`（基線重跑逐位相同）。
- `sources.json`（21 支來源/zip/exe bytes+SHA-256/NE
  import、排除 149 項）、`existing_inventory.json`
  （1,146 hash/224 ID/630 已用 367）、
  `blind_before/after.json`＋`.log`、`candidates_*.json`、
  `fetch_*.log`、`probe_*.py/.log`、`quant_v25.py`。
- 回歸：`test_decoder.py`（副本、路徑調整）**254 PASS、
  ALL PASS**（`test_decoder.log`）。GUI 未改；整合時
  GUI 共用段需同步 StatusBar 型別/font pid（同 v24
  PicBtn 模式）。

## 6. 未解

1. StatusBar prop17（common-24）語意/型別未解；
   Drawing Mode 匯出名含空白留空；1/9/11 型別為共通
   代碼語意、無串流儲存實例。
2. 0x73EF（id19）／0x4DEA 身分 Tier B 推定，未證實
   不計 restored（explicit 29/46）。
3. VB1 81.26%／VB2 family 465 等既有長尾未動；
   unknown 殘 63、expr_operand_lost 217 待 A 路證據。
4. 全語料 206 支量化待整合後以 `quant_v25.py` 跑；
   本路修法對既有 185 支的影響未量（token 新增可能
   影響舊樣本 unknown/desync，整合 quant 須對照）。
5. 630 內層剩約 264 未試；VB1/VB2 archive 單品池
   已枯竭，後續盲測需新合輯來源。
