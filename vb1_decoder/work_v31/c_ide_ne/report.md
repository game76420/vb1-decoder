# VB 解碼器第三十一輪 C 路：IDE 可開證據 + WinLite token 格式

工作目錄 `work_v31/c_ide_ne/`。主程式未改（vb1_decoder.py
SHA-256 `99d49e215f80863621793355961880dea3aa9dd8200f6bd7178445e1d0d227fa`
＝ `work_v31/backup_v30_decoder.py`）；修正只在副本
`vb1_decoder.py`（SHA-256
`c6ee1683b50454a9c69cf016e1aa2b7f5d49f1733dec472db89363b5fed5155f`）
與 `patch_decoder.diff`（122 行，套用到乾淨備份副本
byte-identical，cmp 驗證）。樣本只靜態分析、絕不執行
（含不以模擬器執行 loader）；不打包、不發布。競品只學
公開宣稱，未拆核心、不宣稱超越未實測。

**IDE 實開未測**：本機無 VB3/VB6 IDE。本輪只做格式規格對照 +
往返/strict 擴大檢查，**不得宣稱 IDE 可開已證實**。

## 結論

1. **WinLite token 格式仍未解，但卡點證據大幅推進**：
   segment 尾段明文 reloc 表靜態定位（seg1 15 筆、seg2
   78 筆、seg3 疑 1 筆），串流終點由此確定；BootApp 明文
   段解析出 Virus Armor INT3 解密區間（seg1
   0x58..0xDA9 共 3,409B，LoadAppSeg 0x847 在加密區內）；
   經典 byte-LZSS 全參數網格 + 既有 PKLite/PackWin/MS
   LZSS/LZHuff/DEFLATE 試解皆不符（reloc oracle 命中 0），
   與 Virus Armor 專利「compress + encrypt + seed」一致：
   本樣本串流本體疑經加密，token 無法由密文反推。
   **僅偵測維持，不宣稱解包。**
2. **第二真樣本搜尋未果（新查證）**：Internet Archive
   pcwoct95（PC World 1995-10 CD）ROSENTHL/WINLITE/
   WINLITE.EXE 以 Range 取單檔，SHA-256 與既有樣本相同
   （45fe9705…f280，同一支）；同 CD 其他 Rosenthal 產品
   （CLEANER/MASTER/SYSMON/UN_DUP 為 DOS、UNINSTAL 為
   未封裝 NE）皆非 WinLite 封裝。WINLITE2.ZIP 公開索引
   存在（discmaster/BBS 清單）但無可直接下載來源；
   plain（無 Armor）WinLite 封裝檔仍無公開樣本。
3. **匯出往返擴大 151→172 支**（補 v30 盲測 21），
   strict 127→137 種（新增 10 種，依據 151 支稽核）：
   strict **789,416/789,426**（136 種實際觸發），剩餘
   10 項皆原版 TabIndex 同容器重複（保留原版值、明列，
   不自行改值；新增 ARCHIVER LaunchPad 1 檔）。
   另修往返檢查器 VERSION 誤判真 bug（ACCIS code 段
   `VERSION.prop_0370` 覆寫版本，4 項誤判→0）。

## 1. WinLite（證據推進，格式仍未解）

### 1.1 明文 reloc 表定位（新證據，實作於 winlite_layout）

每 segment 檔案空間尾段為明文 reloc 表：u16 count +
count×8 byte 記錄，記錄格式 `[flags][type][offset u16]
[segment/module u16][target/ordinal u16]`（type 0=internal、
1=import ordinal；flags 3 為主、另有 5/2）。表尾距次一
segment/資源邊界 <32B（sector 對齊填充，填充 byte 非零、
疑 checksum/殘留，明標未證）。

| segment | 檔案空間 | 宣告長 | reloc 表起點 | 筆數 | trailer |
|---|---|---|---|---|---|
| seg1 loader | 4,080 | 3,929 | 3,929（＝宣告長） | 15 | 29 |
| seg2 code | 15,472 | 24,128 | 14,837 | 78（import 77+internal 1） | 9 |
| seg3 data | 6,128 | 52,668 | 6,104（推定） | 1（推定） | 14 |

- seg1 記錄佐證語意：internal 記錄 offset 8→seg1:0x847
  （LoadAppSeg）、offset 4→seg1:0xDED（BootApp）、
  offset 0x14→seg1:0xD87（EntryAddrProc），與 SELFLOADHEADER
  三欄一致；import 記錄 offset 0xDB3 起每 6B 一筆，對應
  thunk 表 `ff ff 00 00` far ptr 佔位（明文段）。
- seg3 單筆 `[02 00][0x224C][seg3][0]` 型式合理（data 段
  far ptr internal reloc）但僅 1 筆，**推定**明標。
- 由此串流終點確定：seg2 串流 14,837B→24,128B、
  seg3 串流約 6,104B→52,668B（v30 邊界推定修正）。

### 1.2 Virus Armor 解密區間（BootApp 明文靜態解析）

BootApp（seg1+0xDED）為明文：掛 INT3 向量（INT 21h
AH=35h/25h，handler seg1+0xE96）、金鑰衍生（seg1+0x1B
word、neg/ror、與 seg1+0x20 指標所指 word XOR）、
`mov si,0xDAB; push si; lea cx,[si-0x5A]`（cx=3,409）、
`mov si,0x58; mov di,si; int3; loop` 逐 byte 解密
0x58..0xDA9，之後以解密後表（0xDAB 起）還原
SELFLOADHEADER 欄位並 far call 進入。LoadAppSeg
（0x847，含 LZ 解壓常式）與 EntryAddrProc（0xD87）
皆在加密區內。handler 本體高度混淆（以 return
address/flags 為狀態、巢狀 INT3、cs:0x1E=='Y' 檢查等），
靜態轉寫等同模擬執行，依原則不做。
`winlite_layout()` 新增 `armor` 盤點（型式解析：
mov si,imm/push/lea cx,[si+disp8]/mov si,imm/mov di,si/
int3/loop）與每 segment reloc 欄位。

### 1.3 token 試解負結果（靜態試解、非執行）

- 經典 byte-LZSS 網格（C 實作 `brute.c`）：flag 8/16 bit
  × MSB/LSB × literal bit 0/1 × pos 11/12/13 bit ×
  len bias 2/3/18 × 4 種 nibble 佈局 × 距離模式
  （pos+1/pos/反向/ring 絕對）× literal 取反 × ring
  初始化 4 種，共約 1.8 萬組合，以 seg2 import reloc
  offset 處應為 `ff ff` thunk 佔位為 oracle（77 處）+
  串流消耗/輸出長評分：最佳組合 oracle 命中 0、串流
  消耗遠離 14,837，皆非 WinLite 格式。
- 既有解碼器試解：PKLite NE（首 byte 非 0x80|n／距離
  越界）、PackWin LZ（距離越界）、MS LZSS（seg2 產出
  滿長但 58% 空白假影、oracle 0/77；seg3 截斷）、
  MS LZHuff（enctype 未知）、raw DEFLATE offset 0..3
  皆錯誤。
- seg3 串流含 `01 07 06` 三 byte 週期圖樣 148 次
  （零值長段 token 圖樣推定），但無 plain 對照無法定版。
- 公開專利 US 5,359,659（Virus Armor）描述
  compress+encrypt、雙 seed、data table 加密；與本樣本
  「loader 加密 + 串流疑加密 + reloc 明文」佈局一致
  （推定）。plain WinLite（無 Armor）應為純 LZ77，
  但無樣本。

卡點：(1) 唯一真樣本含 Virus Armor，LZ 解壓常式與
串流本體疑皆加密；(2) handler 混淆、轉寫等同模擬
執行（原則不做）；(3) plain 樣本無公開來源。
**僅偵測維持，不宣稱解包。**

## 2. IDE 匯出證據（檢查擴項 + 擴支數）

### 2.1 strict 擴項 127→137 種

新增（依據 151 支 v30 匯出稽核全過或已知例外）：
`frm_version_first_line`、`frm_object_before_begin`
（1,035/1,035）、`geom_prop_numeric`（Left/Top/Client*
38,732/38,732）、`color_prop_format` +
`frm_color_const_defined`（設計區顏色值數值/&H/符號
常數，常數須有 Const 定義；稽核中 BKGNDGRAY 3 例經查
為 code 段賦值非設計屬性，故本檢查本輪語料未觸發、
僅負/正例覆蓋，明標）、
`font_name_quoted`/`font_charset_numeric`（872/872）、
`proc_names_unique`（1,035/1,035）、
`declare_lib_name_format`、`project_forms_before_modules`
（151/151）。負例測試證明新檢查會抓（未定義顏色常數、
幾何非數值、程序名重複、模組在表單前）。

### 2.2 量化（172 支 = v30 的 151 + v30 盲測 21）

| 指標 | v30（151 支） | v31（172 支） |
|---|---|---|
| 樣本 | 151（VB1 50/VB2 50/VB3 51） | 172（VB1 57/VB2 57/VB3 58） |
| parsed props | 110,638 | 123,130 |
| exported named / comment / lost | 105,016 / 5,623 / 0 | 116,627 / 6,504 / 0 |
| named ratio / name-known | 0.9492 / 0.9615 | 0.9472 / 0.9608 |
| pictures | 2,634 | 2,795 |
| 往返（87 種） | 132,427/132,436 | 146,278/146,288 |
| strict | 655,450/655,459（127 種） | **789,416/789,426（137 種，136 觸發）** |
| strict 失敗 | 9（TabIndex 原版值） | 10（同左 +ARCHIVER LaunchPad） |

往返分母口徑註：151 支子集以 v31 解碼器重匯出為
132,344/132,353（與 v30-C 副本數字差異來自 v30 整合
後解碼器變更，非本路）；172 支往返失敗 10 項全為
TabIndex 同容器重複。v30 盲測 21 支 strict
76,090/76,091（唯一失敗 ARCHIVER TabIndex）。
新檢查觸發量：geom 42,802、color 14,568、proc 唯一
1,515、Declare Lib 957、Font Name/Charset 各 916、
VERSION 首行/Object 前置各 1,173、表單在模組前 172，
全過。

往返檢查器真 bug 修正（實質修正）：`parse_text_frm`
舊邏輯以任何 VERSION 開頭行覆寫 FRM 版本，ACCIS
（v30 盲測）ACCESS1.frm code 段
`VERSION.prop_0370 = ACCIS_VERSION` 使 target_vb6
誤判 False，frx_ref_quoting/frx_payload_magic 誤判
4 項。改為僅首個 `VERSION <d.d>` 整行；ACCIS 往返
0.9976→1.0，迴歸測試入 test_ide_v31。

### 2.3 strict 剩餘失敗：原版 TabIndex 值（不改值）

同容器 TabIndex 重複為原版二進位表單值（v30 逐項表
9 檔 + v30 盲測 ARCHIVER LaunchPad 1 檔，共 10 檔）；公開 MS 文件僅稱 IDE 變更 TabIndex 時自動
重編號，載入文字 FRM 時容忍/重編號與否無公開證據、
本機無 IDE 未測。保留原版值、strict 明列失敗，
不自行改值灌分。

## 測試

- `test_ide_v31.py` **110 PASS / 0 FAIL**（v30 的 101 +
  WinLite reloc/armor 3 + strict v31 負/正例 5 +
  VERSION 誤判迴歸 1）。
- 既有 `test_decoder.py` 副本版：**254 ALL PASS**。
- patch 套用驗證：套用到乾淨備份副本 byte-identical（cmp）。
- 未跑 test_samples/test_gui（本輪只動 winlite_layout
  盤點與 strict 檢查器；GUI 未受影響）。

## 推定 / 未解 / 跳過待證據

- 推定：seg3 reloc 單筆；trailer 為對齊填充/checksum；
  串流本體經 Virus Armor 加密（專利+試解負結果）；
  `01 07 06` 為零段 token 圖樣；VBX 去前綴、cp950
  混合編碼（既有推定維持）。
- 未解：WinLite LZ77 token 格式（卡點如上）；plain
  WinLite 樣本；TabIndex 同容器重複 10 檔 IDE 容忍度；
  MDIForm 判定、VBX 裸檔名搜尋路徑（既有風險）。
- 跳過：真 IDE 實開（無 IDE）；test_samples/test_gui 副本跑。

## 檔案

- `patch_decoder.diff` — 主程式 patch（未套用主程式）
- `vb1_decoder.py` — 修改後副本；`apply_v31.py` 套用腳本
- `strict_checker_v31.py`（137 種）、`apply_strict_v31.py`
- `export_validate_v31.py` / `.json` / `.log` / `exports_v31/`
  （172 支）
- `brute.c` — byte-LZSS 參數網格試解；`winlite_seg1.bin` /
  `winlite_boot_dis.txt` — seg1 靜態反組譯（BootApp 明文段）
- `samples/` — pcwoct95 Range 取回的 Rosenthal 產品
  （靜態分析用，不入公開包）；`pcwoct95_listing.json`
- `test_ide_v31.py` — 110 項；`test_decoder_v31copy.py`/`.log`
- `verify/` — patch 套用驗證副本

整合注意：(1) strict checker 以 v31 取代 v30（137 種）；
(2) WinLite 維持僅偵測，winlite_layout 新增 reloc/armor
盤點欄位；(3) IDE 實開仍未測，整合報告不得宣稱可開
已證實。
