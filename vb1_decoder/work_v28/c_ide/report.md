# VB 解碼器第二十八輪 C 路：IDE 可開證據 + NE packer segment

工作目錄 `work_v28/c_ide/`。主程式未改（SHA-256
`62d37d1ffad29d5972c6e75f78e403f848c06dabe492254bec3aa8d7595b3263`，
與 `work_v28/backup_v27_decoder.py` 相同）；修正只在副本
`vb1_decoder.py`（SHA-256
`8d5e23bef540eedc171a9ab67f1431a4071e7ebcb435b362b2fe7d0f6b39050a`）
與 `vb_decoder_v28_c.patch`（471 行，SHA-256
`ba3ba1b221770ad658acc7f8775f66fb547b1529b1e37a73bdb97ab93ad173df`，
套用到乾淨基線副本與修改後副本 byte-identical，cmp 通過）。
樣本只靜態分析、絕不執行（解包只在副本資料上靜態解壓）；
不打包、不發布。

**IDE 實開未測**：本機無 VB3/VB6 IDE。本輪只做格式規格對照 +
往返/strict 檢查擴項，**不得宣稱 IDE 可開已證實**。

## 結論

1. **PKLite NE segment 解包完成（真樣本驗證）**：3 支真樣本
   18 個封裝 segment 全數串流精確消耗、reloc XOR 解碼全數
   合理。v27 仍未解的 PKLite/Shrinker/WinLite 三者中，
   PKLite 已解；Shrinker/WinLite 維持僅偵測（證據推進見下）。
2. **匯出編碼修正**：FRM/BAS 改 cp950 混合編碼，中文註解
   `????` 降級行 17,602→0；strict 檢查 233,975→278,098 項
   （67 支口徑，115 種），新匯出僅剩 1 項已知失敗
   （TRIO 原始 TabIndex 重複，保留證據不改值）。

## 1. PKLite NE 解包（實質修正）

依據：PKUNINST.EXE seg1 loader 靜態反組譯（BootApp=0x87、
LoadAppSeg=0x1bb、解壓常式 0x591）逐指令轉寫，非公開格式
文件、非執行樣本。格式事實：

- segment `length==minalloc` 者 stored 原樣（loader
  0x2f6 cmp 後跳過解壓）；否則首 byte `0x80|n`，隨後 n byte
  為解壓後 append 的暫存尾。**真樣本 n 全為 0**，n>0 路徑
  僅合成測試覆蓋，明標。
- LZ 串流：u16 flag word MSB-first 與資料 byte 交錯，flag
  用盡時在讀資料 byte **之前**先 reload 下一 flag word
  （loader 行為；初版原型誤判距離位元極性 `jae`，修正後
  全通）。bit1=literal 且 byte 取反（`~b`，首段解出
  `DDEFREESTRINGHANDLE` 可讀字串佐證）；bit0=copy，長度
  階梯碼樹 2..36 / `byte+0x24` / `byte=0` 結束，距離
  `(dh<<8|dl)+1`，dh 階梯碼（len=2 時 dh=0）。
- reloc 表在 segment 資料後：u16 count + count×8 byte，
  每 u16 XOR `0x4e54`（"NT"）後為標準 NE reloc 記錄；
  loader seg1 自身 reloc 表不 XOR（原樣搬移）。
- 重建：prefix（含資源/nonresident）+ 解壓 segments +
  標準 reloc 表 + trailer（overlay）+ 清 self-loading；
  loader segment 保留，@66 版權字串與 TNT4@NE+8 保留未清。
  產出供靜態分析，不保證可執行，明標。資源資料不在
  prefix 內之佈局未驗證，raise 明標不硬做。

真樣本驗證（樣本取自 v24/v26 既有下載登記，雜湊與該輪
登記一致；只存 `samples/`，不入公開包）：

| 樣本 | 輸入→輸出 | 封裝 segment | reloc（XOR 解碼合理） |
|---|---|---|---|
| PKUNINST.EXE | 15,200→29,598 | 2/2 精確消耗 | 59/59（含 seg1 原樣 24） |
| PKZIPW.EXE | 341,088→524,387 | 11/11 精確消耗 | 689/689（含 seg1 24） |
| pk250w16.exe（SFX） | 590,132→630,003 | 4/4 精確消耗，trailer 524,353 B 保留 | 204/204（含 seg1 24） |

解出長度多為 alloc−6（另有 −4/−8/−16/−27 與 BSS 型
data segment），與 loader 零填至 alloc 的行為一致；
解包後 NE segment 異常 0、self-loading 已清。
`detect_ne_packer` PKLite 改 `unpackable=True, verified=True`；
`unpack_ne_packed` 分派至 `unpack_pklite_ne`。

附帶修正：`unpack_ne_packed` 對僅偵測 packer 原走通用
stored 路徑**靜默假解包**（SHRINK16.DLL 實證：回傳
58,215 B「segment-length-exact」但內容仍為封裝態）。
改為 raise 明標「segment 格式未解，僅偵測未解包」。

## 2. Shrinker / WinLite（證據推進，格式仍未解）

- Shrinker NE（SHRINK16.DLL，seg1 loader 反組譯存
  `shrink_loadappseg_dis.txt` / `shrink_boot_dis.txt` /
  `shrink_core_dis.txt`）：BootApp=980、LoadAppSeg=340；
  segment flags **bit3（0x8）= 封裝標記**（seg2/3/4/6 有、
  seg5 stored 無且 length==alloc）；解壓核心入口 seg1+0xb4c，
  輸出窗 0x116d..0xa16d（0x9000），符號解碼 0x93e、位置
  解碼 0xab8、canonical Huffman 表建構 0x7d5（code length
  計數→碼表，型式近 LZH/DEFLATE）；reloc 為檔案內
  count+標準記錄、loader 以 100 筆分塊讀入套用，無 XOR。
  完整轉寫未完成，**僅偵測維持**，不宣稱解包。
- WinLite（WINLITE.EXE）：seg2/seg3 length==alloc 但檔案
  範圍重疊、seg3 宣告超出 EOF（異常清單既有）；BootApp
  0xded 含 INT3 解密迴圈（0xe46 `int3; loop`）與 INT 21h
  AH=35h/25h 掛 INT3 向量，loader 本體加密。**僅偵測維持**。

## 3. IDE 匯出證據（實質修正 + 檢查擴項）

### 3.1 編碼：cp950 混合（修 ???? 降級）

稽核 v27 67 支匯出（`audit_v28.py`）：FRM 以 latin1 replace
寫出，偽 Basic 中文註解全降 `?`，引號外 `????` 行
**17,602 行 / 432 檔**（585 個 FRM/BAS 中）；BAS 為 UTF-8，
進原生 ANSI IDE 亂碼（v27 已明標風險）。改
`_exp_encode_text` cp950 混合編碼：中文/全形以 cp950
（繁中 ANSI，zh-TW IDE 可讀）寫出，原字串 latin1 位元組
（U+0080–U+00FF，如 ©/°）單 byte 原樣保留，cp950 無法
表示者降 `?` 計數；`_exp_decode_text` 容錯回讀供往返
檢查。散裝 FRM 匯出同步。復原報告編碼說明同步更新。
新匯出 `????` 行 **0**，最大行長維持 1,017 byte（<1023）。
**推定/風險**：非繁中 ANSI 環境中文註解仍可能亂碼（結構
ASCII 不受影響）；IDE 實開未測，不宣稱編碼已被 IDE 接受。

### 3.2 strict 檢查擴項（103→115 種）

新增：`text_encoding_roundtrip`（回讀重編碼 byte 一致）、
`text_no_qmark_run`（引號外 ????；原始字串 `"????"` 如
Seekwell13 Filterform 為合法字面值，不判）、
`text_line_length`（≤1023 byte）、`menu_prop_known`
（Menu 屬性集合，語料 941 個 Menu 僅 7 種屬性）、
`menu_parent`（父層 Form/Menu）、`beginproperty_known`
（僅 Font，匯出器不變量）、`frm_code_proc_balance`、
`declare_has_lib`、`begin_name_length`（≤40）、
`begin_name_not_reserved`、`size_nonnegative`、
`enum_prop_integer`。依據：67 支語料稽核（Menu 屬性、
BeginProperty 238 全 Font、程序平衡 6,781/6,781、
Declare 434 全含 Lib、控制項名無保留字/超長、尺寸無負值）
+ 公開 VB 格式。負例測試證明新檢查會抓（????/Menu 非法
屬性/超長行）。

### 3.3 量化（67 支，同 v27 口徑重新匯出）

| 口徑 | 內建往返 | strict 獨立 v28 |
|---|---|---|
| 67 支新匯出 | 57,832/57,833（87 種） | **278,097/278,098（115 種）** |
| v27 舊匯出跑 strict v28 | — | 277,665/278,098 |

唯一失敗仍 TRIO `frm_tabindex_unique`（原始值重複）。
新檢查抓舊偏差：`text_no_qmark_run` 舊匯出失敗
432/585 檔，新匯出 0；其餘新檢查舊匯出全過。
匯出統計不變：parsed_props 49,040、exported_named
46,513（94.85%）、exported_comment 2,527、lost 0、
pictures 1,188。
註：`export_validate_v28.json` 內 strict 聚合為
278,095/278,098，因驗證執行中途修正 qmark 檢查排除
引號內字面值（Seekwell13 等 2 檔）；上表為修正後
strict 對 `exports_v28/` 重跑結果
（`strict_v28_on_v28_exports.json`）。

## 測試

- `test_ide_v28.py` **78 PASS / 0 FAIL**：v27 全部 58 項
  （Shortcut/FRX $/合成正負例）+ 編碼 3 + PKLite 合成
  暫存尾 1 + 真樣本偵測/解包/reloc 合理 9 +
  Shrinker/WinLite 僅偵測 raise 4 + strict v28 負例 3。
- 既有 `test_decoder.py` 副本版（`test_decoder_v28copy.py`，
  路徑調整）：**254 ALL PASS**。
- patch 套用驗證：套用到乾淨 `backup_v27_decoder.py`
  副本，與修改後副本 byte-identical。
- 未跑 test_samples/test_gui（本輪只動匯出編碼/NE 解包；
  GUI 未受影響）。

## 推定 / 未解 / 跳過待證據

- 推定：cp950 混合編碼為繁中 IDE 可接受（未實測）；
  PKLite 暫存尾 n>0 佈局（僅合成）；串流 Shortcut 碼 =
  MenuAccel 表（v27 推定維持）。
- 未解：Shrinker NE Huffman/LZ 完整格式（核心已定位、
  未轉寫）；WinLite segment 格式（loader INT3 加密）；
  PackWin NE 無真樣本（維持）；MDIForm 判定（Seekwell13
  `MDIForm1.FRM` 寫成 `Begin Form`，維持）；VB2/VB3 字串
  FRX $ 前綴有無；未對映 VBX 的 VB6 GUID（不捏造）；
  TRIO TabIndex 重複 IDE 容忍度。
- 已知風險（保留不強修）：FRM 設計區註解行（語料設計段
  註解 11,950 行，承載證據標記，IDE 容忍度未測）；VBX
  裸檔名搜尋路徑；非繁中 ANSI 中文註解亂碼。
- 跳過：真 IDE 實開（無 IDE）；test_samples/test_gui 副本跑。

## 檔案

- `vb_decoder_v28_c.patch` — 主程式 patch（未套用主程式）
- `vb1_decoder.py` — 修改後副本
- `apply_edits.py`（PKLite）/ `apply_edits2.py`（編碼+raise）
  / `apply_strict_edits.py` — 套用腳本（依序）
- `strict_checker_v28.py`（115 種）、`strict_on_exports.py`
- `export_validate_v28.py` / `.json` / `.log` / `exports_v28/`（67 支）
- `strict_v28_on_v28_exports.json` / `strict_v28_on_v27_exports.json`
- `test_ide_v28.py` — 78 項；`test_decoder_v28copy.py` / `.log`
  — 既有測試副本版 254 ALL PASS
- `audit_v28.py` / `audit_v28.json` — 67 支逐欄稽核
- `proto_pklite.py` — PKLite 解壓原型（轉寫驗證過程）
- `shrink_*_dis.txt`、`shrink_seg1.bin`、`winlite_seg1.bin`
  — loader 靜態反組譯證據
- `samples/` — PKLite/Shrinker/WinLite 真樣本（靜態分析用，
  不打包不上傳；來源與雜湊見 v24/v26 下載登記）
- `verify/` — patch 套用驗證副本

整合注意：(1) strict checker 建議以 v28 取代 v27
（編碼回讀 + 12 種新檢查）；(2) FRM/BAS 編碼由
latin1/UTF-8 改 cp950 混合，讀取端（GUI/其他工具）若以
UTF-8 開 BAS 中文註解將亂碼，結構解析不受影響；
(3) PKLite NE 已可解包，README/競品對照「PKLite 僅偵測」
敘述需更新，Shrinker/WinLite 維持僅偵測；
(4) IDE 實開仍未測，整合報告不得宣稱可開已證實。
