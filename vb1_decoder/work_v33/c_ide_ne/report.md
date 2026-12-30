# VB 解碼器第三十三輪 C 路：IDE 可開證據 / WinLite / VB5-VB6 轉介

工作目錄 `work_v33/c_ide_ne/`。主程式未改（vb1_decoder.py
SHA-256 `0361dcad…a4d16e`、vb1_gui.py `0392b217…ec18d45`，
與開工時副本基線相同）；修正只在副本與 patch：
`patch_decoder.diff`（解碼器段）、`patch_gui.diff`（GUI 段，
分開標明）。樣本/runtime 只靜態分析、絕不執行（含不模擬
loader）；不打包、不上傳；patch 不含樣本二進位。競品只學
公開宣稱。

**IDE 實開未測**：本機無 VB3/VB6 IDE。本輪只做公開規格
逐欄對照 + 往返/strict 擴大檢查，**不得宣稱 IDE 可開
已證實**。

## 結論

1. **匯出驗證擴大 193→214 支**（補 v32 盲測 21 支），
   strict 143→**150 種**（新增 7 種，依據 193 支稽核 +
   公開規格）：strict **1,271,123/1,271,142**（150 種全觸發，失敗 19 項＝TabIndex 同容器重複 18 檔 + 非 8.3 VBX 名 1）；往返 **174,255/174,274**（87 種，失敗 TabIndex 18 + frm_string_value_format 1）。
2. **實質修正：FRM 設計段獨立註解行搬移至程式碼段**。
   公開 designer 格式（fileformats.org VB6 forms/projects）
   設計段為巢狀 Begin/End/BeginProperty + `Name = value`
   區塊，獨立註解行非 designer 寫出形式、IDE 載入容忍度
   無公開證據。舊匯出設計段獨立註解約 5.5 萬行（193 支
   grep 計 55,538 行，含程式碼段註解的上界），本輪全數
   搬移至 root End（VB6 在 Attribute 之後）程式碼段，
   逐行標控制項歸屬 `[owner] [tag] ...`，資訊不遺失；
   往返解析的註解標籤計數同步不限設計段。exported
   named/comment 計數不變（搬移前後同基線驗證，見 §1.3）。
3. **VB5/VB6 轉介**：`--scan`（含 UPX/MS 解包後傳播）、
   PE DLL/OCX 報告、GUI 選檔狀態列與非 VB1-3 訊息，
   辨識到 VB5/VB6（MSVBVM50/60 import）時明示「可用
   張書維的 VB6 反編譯器」並給 repo 網址
   https://github.com/game76420/vb6-decompiler
   （僅轉介，不整合核心、不複製其程式碼）。合成 PE
   測試覆蓋 VB5/VB6 × scan/render/PE 報告/GUI helper。
4. **WinLite 仍僅偵測**，新假設檢驗皆負結果（§2）；
   串流 order-1 條件熵 seg2 5.65、seg3 4.05 bit/B
   （隨機/加密約 7.9），「疑加密」推定進一步減弱；
   seg3 尾段 26B 週期單位精確重複 21 次為新證據。

## 1. IDE 匯出證據（規格逐欄對照 + 擴支數/種類）

### 1.1 公開規格對照（本輪查證來源）

- fileformats.org「VB file format: VB6 forms and projects」：
  VERSION 5.00（VB5/6）/2.00（VB3）、Object 行格式、
  Begin Library.Class、屬性 `Name = value`（designer
  字母序）、字串雙引號跳脫、顏色 `&H00FFFFFF&`、布林
  -1/0、FRX 參照 `"file.frx":offset` 且 offset 至少
  4 位 hex、FRX 為無表頭串接（圖片 12B lt 表頭、長字串
  u32 長度、多行 Text u16/u8 長度、List u16 計數）、
  BeginProperty Font 七欄、Attribute 五欄、VBP
  Type/Reference/Object/Form/Module/Startup/IconForm
  等欄位語意。
- PRONOM fmt/1548（VB MAK ≤3）：尾段簽名
  ProjWinSize/ProjWinShow/IconForm 順序；真檔 ATT.MAK
  尾段五欄 ProjWinSize/ProjWinShow/IconForm/Title/
  ExeName 連續，與匯出一致（129/129）。
- VBLM FRX storage method 公開文件：VBList =
  u16 計數 + u16 最長項 + 逐項 u16 長度，與匯出一致；
  fileformats.org 簡化敘述「空 List 為 00 00」與 VBLM
  （空應為 4B）不一致，明列未解、維持 VBLM 形式。
- 已知偏差（不假修、明列）：屬性順序非 designer 字母序
  （193 支稽核區塊字母序僅 936/25,200，匯出沿二進位
  串流序；IDE 是否在意順序無證據）；VB6 表單幾何用
  Left/Top/Width/Height 而非 designer 的
  ClientLeft/Top/Width/Height（語意不同不逕改）；
  屬性行無 designer 對齊填充與列舉註解（`'True` 等，
  格式層非必要推定）。

### 1.2 strict 擴項 143→150 種

| 新檢查 | 稽核依據（193 支舊匯出） |
|---|---|
| `frm_no_design_comment_lines`（每 FRM 1 項） | 舊匯出設計段註解普遍存在→修正後應全過 |
| `frx_offset_min4_digits` | 3,081/3,081 |
| `color_hex_8digit_ampersand` | 12,146/12,146 |
| `vbp_type_first_line` | 64/64 |
| `mak_meta_tail_consecutive` | 129/129 |
| `frm_attribute_value_format` | 1,800/1,800 |
| `frm_object_guid_uppercase` | 3/3（觸發少） |

負例測試證明新檢查會抓（入 `test_ide_v33.py`）。

### 1.3 量化（214 支 = v32 的 193 + v32 盲測 21）

| 指標 | v32（193 支） | v33 舊193子集 | v33（214 支） |
|---|---|---|---|
| 樣本 | VB1 64/VB2 64/VB3 65 | 同左 | VB1 71/VB2 71/VB3 72 |
| parsed props | 135,575 | 135,730 | 144,021 |
| exported named/comment/lost | 128,317/7,259/0 | 128,464/7,267/0 | 136,291/7,731/0 |
| named ratio / name-known | 0.9465/0.9597 | — | 0.9463/0.9592 |
| pictures | 3,042 | — | 3,239 |
| 往返（87 種） | 161,668/161,680 | 161,707/161,721 | **174,255/174,274** |
| strict | 1,170,144/1,170,156（143 種） | 1,193,241/1,193,255（150 種） | **1,271,123/1,271,142（150 種）** |
| strict 失敗 | 12（TabIndex 11 + 8.3 檔名 1） | 14（TabIndex 13 + 8.3 檔名 1） | 19（TabIndex 18 + 8.3 檔名 1） |

注意：舊193子集數字與 v32 報告有漂移（parsed +155、
named +147），因 v33 基線為 v32 五路整合後主程式，
v32-C 匯出為整合前副本；非本輪搬移造成（搬移不改
計數，PLAYNOW/PrintSwitch/VidSwitch 三支修正後重驗
rt/strict 皆 1.0，其餘 211 支匯出不受該三項修正影響，
已逐項核對觸發範圍）。TabIndex 失敗由 11→13→18 檔
為整合基線與新盲測帶入之原版重複值，保留不假修。

新盲測 21 支：strict 77,882/77,887（144 種觸發，
失敗 TabIndex 5 檔）、往返 12,548/12,553。PLAYNOW
（VB1 僅模組+Sub main、無表單）原匯出 VBP 缺
Startup/IconForm，本輪修正為 Startup="Sub Main"、
無 IconForm 行（公開 VBP 格式），strict/往返的
IconForm 要求同步改為僅有表單時；修正後該支
rt/strict 皆 1.0。Init 控制項 Value=""（字串型
VBX，PrintSwitch/VidSwitch 2 例）strict 數值檢查
豁免 Init.Value。

## 2. WinLite 再攻（新假設檢驗，負結果明列）

真樣本 WINLITE.EXE 靜態（`winlite_probe_v33.py` +
`winlite_grid_v33.c`，log `winlite_probe_v33.log`）：
seg2 串流 14,837B→declared 24,128（1.626×）、
seg3 6,104B→52,668（8.628×）。

1. **通用壓縮串流否證**：DEFLATE raw/zlib/bz2/LZMA-alone
   × offset 0–16，seg2/seg3 皆無 >64B 成功輸出。
2. **bit-stream LZSS 網格否證**：960 組 × 2 segment
   （flag bit 序 × offset 10–14 bit × length 3–6 bit ×
   minlen 2/3 × offset bias 0/1 × 字典初填無/0/空白），
   判準「消耗全部輸入且輸出恰等 declared」exact=0；
   全消耗最佳長度誤差 seg2 5,057、seg3 4,247。
   （Python 初版因輸出上限截斷產生 err=1 假命中，
   已以全消耗判準排除並記錄，避免重蹈。）
3. **LZW 否證**：MSB/LSB × early-change × clear code
   有無 8 組 × 2 segment 全數無效碼失敗。
4. **RLE 否證**：PackBits 輸出 seg2 28,054 / seg3
   13,443（皆≠declared）；escape-byte RLE 768 組最佳
   誤差 seg2 9，但洗牌基線最佳誤差 5–8，屬巧合非證據；
   seg3 最佳誤差 37,292。
5. **新證據（結構非加密）**：order-1 條件熵 seg2
   5.650、seg3 4.052 bit/B（seg1 明文+加密區 2.644），
   遠低於隨機/加密的 ~7.9；seg3 尾段自 5,546 起
   26B 單位 `01 07 06 01 07 06 01 ad ab aa ad
   (01 07 06)×5` 精確重複 21 次至串流尾
   （末 6B `68 f9 97 01 00 00`），byte 對齊週期與
   「週期性明文（疑零填充資料）+ byte 導向 token」
   一致。token 文法仍未解：`01` 開頭圖樣頻繁但
   既有 byte-LZSS（v31）、bit-LZSS（本輪）參數族
   皆不符，可能是變長碼/Huffman 混合（推定、無證據
   定版）。`winlite_layout` blocker 文字已同步更新
   （移除「疑加密」舊推定）。

**僅偵測維持，不宣稱解包。** 卡點不變：唯一真樣本、
loader 在 Armor 加密區、plain WinLite 無公開樣本。

## 3. VB5/VB6 辨識與轉介

- 解碼器：`VB6_DECOMPILER_REPO` 常數 +
  `vb56_referral_text(ver)`；`scan_format_bytes` 新增
  `referral` 欄位（PE import 判定、UPX/MS 解包後
  傳播），`render_scan` 印「轉介：…」；
  `analyze_pe_dll_bytes` 新增 `referral` 欄位並併入
  unresolved，`render_pe_dll` 印轉介行。主程式
  `--scan`、PE 直餵、.ocx/.dll 直餵皆經上述渲染。
- GUI：`vb56_referral_for_path()` 以核心 scan 同一判定
  辨識；`set_exe` 選檔即在狀態列顯示轉介（版本欄
  顯示 VB5/VB6），`non_vb1_message` 含完整轉介文字。
- 邊界：僅文字轉介與網址，不整合 VB6 反編譯器核心、
  不複製其程式碼；VB4（VB40032）不轉介（非本輪範圍）。

## 測試

- `test_ide_v33.py` **133 PASS / 0 FAIL**（v32 的 116 +
  轉介 11 + strict v33 負例 6）。
- 既有 `test_decoder.py` 副本版：**254 ALL PASS**。
- patch 套用驗證：兩 patch 套用到乾淨主程式副本
  byte-identical（cmp，`verify/`）。

## 推定 / 未解 / 跳過待證據

- 推定：WinLite token 為未知 byte 導向混合格式（非加密，
  證據增強）；設計段註解搬移有助 IDE 載入（無實測）；
  屬性順序/對齊不影響 IDE 載入（無證據）。
- 未解：IDE 實開；WinLite token 文法與 plain 樣本；
  TabIndex 同容器重複 18 檔 IDE 容忍度；
  PLANNER `7CMDIALOG.VBX` 定版；List 空記錄 2B/4B
  規格不一致；VB6 表單 Client* 幾何語意對映。
- 跳過：真 IDE 實開（無 IDE）；Windows 真機 GUI。

## 檔案

- `patch_decoder.diff` / `patch_gui.diff` — 主程式 patch
  （GUI 段分開，未套用主程式）
- `vb1_decoder.py` / `vb1_gui.py` — 修改後副本；
  `apply_v33.py` 套用腳本
- `strict_checker_v33.py`（150 種）、`apply_strict_v33.py`
- `export_validate_v33.py` / `.json` / `.log` /
  `exports_v33/`（214 支）
- `winlite_probe_v33.py` / `.log`、`winlite_grid_v33.c`
- `test_ide_v33.py` — 133 項

整合注意：(1) strict checker 以 v33 取代 v32（150 種）；
(2) FRM 設計段註解搬移至程式碼段（named/comment 計數
不變）；無表單專案 VBP Startup="Sub Main"；(3) VB5/VB6 轉介文字含張書維 VB6
反編譯器 repo 網址，GUI 與 --scan 皆顯示；
(4) WinLite 維持僅偵測；(5) IDE 實開仍未測，整合報告
不得宣稱可開已證實。
