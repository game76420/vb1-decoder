# VB 解碼器第三十二輪 C 路：IDE 可開證據 / WinLite / NE packer 盤點

工作目錄 `work_v32/c_ide_ne/`。主程式未改（vb1_decoder.py SHA-256
`f2ee38424d45b1fc3ea4cb673632d358c016276c04086df34d9906978ed5e30d`
＝ `work_v32/backup_v31_decoder.py`）；修正只在副本
`vb1_decoder.py`（SHA-256
`719bf083c4dd1d8bdfb68fdc6f8f79eec14e3cd975446fab9784050adf2e1acf`）
與 `patch_decoder.diff`（46 行，套用到乾淨備份副本
byte-identical，cmp 驗證）。樣本只靜態分析、絕不執行
（含不模擬 loader）；不打包、不上傳；匯出產物在
`exports_v32/`，patch 不含樣本二進位。

**IDE 實開未測**：本機無 VB3/VB6 IDE。本輪只做格式規格對照 +
往返/strict 擴大檢查，**不得宣稱 IDE 可開已證實**。

## 結論

1. **匯出驗證擴大 172→193 支**（補 v31 盲測 21 支），strict
   137→**143 種**（新增 6 種，依據 172 支匯出稽核）：
   strict **1,170,144/1,170,156**，剩餘 12 項＝原版 TabIndex
   同容器重複 11 檔（保留原版值、明列，不改值）+
   PLANNER MAK `7CMDIALOG.VBX` 非 8.3 檔名 1 項（exe 內原始
   專案清單字面值，保留明列）。舊 172 支子集 strict
   1,062,329/1,062,339（失敗仍 10 項 TabIndex，與 v31 同，
   分母因新檢查擴大）、往返 146,278/146,288 與 v31 相同，
   逐支無退步。
2. **實質修正 1 項**：字串型屬性名（Caption/Text/Tag/
   LinkTopic/FontName）值為整數時不具名匯出、註解保留
   （比照既有圖片名+整數規則）。證據：172 支稽核發現
   Vegas StatusBar VBX 推定名 `Caption = 0` 共 4 例，FRM
   規格 Caption 為字串型、整數具名匯出 IDE 型別不符。
   修正後 Vegas strict 1.0；舊 172 支 exported_named
   116,627→116,623（-4）、exported_comment 6,504→6,508
   （+4）、lost 0 不變。
3. **WinLite 仍僅偵測**，本輪新假設檢驗皆負結果（見 §2）：
   週期 XOR/add keystream、trailer 簡單 checksum 皆否證；
   串流統計（熵/偏斜）盤點入 `winlite_layout` 的
   `stream_stats` 欄位。token 格式未解、不宣稱解包。
4. **NE packer 語料盤點**：193 支 VB 樣本 `detect_ne_packer`
   全數未偵測（皆未封裝，與可解析一致）；偵測/解包缺口
   清單見 §3。

## 1. IDE 匯出證據（擴支數 + strict 擴項）

### 1.1 strict 擴項 137→143 種

新增（依據 172 支 v31 匯出稽核 `audit2_v32.py`，設計段
逐欄統計）：

| 新檢查 | 稽核依據 | 193 支觸發 |
|---|---|---|
| `frm_indent_depth`（Begin/屬性縮排＝3×depth） | 1,173 表單全數成立 | 250,509/250,509 |
| `string_prop_quoted`（Caption/Text/Tag/LinkTopic/FontName 引號或 FRX） | Caption 15,354 引號+4 整數（修正後消失）、其餘全引號/FRX | 23,787/23,787 |
| `numeric_prop_integer`（Interval/MaxLength/HelpContextID/BackStyle/X1/X2/Y1/Y2/Min/Max/Value/Small/LargeChange） | 全整數 | 4,542/4,542 |
| `font_flag_boolean`（FontBold/Italic/Strikethru/Underline ∈{-1,0}） | 3,839×4 全 -1/0 | 16,976/16,976 |
| `font_size_numeric`（FontSize 正數） | 3,839 全正數 | 4,244/4,244 |
| `scale_geom_numeric`（ScaleLeft/Top/Width/Height 數值） | 8/8 | 8/8 |
| `color_prop_format` 擴 ShadowColor | 359 全 &H hex | 16,203/16,203（合併計） |

負例測試證明新檢查會抓（Caption=0、Interval 字串、FontBold=1、
FontSize=0、縮排錯，入 `test_ide_v32.py`）。

### 1.2 量化（193 支 = v31 的 172 + v31 盲測 21）

| 指標 | v31（172 支） | v32 舊172子集 | v32（193 支） |
|---|---|---|---|
| 樣本 | VB1 57/VB2 57/VB3 58 | 同左 | VB1 64/VB2 64/VB3 65 |
| parsed props | 123,130 | 123,130 | 135,575 |
| exported named/comment/lost | 116,627/6,504/0 | 116,623/6,508/0 | 128,317/7,259/0 |
| named ratio / name-known | 0.9472/0.9608 | 0.9472/0.9608 | 0.9465/0.9597 |
| pictures | 2,795 | 2,795 | 3,042 |
| 往返（87 種） | 146,278/146,288 | 146,278/146,288 | 161,668/161,680 |
| strict | 789,416/789,426（137 種） | 1,062,329/1,062,339（142 種觸發） | **1,170,144/1,170,156（143 種）** |
| strict 失敗 | 10（TabIndex） | 10（同左） | 12（TabIndex 11 + 8.3 檔名 1） |

v31 盲測 21 支：strict 107,815/107,817（失敗 VB_GS2
TabIndex 同容器重複 1 檔 + PLANNER `7CMDIALOG.VBX` 非 8.3
1 項）；往返 15,390/15,392（TabIndex 1 + ENCRYP
`frm_string_value_format` 1，往返檢查器口徑、strict 未抓，
明列未解）。desync 0（匯出/往返無解析失步，errors 空）。

### 1.3 strict 剩餘失敗（不假修）

- TabIndex 同容器重複 11 檔（v31 的 10 檔 + VB_GS2
  Form1.FRM）：原版二進位表單值，IDE 載入文字 FRM 時
  容忍/重編號與否無公開證據、本機無 IDE 未測。保留
  原版值、strict 明列，不自行改值灌分。
- PLANNER `7CMDIALOG.VBX`（9 字 stem）：exe 內原始專案
  清單字面即此名（同清單 `7THREED.VBX` 等已正規化為
  THREED，唯此名保留）；是否原版檔名或掃描假影無證據
  定版，保留明列、不改名。

## 2. WinLite 再攻（新假設檢驗，負結果明列）

靜態統計（`winlite_probe_v32.py`，串流＝reloc 表前段）：

| segment | 串流長 | 熵 bit/B | 相異 byte | 零比例 | 特徵 |
|---|---|---|---|---|---|
| seg1 loader（明文+Armor 加密區） | 3,929 | 7.934 | 256 | 0.019 | — |
| seg2 code | 14,837 | 7.962 | 256 | 0.013 | 小 byte（1/2/3/5/7）與 0/255 過量；autocorr lag2=0.0233（基線 0.0042）、lag12/24/36≈0.0065 |
| seg3 data | 6,104 | 7.609 | 256 | 0.019 | byte 6/1/7/2 大幅過量（270/216/192/174）；尾段 `01 07 06`×6+`01 ad ab aa ad` 23B 週期重複（自 5,546 起） |

新假設檢驗：

1. **週期 keystream 假設否證**：以 seg3 尾段週期圖樣假設
   「零明文 XOR/add 週期 key（period 3/23/26）」反推 key
   解全段，尾段外（<5,546）可列印/零比例 0.33-0.36，
   與原始 0.342 無改善——尾段圖樣是 token 重複、非
   keystream。seg2 lag12 相位直方圖亦無單一 key 特徵。
2. **trailer checksum 假設否證**：三段 trailer（29/9/14B）
   對串流/reloc/全段的 sum8/xor/sum16/CRC32/Adler32
   皆不符；trailer 維持「對齊填充/殘留」推定。
3. **加密 vs 純 LZ 證據更新**：seg3 小 byte 強偏斜 +
   token 圖樣重複，與「純 LZ77 token 串流」一致、不像
   均勻加密；seg2 熵 7.962 近均勻但零/小 byte 過量，
   亦非純密文特徵。v31「串流本體疑經 Virus Armor
   加密」推定因此**減弱**（明標修正）：較可能是未知的
   bit/byte 混合 token 格式，v31 的 1.8 萬組經典
   byte-LZSS 網格未涵蓋（如變長碼/字典重置/segment
   間共享字典等，皆推定、無證據定版）。

`winlite_layout()` 新增每 segment `stream_stats`
（bytes/entropy_bits/distinct_bytes/zero_frac）盤點欄位。
卡點不變：唯一真樣本、LZ 解壓常式在 Armor 加密區內、
plain WinLite 無公開樣本。**僅偵測維持，不宣稱解包。**

## 3. NE packer 偵測/解包缺口盤點

現有覆蓋（`detect_ne_packer`）：PackWin NE（簽名偵測、
LZ 解包合成驗證、無真樣本）、PKLite NE（真樣本解包
驗證）、Shrinker NE（真樣本 DEFLATE 解包驗證）、
OPTLOADER（真樣本解包驗證）、MSLANGLOAD（非 packer
明標）、WinLite（僅偵測）、泛型 self-loading/segment
異常（推定命名、僅偵測）。

缺口（明列）：
- WinLite token 格式未解（§2）；plain 樣本無來源。
- PackWin `/w` 停用 winstub 時無簽名，偵測漏報可能；
  NE 佈局無真樣本驗證。
- Shrinker `SHR3@48` 僅 DOS 證據，NE 識別未證實（推定）。
- 泛型 self-loading 無簽名時只能推定命名，未知 loader
  （如 MS Word/Excel 自訂 loader）可能誤判推定 packer。
- 語料面：193 支 VB 樣本全數未偵測 packer（
  `ne_scan_v32.json`），即本語料無 NE 封裝 VB 樣本，
  上述缺口無新真樣本可驗。

## 測試

- `test_ide_v32.py` **116 PASS / 0 FAIL**（v31 的 110 +
  strict v32 負例 5 + WinLite stream_stats 1）。
- 既有 `test_decoder.py` 副本版：**254 ALL PASS**。
- patch 套用驗證：套用到乾淨備份副本 byte-identical（cmp）。
- 未跑 test_samples/test_gui（本輪只動匯出字串型整數
  規則、winlite_layout 盤點與 strict 檢查器；GUI 未受影響）。

## 推定 / 未解 / 跳過待證據

- 推定：WinLite token 為未知混合格式（非加密，證據減弱
  舊推定）；seg3 reloc 單筆；trailer 為填充/殘留；
  VBX 去前綴、cp950 混合編碼（既有推定維持）。
- 未解：WinLite token 格式與 plain 樣本；TabIndex 同容器
  重複 11 檔 IDE 容忍度；PLANNER `7CMDIALOG.VBX` 定版；
  ENCRYP 往返 string 格式 1 項；MDIForm 判定、VBX 裸
  檔名搜尋路徑（既有風險）。
- 跳過：真 IDE 實開（無 IDE）；test_samples/test_gui 副本跑。

## 檔案

- `patch_decoder.diff` — 主程式 patch（46 行，未套用主程式）
- `vb1_decoder.py` — 修改後副本；`apply_v32.py` 套用腳本
- `strict_checker_v32.py`（143 種）、`apply_strict_v32.py`
- `export_validate_v32.py` / `.json` / `.log` / `exports_v32/`
  （193 支）；`audit_v32.py`/`audit2_v32.py`/`audit_v32.log`
- `winlite_probe_v32.py` / `probe2` / `probe3` — 串流統計與
  假設檢驗；`ne_scan_v32.py` / `.json` — 語料 packer 盤點
- `test_ide_v32.py` — 116 項；`test_decoder_v32copy.py`/`.log`
- `verify/` — patch 套用驗證副本

整合注意：(1) strict checker 以 v32 取代 v31（143 種）；
(2) 匯出字串型整數註解保留（named -4/comment +4，Vegas）；
(3) WinLite 維持僅偵測，`winlite_layout` 新增
`stream_stats`；(4) IDE 實開仍未測，整合報告不得宣稱
可開已證實。
