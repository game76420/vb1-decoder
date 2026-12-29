# VB 解碼器第二十六輪 E 路：新盲測／回歸量化

日期：2026-12-30。工作目錄 `work_v26/e_blind/`，只改副本
`vb1_decoder.py`（SHA-256 `26dbc9ab…b886`），根目錄 v25 本體
未改（SHA-256 `cde87a3b…03d7`，與 `backup_v25_decoder.py`
相同）。修法以 `vb_decoder_v26_e.patch`（181 行，
`apply_patch.py` 套回 v25 基線逐位相同已驗 PATCH_REPRO_OK）
交付。樣本/runtime/VBX 只靜態分析、絕不執行、不打包、
不上傳公開包；來源全登記 `sources.json`。

## 結論先行

1. **新盲測 21 支**（VB1 7／VB2 7／VB3 7，exe SHA-256 不在
   既有 1,348 hash 盤點內、630 內層與 archive ID 不在歷輪
   已用清單內）：v25 本體 restored
   **20,603/22,062＝93.39%**、**desync 1**、表單 128、
   控制項 2,606、parse_error 21。
2. **缺口已修**：VB3 token 0x0D43 operand 0→4（DISKERS
   desync **1→0**，段尾截斷後續程序全找回，分母
   1,635→2,263）；VB3 0x3654 ASSIGN_REF_MODE4 定案
   （GIFWEB 94.90→96.67%）；早期 VBTOOLS 類別
   MhCard/Threed/HScroll/VScroll/Input＋ImageMan 型別表
   （WINSHARK parse_error **21→0**、GIFWEB ImageMan 串流
   2/2 走完）。修後 **21,290/22,690＝93.83%**、desync **0**、
   parse_error **0**（分母 +628 為 desync 截斷段找回，
   非口徑變更；restored +687）。
3. **quant 腳本已備**：`quant_v26.py <decoder> <out.json>`
   跑 185＋v25 盲 21＋新 21＝**227 支**（plan 已驗 227，
   VB1 75／VB2 74／VB3 78），agg 含
   all185/all206/all227/blind25/blind26 及各版別與歷輪組，
   供整合後同口徑對照（v25 全 206 支 92.87%、v25 新盲
   修後 94.96%）。本路未跑全語料（整合後跑）。

## 1. 新盲測選樣與量化

選樣：630 合輯未用內層全試取 132 個（歷輪已用 367＋
v25 試取 132 後僅剩 132，本輪 start0/1 step2 各 66，
630 池至此枯竭）＋archive.org advancedsearch VBRUN300
未用單品 14 個（VB1/VB2 未用 `*_ZIP` 池仍為 0、VB3
未用池 28）。NE import 驗版本（VBRUN100/200/300），
來源 URL／archive id／zip 與 exe bytes+SHA-256 全登記
`sources.json`（含排除候選 140 項）。選樣規則量測前
定案（`make_sources.py`）：fresh hash、distinct zip 取
最大 exe、非 installer/patch、排除已見 app 異版
（FMONSTER/DOCUTHEK），每版依 exe bytes 排序等距取 7 支。

| 樣本 | 版 | v25 restored | 修後 restored | desync | 表單/控制項 | parse_err | 來源 |
|---|---|---|---|---|---|---|---|
| WINSHARK | VB1 | 374/437 85.58% | 同 | 0→0 | 4/55 | 21→0 | 630/WINSHARK.ZIP |
| JACK | VB1 | 1391/1492 93.23% | 同 | 0→0 | 2/39 | 0→0 | 630/JACKMAT.ZIP |
| BATSAT | VB1 | 592/726 81.54% | 同 | 0→0 | 3/44 | 0→0 | 630/BGAMES.ZIP |
| 21DEMO | VB1 | 240/296 81.08% | 同 | 0→0 | 3/36 | 0→0 | 630/21DEMO2.ZIP |
| WINWHEEL | VB1 | 1016/1169 86.91% | 同 | 0→0 | 10/192 | 0→0 | 630/WINWHEEL.ZIP |
| NUTS | VB1 | 385/543 70.90% | 同 | 0→0 | 2/61 | 0→0 | 630/NUTS.ZIP |
| UNO | VB1 | 983/1142 86.08% | 同 | 0→0 | 7/184 | 0→0 | 630/UNO11.ZIP |
| COMPOUND | VB2 | 333/337 98.81% | 同 | 0→0 | 4/32 | 0→0 | 630/COMPOUND.ZIP |
| TRIO | VB2 | 626/660 94.85% | 同 | 0→0 | 9/312 | 0→0 | 630/TRIO.ZIP |
| CIVEDTOR | VB2 | 1346/1360 98.97% | 同 | 0→0 | 14/198 | 0→0 | 630/CIVEDTOR.ZIP |
| BLACKOUT | VB2 | 2305/2373 97.13% | 同 | 0→0 | 6/219 | 0→0 | 630/BLACKO30.ZIP |
| STATS | VB2 | 1988/1997 99.55% | 同 | 0→0 | 9/211 | 0→0 | 630/STATS25.ZIP |
| SNW | VB2 | 1111/1134 97.97% | 同 | 0→0 | 8/261 | 0→0 | 630/SNW.ZIP |
| WOL | VB2 | 1007/1026 98.15% | 同 | 0→0 | 8/261 | 0→0 | 630/WOL21D.ZIP |
| POLYDICE | VB3 | 107/109 98.17% | 同 | 0→0 | 3/41 | 0→0 | 630/PDICE11.ZIP |
| SECURE | VB3 | 361/383 94.26% | 同 | 0→0 | 5/56 | 0→0 | SECURE11_ZIP |
| GIFWEB | VB3 | 856/902 94.90% | 872/902 96.67% | 0→0 | 5/63 | 0→0 | GIFWEB15_ZIP |
| CRIBBAGE | VB3 | 1249/1302 95.93% | 同 | 0→0 | 5/43 | 0→0 | 630/CRIBW07A.ZIP |
| DISKERS | VB3 | 1447/1635 88.50% | 2118/2263 93.59% | 1→0 | 1/13 | 0→0 | DISKERS_ZIP |
| FONTMAN | VB3 | 2786/2939 94.79% | 同 | 0→0 | 17/241 | 0→0 | FONTMN11_ZIP |
| 8BALL | VB3 | 100/100 100.0% | 同 | 0→0 | 3/44 | 0→0 | 630/8BALLWIN.ZIP |
| **合計 21** | | **20,603/22,062＝93.39%** | **21,290/22,690＝93.83%** | **1→0** | **128/2,606** | **21→0** | |

分版修前→修後：VB1 4,981/5,805＝85.81%（不變，修法在
表單層）、VB2 8,716/8,887＝98.08%（不變）、VB3
6,906/7,370＝93.70%→7,593/7,998＝**94.94%**。
表單覆蓋：128 表單、2,606 控制項、生成控制項名 0；
parse_error 修後 0。8BALL 100% 已核：statements 100、
reasons 空（小樣本，名稱層不在 restored 口徑，明標）。

## 2. 系統性錯誤分類（修前 reasons）

- **desync 1**（DISKERS）：VB3 0x0D43 IF_FALSE_INT_C
  operand 模擬少計雙目標字（VB2 已 override 4、VB3 漏），
  段解碼截斷、後續 16 程序全失（分母被低估 628 句）、
  unknown 46 多為 operand 誤讀——本輪最嚴重系統性錯誤，
  同 v25 NEXT_SINGLE 型態（家族成員漏 override）。
- **parse_error 21**（WINSHARK）：早期 VBTOOLS.VBX 類別名
  MhCard（18）/Input（2）/HScroll（1）/Threed（1）型別表
  缺（後期同序類別 MhCardDeck/MhThreed 已有表，早期名
  未入）；另 GIFWEB ImageMan 串流 2/2 parse_error
  （控制項層未計、串流層發現）。
- **unknown 83**（VB3 78）：DISKERS operand 誤讀為主＋
  GIFWEB 0x3654×16（ASSIGN_REF stub 家族缺 MODE4 入口）；
  修後 unknown **83→26**、call_unresolved 43→0（desync
  找回段內呼叫全解析）。
- **既有長尾（本輪未修，非新系統性錯誤）**：
  call_indirect_unresolved 151→136、underflow:call_arg
  120（FONTMAN 90）、expr_operand_lost 72→73、
  placeholder_operand 42（BLACKOUT 41）、LODS_OP_GUESS
  38→39、VARIANT_OP_GUESS 30→33、VB1 未 restored 824
  （85.81%，reasons 口徑 VB1 未記錄）。皆 A 路／Tier B
  範疇，本路不以推定灌分。

## 3. 修法（handler/MODEL 證據，副本驗證）

證據：VBRUN200/300 handler segment 靜態反組譯
（`probe_handler.py/.log`，objdump i8086）、VBTOOLS.VBX
與 IMVB3.VBX MODEL 靜態解析（`probe_vbtools.log`、
`probe_imageman.py`）、串流整鏈走完
（`probe_winshark.log`、`probe_after.py`）。

1. **0x0D43 IF_FALSE_INT_C**：VB3 handler 與 VB2 完全
   同構（pop cx; jcxz; add sp,4; jmp d51 雙目標 Select
   dispatch），VB2_OVERRIDE 已有 4、VB3 漏；
   VB3_OVERRIDE 補 4（助記符不改，避免 pseudo 分支
   處理迴歸）。DISKERS desync 1→0、known
   10,918/10,964→14,686/14,691、procs 115→131。
2. **0x3654 ASSIGN_REF_MODE4**：dispatch stub 家族
   （prefix `26 ad 83 f8 ff 74 01 50`＋call 7958＋id
   byte 0x63，dispatch id100，同 VB2 0x34CE MODE4 與
   VB3 0x3662/3670/367E MODE6/5/7 stub 形，stride 14）；
   GIFWEB unknown 21→5、restored +16。
3. **VBTOOLS 早期類別型別表**：隨包 VBTOOLS.VBX
   （101,392 B，SHA-256 862e4a09…d88b）MODEL pprops
   （MhCard 20 槽、Threed 40 槽、H/VScroll 21 槽、
   Input 44 槽字母序即 pid 序）與後期 MhCardDeck/
   MhThreed 同序；23 條串流整段走完定案（MhCard
   1 u16/2 geom8/6 Enabled/9 TabIndex/10 Autosize
   bool/11 CardBack；Threed 37 MultiLine bool/2 geom8/
   21-24,35 color/25-28,30,39 u16/33 Caption str；
   HScroll 2 geom8/11 TabIndex/14-17,20 i16；Input
   1 BorderStyle/23 PassChar 寬度 1/34 ScrollBars/
   35 MultiLine/36 Alignment/39 WordWrap/15 geom8/
   16,19,20 str/17,18 u16/25 TabIndex/29 TextLen
   i32=32767）。未儲存槽僅入共通代碼語意型別明標；
   PassChar str 空字串形亦走完、語意歧義明標；
   VScroll 無盲測串流、MODEL 對稱入表明標。匯出補
   屬性名表、caption pid（Threed 33）、tab pid、EV
   對映、font pid（Threed 11/Input 8）、顏色對映、
   類別檔 VBTOOLS.VBX。WINSHARK 串流 40/63→63/63
   parse_ok。
4. **ImageMan 型別表**：隨包 IMVB3.VBX（247,424 B，
   SHA-256 803731f7…ecba）MODEL 90 槽與既有匯出名表
   吻合；2 條串流整段走完（2 BackColor color/3 geom8/
   7 Visible/21 TabIndex/23 Picture u8 旗標（pic 形
   走不完）/28-31 Scale i32/32-34,47,70,72,77-79 u8/
   80 Quality u16＋ff00 尾段）。GIFWEB 串流
   99/101→101/101 parse_ok。

## 4. quant 腳本（整合後跑）

`quant_v26.py <decoder_path> <out.json>`：以
`work_v24/collect185.py:plan166()`（實 185 支）＋
v25 `sources.json` 21 支＋本路 `sources.json` 21 支
＝227 支，Pool(4) 平行，agg 含 all185/all206/all227/
blind25/blind26、各版別（all185_VB*／all206_VB*／
all227_VB*／blind25_VB*／blind26_VB*）、main31 與歷輪
盲測組，每支含 restored/desync/forms/controls/
parse_error/reasons。plan 已驗證 227 支（未跑全語料，
待整合本體）。

## 5. 交付物與測試

- `vb_decoder_v26_e.patch`（181 行）＋`vb1_decoder.py`
  副本＋`apply_patch.py`（基線重跑逐位相同）＋
  `apply_edits.py`（錨點編輯腳本，可重現副本）。
- `sources.json`（21 支來源/zip/exe bytes+SHA-256/NE
  import、排除 140 項）、`existing_inventory.json`
  （1,348 hash/241 ID/630 已用 498）、
  `blind_before/after.json`＋`.log`、`candidates_*.json`、
  `search_VBRUN*.json`、`fetch*.log`、`probe_*.py/.log`、
  `quant_v26.py`、`measure_blind.py`、`make_sources.py`。
- 回歸：`test_decoder.py`（副本、路徑調整）**254 PASS、
  ALL PASS**（`test_decoder.log`，與 v25 同數）。GUI
  未改；整合時 GUI 共用段需同步 VBX 型別表/EV/font/
  顏色對映（同 v24 PicBtn／v25 StatusBar 模式），
  token 修法（0x0D43/0x3654）GUI 若有共用 token 表
  亦須同步。

## 6. 未解

1. Input PassChar23 型別語意歧義（u8／str 空字串形皆
   走完，僅定寬度）；VScroll 型別表無串流驗證
   （MODEL 對稱）；MhCard Value12/Suit13、Threed
   BorderColor20/TextColor36/Min29/Value31 等未儲存
   槽未入表（同 MhCardDeck/MhThreed 既有缺口）。
2. unknown 殘 26、call_indirect 136、underflow:call_arg
   120 等既有長尾未動，待 A 路證據。
3. 全語料 227 支量化待整合後以 `quant_v26.py` 跑；
   本路修法對既有 206 支的影響未量（0x0D43 operand
   變更可能影響舊 VB3 樣本 desync/unknown，整合 quant
   須對照；VBX 新類別名可能使舊樣本 parse_error 下降）。
4. 630 合輯內層已全試取（631/631），VB1/VB2 archive
   單品池枯竭、VB3 單品未用池剩 14；後續盲測需新
   合輯來源（如 wingames3 等其他合輯）。
