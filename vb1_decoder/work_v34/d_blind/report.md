# VB 解碼器第三十四輪 D 路：新盲測 21 支

日期：2026-12-30。工作目錄 `work_v34/d_blind/`，只改副本
`vb1_decoder.py`，根目錄 v33 本體未改（SHA-256
`0e23540f…b985`，與 `backup_v33_decoder.py` 相同）。修法以
`patch_decoder.diff`（114 行，相對 backup_v33，
`apply_patch.py` 套回基線逐位相同已驗 PATCH_REPRO_OK；
`apply_edits.py` 錨點編輯亦可重現副本）交付。樣本/runtime
只靜態分析、絕不執行、不打包、不上傳；來源全登記
`sources.json`。

## 結論先行

1. **新盲測 21 支**（VB1 7／VB2 7／VB3 7，exe SHA-256 不在
   既有 8,100 hash 盤點、basename 不在既有語料、archive ID
   不在歷輪已用 6,208 ID）：v33 本體 restored
   **29,626/32,466＝91.25%**、**desync 0**、表單 136、
   控制項 2,316、parse_error 12、unknown 928、family 281。
   分版 VB1 81.59%／VB2 97.55%／VB3 91.99%。
2. **修後 30,676/32,484＝94.43%**（restored +1,050；分母
   +18 為 VB2 FOR_SINGLE_SETUP operand 修正後敘述切分）、
   desync **0**、unknown **928→約103**、family **281→7**、
   DISPATCH_69_GUESS 127→0、DISPATCH_16_GUESS 36→0。
   分版 VB1 81.59%（不變）／VB2 **99.37%**／VB3 **97.65%**。
   WEBMANIA 90.21→98.29%、POVCAD 91.99→98.14%、
   ESUNITS 93.48→95.82%、WMORTPRO 98.96→99.76%、
   netnote 89.98→100%。

## 1. 選樣

archive.org `*_ZIP` 池：zip9192（1991–1992）stride 2–3/4、
zip9294（1992–1994）stride 2–3/10、zip9596 stride 0/10
（stride 以 v33 後 sorted unused 清單計；VB1 pool<7 於
選樣／量測前追加 zip9294_3s10、zip9192_3s4 兩批），
共試取 1,385 筆候選（`candidates_*.json` 5 檔、
`fetch_*.log`）。NE import 驗版本，URL／archive id／zip 與
exe bytes+SHA-256 全登記 `sources.json`（含排除 1,364 項）。
選樣規則量測前定案（`make_sources.py`）：fresh hash、
basename 未見、distinct zip+basename 取最大 exe、非
installer、競品/runtime 排除、exe≤2MB、每版依 exe bytes
排序等距取 7（pool distinct VB1 10／VB2 7／VB3 20）。

| 樣本 | 版 | v33 | 修後 | 來源 |
|---|---|---|---|---|
| NDWFRESH | VB1 | 26/36 72.22% | 同 | NDWFRESH_ZIP |
| WAVCONSH | VB1 | 83/148 56.08% | 同 | WACOSH11_ZIP |
| ACCOUNT | VB1 | 179/267 67.04% | 同 | ACCOUNT_ZIP |
| GRAFFITI | VB1 | 239/362 66.02% | 同 | GRAF10_ZIP |
| MB-VIEW | VB1 | 479/592 80.91% | 同 | MBVIEW13_ZIP |
| FONTMGR | VB1 | 1866/2322 80.36% | 同 | FM20B_ZIP |
| PA | VB1 | 3293/3829 86.0% | 同 | PA50_ZIP |
| SURFINST | VB2 | 47/47 100% | 同 | SURFSUP_ZIP |
| INSTLOCK | VB2 | 54/54 100% | 同 | WLOCK15U_ZIP |
| KICKSTAR | VB2 | 312/313 99.68% | 同 | KS27_ZIP |
| SCFILE | VB2 | 489/494 98.99% | 同 | SCFILE11_ZIP |
| POVCAD | VB2 | 2032/2209 91.99% | 2168/2209 98.14% | POVCAD1B_ZIP |
| POWER | VB2 | 1334/1336 99.85% | 同 | PWRSTRIP_ZIP |
| WMORTPRO | VB2 | 5326/5382 98.96% | 5387/5400 99.76% | WMORTPRO_ZIP |
| VBSAMPLE | VB3 | 6/6 100% | 同 | COMBO10_ZIP |
| WAVES2 | VB3 | 303/303 100% | 同 | WAVES2_ZIP |
| CRO_2 | VB3 | 414/417 99.28% | 同 | CRO_2_ZIP |
| MDBAUDIO | VB3 | 435/436 99.77% | 同 | MDBAUDIO_ZIP |
| netnote | VB3 | 386/429 89.98% | 429/429 100% | NN15SH_ZIP |
| ESUNITS | VB3 | 4557/4875 93.48% | 4671/4875 95.82% | ESUNITM_ZIP |
| WEBMANIA | VB3 | 7766/8609 90.21% | 8462/8609 98.29% | WMNIA15A_ZIP |
| **合計** | | **91.25%** | **94.43%** | desync 0→0 |

樣本存放 `work_v34/d_blind/samples/<archive_id>/`（zip 原檔
＋`extracted/`，含未選候選，不打包不上傳）。

## 2. 修法（handler 證據）

證據：VBRUN200/300 handler segment 靜態反組譯
（`probe_windows*.log`）、盲測上下文與 pseudo
（`probe_ctx*.log`、`probe_pseudo*.log`）。

1. **VB3 kind0E 索引屬性 0x4DC4/0x4DA0/0x4D69**
   GET_PROP_IDX_D：entry kind word 000E、lods dim/desc
   解析物件元素 push far，operand=[dim,desc]，堆疊只彈
   索引（同 4D51 descriptor-obj 形，渲染分流擴充）。
   WEBMANIA `ctl(i).Prop="…"` x576、netnote x43、
   `desc("key")` x7。
2. **VB3 kind0E/0F 區域陣列 0x05D2/0x055B load、
   0x0624 store**：lods dim→cx/desc→bx、mov di,[bx]、
   lds [bp+di]、cmp cl,[bx+4] 型別檢查 je 尾，同
   05E6/0638 LOAD_ARRAY_ELEM_VARIANT 入口形；ESUNITS
   二維 Variant 陣列（74+42+3）。
3. **VB3 LBound 0x0AE4/0x0AE9**：push 1／ax=BE call
   6E58，與 UBound 0AEF/0AF4（ax=DB call 6E4D）成對，
   ESUNITS LBound/UBound 並列語境；原
   DISPATCH_16_GUESS 升級，新增 LBound 渲染。
4. **VB3 Str$ 型別 stub 0x0EB9 id69 Integer／0x0F25
   id70 Long／0x0F94 id71 Single**：mov ax,006A call
   793F id byte+1，id71 本體 0F97、id72 Double、id73
   Currency 同族已定案；WEBMANIA
   `"cmdCustom("&Str$(i)&")"` 語境，原
   DISPATCH_69_GUESS 升級。
5. **VB3 0x6CAF kind13 陣列位址**（mov ax,0013/0413，
   operand=[0x8000,desc] 同 077A LOAD_ARRAY_ELEM_ADDR_B，
   ESUNITS LBound/UBound 前 x32）；**0x505F 區域物件
   釋放**（lods desc add bp,bx call 507C 型別表走訪，
   LOCAL_RELEASE 串列尾 x7）。
6. **VB2 kind0E/0F 區域陣列 0x03F9 load、0x0682/
   0x021E/0x0455 store**（POVCAD family 主體）；
   **0x3C37 STR_EQ**（mov ax,0026 call 3BCD je dec
   ax/push，Select Case 字串相等 x55）；**0x3392
   IF_TRUE_BRANCH**（kind46 pop cx jcxz skip operand、
   非零跳標籤，新增渲染，x30）；**Print stub
   0x5372/0x533D Single、0x5344 Double、0x5352 Long**
   （ax85/83 fstps、ax6E 落入 fstpl 尾、al6D 同 VB3）；
   **0x1AC8 FOR_SINGLE_SETUP**（fld1/ax3F，operand
   6→4，第三字原誤讀 BOS token）；**0x1D8C/0x1D8F
   NEXT_SINGLE**（kind4E 入口/code）。

## 3. 量化與回歸

- 盲測前後：`blind_before.json/.log`、`blind_after.json`
  （19 支全量＋ESUNITS/WEBMANIA 單支合併，log 分檔）。
- 全量 quant 395 支（374＋新21）：`quant_v34.py
  <decoder> <out.json>` 已備並啟動（PID 5418，寫
  `quant_after.json`）；交付時因多路 quant 共用 CPU
  嚴重節流尚未跑完，整合時請待其完成或重跑，並與
  v33 quant 逐支對照退步。盲測量化與 test 回歸已完成。
- 回歸：`test_decoder.py`（副本、路徑調整）**254 PASS、
  ALL PASS**（`test_decoder.log`）。GUI 未改；整合時
  GUI 若有共用 token 表須同步新 mnemonic（LBOUND_FN/
  LBOUND_FN_DIM/IF_TRUE_BRANCH/LOCAL_CLEANUP_OBJ_C，
  其餘沿用既有渲染）。

## 4. 未解

1. unknown 殘約 103：ESUNITS 0x786F x52（ax=0138
   Variant dispatch，三引數回 int、比 0 語境，疑 InStr
   類未證不硬命名）、0x740A x32（陣列描述子解析尾，
   身分未證）、0x7223/0x7336/0x73A7 等小量；CRO_2 x3、
   WEBMANIA x1、SCFILE VB2 x1。family 殘 7（POVCAD
   0x312D x5、0x343B/0x40C6 各 1）。
2. 既有長尾未動：VB1 81.59%（comment_only 1,385）、
   parse_error 12（VB1）、DISPATCH_126_GUESS 26
   （WMORTPRO）、VARIANT_TABLE_OP_GUESS 13、
   expr_operand_lost 50、bare_residual 28。
3. 來源池尚餘：zip9294 stride 4–9/10、zip9596 stride
   1–9/10、zip97_98、descvbx/vbrun300txt 可供後續。
