# VB 解碼器第二十九輪 C 路：IDE 可開證據 + NE packer（Shrinker/WinLite）

工作目錄 `work_v29/c_ide_ne/`。主程式未改（vb1_decoder.py SHA-256
`b0a976a1ded869f2963dd227aab375ad783c95413987b3417f546cca9832d607`、
vb1_gui.py `1ed76c4514768b6b7667f91f2f97bf97fcf91045398a684f670757c109c36b9d`）；
修正只在副本 `vb1_decoder.py`（SHA-256
`343c24b29ca4978e3b3777be5ffd005c1a7cce2cbc2c774948c79105b1149e86`）
與 `vb_decoder_v29_c.patch`（372 行，SHA-256
`80ef96b8fbfb0f80877edc1d21937a22ff5eee37b8f5d9afe6539e2652e6db7d`，
套用到乾淨主程式副本與修改後副本 byte-identical，cmp 通過）。
樣本/runtime/VBX 只靜態分析、絕不執行；不打包、不發布。
競品只學公開宣稱，未拆核心、不宣稱超越未實測。

**IDE 實開未測**：本機無 VB3/VB6 IDE。本輪只做格式規格對照 +
往返/strict 擴大檢查，**不得宣稱 IDE 可開已證實**。

## 結論

1. **Shrinker NE segment 解包完成（真樣本驗證）**：loader 反組譯
   證實封裝 segment = raw DEFLATE（RFC1951）。v28 仍未解的
   Shrinker/WinLite 中 Shrinker 已解；WinLite 維持僅偵測
   （證據推進見下）。
2. **匯出往返擴大 67→109 支**（加 v27 盲測 21 + v28 盲測 21），
   strict 115→125 種；修 MAK 8.3 檔名（283+2 項）、負尺寸、
   程式碼長行折行。strict **435,778/435,789**，剩 11 項皆
   原版證據值（TabIndex 重複 9、VBX 9 字檔名 2），不改值。

## 1. Shrinker NE 解包（實質修正）

依據：SHRINK16.DLL seg1 loader 靜態反組譯（v28
`shrink_loadappseg_dis.txt`/`shrink_core_dis.txt` + 本輪補
0x552 入口/0xb4c 主迴圈，存 `shrink_entry_dis.txt`/
`shrink_main_dis.txt`）逐常數對照 DEFLATE，非執行樣本：

- LoadAppSeg（0x154）：segment flags **bit3（0x8）= 封裝標記**，
  有標記者呼叫 0x552 解壓、無者 stored 直讀（seg5 實證）。
- 解壓核心 0xb4c：BFINAL 1bit + BTYPE 2bit（0 stored/1 fixed/
  2 dynamic/3 錯誤跳 0xab0）；fixed litlen 288
  （8×144+9×112+7×24+8×8）/dist 32×5（0x986 填表）；dynamic
  HLIT 5bit+257、HDIST 5bit+1、HCLEN 4bit+4（0x9ce），
  code-length 順序表 @0xad =
  16,17,18,0,8,7,9,6,10,5,11,4,12,3,13,2,14,1,15，
  repeat 16/17/18 extra 2/3/7（0xa47/0xa55/0xa62）；
  length 符號 257..285 extra 表（0x93e）、dist extra 表
  （0xab8）、stored LEN/NLEN 補數檢查（0xb1b）。位元流
  LSB-first（0xb00/0xb07/0xbcc）。與 RFC1951 全數一致，
  即 segment 資料為 raw DEFLATE（無 zlib 表頭/adler）。
- reloc：segment 資料後 count + 標準 8-byte 記錄、無 XOR
  （v28 證據，loader 100 筆分塊讀入）。
- 重建比照 PKLite：prefix + 解壓 segments + 原樣 reloc +
  trailer、清 self-loading 與封裝 bit3、loader segment 保留；
  輸出不足 alloc 時 loader 零填，重建長度取實際輸出。
  產出供靜態分析，不保證可執行，明標。
- 附帶修正：空資源表時 resource_tab 指向 resident name 表
  （SHRINK16 兩者同 lf+0x70），原 PKLite 路徑會誤解析名字表；
  `_ne_parse` 補 `resident_tab`，Shrinker/PKLite 皆加 guard。

真樣本驗證（SHRINK16.DLL，v26 下載登記樣本，只靜態分析）：

| segment | 封裝→輸出 | alloc | reloc |
|---|---|---|---|
| seg2 | 30,413→49,888 精確消耗 | 49,888 | 24 |
| seg3 | 1,914→2,256 精確消耗 | 2,256 | 0 |
| seg4 | 3,205→3,904 精確消耗 | 3,904 | 0 |
| seg5 stored | 17,152 原樣 | 17,152 | 0 |
| seg6 | 1,557→62,444 精確消耗 | 62,444 | 4 |

整檔 58,224→139,623 B，trailer 9 B 保留，reloc 合理
40/40（含 seg1 12），解包後 segment 異常 0。
`detect_ne_packer` Shrinker 改 `unpackable=True, verified=True`；
`unpack_ne_packed` 分派至 `unpack_shrinker_ne`（截斷/超 alloc/
串流未結束皆 raise 明標）。**僅 1 支真樣本**，多樣本未驗證；
SHR3@48 推定型維持僅偵測。

## 2. WinLite（證據推進，格式仍未解）

WINLITE.EXE（30,224 B）靜態證據補齊（反組譯存
`winlite_loader_dis.txt`）：

- segment 佈局：seg1 loader @0x5a10 len=alloc=3,929；
  seg2 @0x5b0 len=alloc=24,128；seg3 @0x4220
  len=alloc=52,668（超出 EOF、與 seg1/seg2 檔案範圍重疊）。
  即 length 欄為解壓後長度，檔案內為封裝態（與 Shrinker
  length=封裝長度不同型）。
- seg2/seg3 資料非 raw DEFLATE（zlib -15 試解皆
  invalid stored block lengths，靜態試解非執行）。
- BootApp=0xded：掛 INT3 向量（INT 21h AH=35h/25h，
  handler @0xe96），以 INT3 迴圈逐 byte 解密 seg1
  0x58..0xdab 共 0xd53 次（0xe46 `int3; loop`，si=di=0x58
  起）；0x58 起為 identity byte 序（58 59 5a…至 0x716），
  解密後才有 LoadAppSeg（0x847）本體。handler 含 cs 值
  檢查與多層混淆（0xe96 起 pusha/位元運算/回傳位址改寫），
  靜態轉寫未完成，**僅偵測維持**，不宣稱解包；未以模擬器
  執行 loader（原則：樣本絕不執行）。

## 3. IDE 匯出證據（實質修正 + 檢查擴項）

### 3.1 往返擴大與基線量化

109 支 = v23 盲19 + v23-C 8 + v24 盲19 + v26 盲21 +
**v27 盲21 + v28 盲21（本輪新增）**。基線（主程式匯出、
strict v28 115 種）：strict 429,786/429,814，往返
89,880/89,889。新增 42 支帶出新失敗類型：Menu 幾何屬性
16（BONDS SSMenu）、保留字名 1（BLINC Menu 名 Index）、
負尺寸 1（PDHPRO97 Width=-1）、長行 1（tri-yach 1,127B）、
TabIndex 重複新增 8 檔（原版值）。

### 3.2 格式修正清單（實質修正）

1. **MAK 8.3 檔名**：VB2/VB3 IDE 在 Win3.1/FAT 環境，
   .MAK 清單與 .FRM 內 .FRX 參照須 8.3；表單 Name 可 40 字
   但檔名不可。基線 73 個 MAK 專案中非 8.3 檔名
   **283 檔 + 專案檔 2**（OrderForm.FRM、frmAlarmSet.FRX、
   Project8BALL.MAK…）。修正 `_exp_filename`：非 VB6 目標
   表單/BAS/專案檔名截斷 8 字、碰撞數字尾綴唯一化
   （OrderFor.FRM/OrderFo2.FRM）；表單 Name、IconForm、
   Title 不變；FRX 檔名與 FRM 內參照隨 fname 一致。
   VB6 目標不動（Win95+ 長檔名）。剩 2 項 VBX 9 字檔名
   （WTOOLBUTN.VBX、GTOOLBUTT.VBX）為原專案清單證據值，
   截斷將指向不存在檔案，保留不改、strict 明列失敗。
2. **負尺寸改註解**：Width/Height/ScaleWidth/ScaleHeight<0
   （PDHPRO97 picMask Width=-1，原串流證據）改
   `' [invalid-size] …` 註解行保留值，不輸出無效設計屬性。
   exported_comment +1（3,880→3,881）。
3. **程式碼長行折行**：>1000 字元以 VB 續行 ` _` 折在
   字串外運算子處、無可折點拆字串字面值（tri-yach
   1,127B→折行；VidSwitch 885B 字串行亦折）。往返檢查器
   同步識別 `& _` 續行。VB 單行上限 1023 byte（公開文件）。
4. **strict 誤判修正（依證據）**：menu_prop_known/menu_parent
   只適用內建 Menu/VB.Menu（BONDS SSMenu 為 VBX 自訂選單，
   Left/Top/Width/Height 合法）；保留字集合移除 Index
   （BLINC 原版 Menu 名 Index，VB2 IDE 接受之證據）。

### 3.3 strict 檢查擴項（115→125 種）

新增：`mak_filename_83`、`mak_project_filename_83`、
`project_filename_case_exact`、`text_final_crlf`、
`frm_object_line_format`（VB6 `Object = "{GUID}#x.y#0";
"FILE.OCX"`，FirstMate 實證形狀）、`bas_attribute_known`、
`frm_type_enum_balance`、`bas_type_enum_balance`、
`declare_alias_format`、`frm_attribute_before_code`、
`frx_offset_hex_uppercase`。依據：公開 MAK/FRM/FRX/BAS/VBP
格式 + 109 支語料稽核。負例測試證明新檢查會抓
（MAK 非 8.3、Object 行格式、Type 不平衡）。

### 3.4 量化（109 支）

| 口徑 | 內建往返（87 種） | strict v29（125 種） |
|---|---|---|
| 基線匯出跑 strict v29 | 89,880/89,889 | 435,496/435,792 |
| 修正後匯出 | **89,880/89,889** | **435,778/435,789** |

剩餘失敗 11 項全為原版證據值不改：TabIndex 重複 9 檔
（TRIO/que/BONDS×2/BLINC×5，IDE 容忍度未測）、VBX 9 字
檔名 2。匯出統計：parsed_props 74,209、exported_named
70,329（94.77%）、exported_comment 3,881、lost 0、
pictures 1,819。VB1 36 支/VB2 36 支/VB3 37 支。

## 測試

- `test_ide_v29.py` **89 PASS / 0 FAIL**：v28 全部項目
  （PKLite 真樣本/Shortcut/FRX $/合成正負例）+ Shrinker
  真樣本偵測/解包/reloc/截斷 raise 5 + WinLite 僅偵測 2 +
  MAK 8.3/折行 5 + strict v29 負例 3。
- 既有 `test_decoder.py` 副本版（路徑調整）：
  **254 ALL PASS**。
- patch 套用驗證：套用到乾淨主程式副本 byte-identical。
- 未跑 test_samples/test_gui（本輪只動匯出檔名/尺寸/折行
  與 NE 解包；GUI 未受影響）。

## 推定 / 未解 / 跳過待證據

- 推定：MAK 8.3 截斷檔名為 VB3 IDE 可接受（未實測）；
  負尺寸註解化、長行續行之 IDE 容忍度（未實測）；
  cp950 混合編碼（v28 推定維持）。
- 未解：WinLite segment 格式（loader INT3 加密，證據如上）；
  Shrinker 僅 1 支真樣本、SHR3 推定型未解；PackWin NE
  無真樣本（維持）；TabIndex 重複 9 檔與 VBX 9 字檔名 2
  之 IDE 容忍度；MDIForm 判定、VBX 裸檔名搜尋路徑、
  FRM 設計區註解行（既有風險維持）。
- 跳過：真 IDE 實開（無 IDE）；test_samples/test_gui 副本跑。

## 檔案

- `vb_decoder_v29_c.patch` — 主程式 patch（未套用主程式）
- `vb1_decoder.py` — 修改後副本
- `apply_shrinker.py` / `apply_mak83.py` / `apply_format.py`
  — 套用腳本（依序；apply_format 含往返檢查器續行修正）
- `strict_checker_v29.py`（125 種）、`strict_on_exports.py`
- `export_validate_v29.py` / `.json` / `.log` / `exports_v29/`
  （109 支修正後）；`export_validate_v29_base.*` /
  `exports_v29_base/`（109 支基線）；`strict_v29_on_base.json`
- `test_ide_v29.py` — 89 項；`test_decoder_v29copy.py`/`.log`
  — 既有測試副本版 254 ALL PASS
- `shrink_entry_dis.txt` / `shrink_main_dis.txt` /
  `winlite_loader_dis.txt` — loader 靜態反組譯證據
- `verify/` — patch 套用驗證副本

整合注意：(1) strict checker 建議以 v29 取代 v28（125 種 +
Menu/保留字證據修正）；(2) MAK 匯出檔名改 8.3，讀取端若以
表單名推檔名須改讀 MAK 清單（往返檢查器已如此）；(3) Shrinker
NE 已可解包，README/競品對照「Shrinker 僅偵測」敘述需更新，
WinLite 維持僅偵測；(4) IDE 實開仍未測，整合報告不得宣稱
可開已證實。
