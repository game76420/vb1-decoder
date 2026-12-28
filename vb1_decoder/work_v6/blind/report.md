# VB2/VB3 真樣本盲測報告（任務A，2026-12-28）

解碼器：現版 `vb1_decoder.py`（未修改）。樣本與 runtime 只靜態分析、絕不執行。
版本證據一律 NE import 表實測（`work_v6/ne_import.py`，以 Rodent/Rattler 的 VBRUN100 驗證過解析正確），文件宣稱不算。

## 1. 樣本表（NE 實測）

### VB2（匯入 VBRUN200）8 支

| 名稱 | 主 exe | exe 大小 | exe SHA-256 前綴 | 來源 |
|---|---|---|---|---|
| Hangem v1.0 | HANGEM.EXE | 203,021 | c9a97d6adb9b | archive.org win3_HANGEM |
| Ball Climber v1.0 | BALLCLIM.EXE | 12,878 | 951f470d95f8 | archive.org win3_balclm10 |
| Four Seasons v1.02 | FS.EXE | 129,892 | 073e86bc489f | archive.org win3_FS102 |
| Double Match v1.0 | DBLMATCH.EXE | 409,616 | fe44bd722721 | archive.org win3_DBM10 |
| Neural Ned v1.0 | NEDWORLD.EXE | 124,969 | fdfe76a117ea | archive.org win3_nedwld10 |
| Zanti! v0.5 | ZANTI05.EXE | 195,106 | c54126520b33 | archive.org win3_ZANTI |
| King's Corners v1.2 | KINGCORN.EXE | 60,527 | 1a72b88eac4a | archive.org win3_kngcrn12 |
| Icicle Solitaire v2.0 | ICICLE.EXE | 21,803 | 4eec29bf019b | archive.org win3_icicle20 |

### VB3（匯入 VBRUN300）8 支

| 名稱 | 主 exe | exe 大小 | exe SHA-256 前綴 | 來源 |
|---|---|---|---|---|
| Cyberspace Crossword v1.23 | 3DXWD.EXE | 233,027 | d69b7fe513eb | archive.org win3_3dxwd123 |
| Bogle v1.0 | BOGLE.EXE | 70,699 | 2cb566e8ac38 | archive.org win3_bogle10（原包 LZEXPAND 壓縮 BOGLE!.EX_，自寫 SZDD 靜態解壓） |
| Noisy Video Poker and Blackjack v3.1 | NOISY.EXE | 146,799 | 869adb4ede3e | cd.textfiles.com CICA 1996-03 鏡像 bj_pok31.zip |
| The Game of the Amazons | AMAZONS.EXE | 35,184 | 04c969d77b3d | cd.textfiles.com CICA 鏡像 amazons.zip |
| Accordion Solitaire | ACCORD.EXE | 85,786 | 79ff0c3369ad | archive.org win3_acc200 |
| SWATM v1.1 | SWATM.EXE | 87,337 | 38c2f1315288 | archive.org win3_swatm11 |
| WinTriv v1.2 | WINTRIV.EXE | 26,415 | c22ae45bedf9 | archive.org win3_wntriv12 |
| BCRYP v1.1 | BCRYP.EXE | 145,990 | cd033bf0bac7 | archive.org win3_bcryp11 |

完整 URL、檔案清單、每檔 SHA-256 見 `samples/sources.json`；樣本在 `samples/{vb2,vb3}/<name>/`（含原 zip 與解壓內容）。

### 與線索清單不符之處（NE 實測推翻文件）

- **Accordion Solitaire 實為 VB3**：檔名 acc200、清單歸 VB2，但 ACCORD.EXE 匯入 VBRUN300，改歸 VB3。
- **Confound 不是 VB**：v1.0（confnd10）與 v1.1（cnfd11）皆只匯入 KERNEL/USER/GDI，含 Borland C++ 簽名，排除。
- **CardShark Hearts 只取得 v3.7，實測 VB1**（VBRUN100）；v4.0+ VB2 版未取得。
- **Family Memory Match 未找到**可下載副本（archive win3 無此項）；MEMGM10 是 VB1 的 The Memory Game，非同一款。
- Hangem README 誤寫 VBRUN100，實測 VBRUN200（與清單記載一致）。

### Runtime（靜態對照，不執行）

| 檔案 | 大小 | SHA-256 前綴 | 來源 | NE 段數 | 版本字串 |
|---|---|---|---|---|---|
| runtime/VBRUN200.DLL | 356,992 | 39bba9525fed | archive.org vbrunDLL | 96 | Visual Basic Runtime Version 2.00 |
| runtime/VBRUN300.DLL | 398,416 | eb66f71dd14b | archive.org vbrunDLL | 101 | Visual Basic Runtime Version 3.00 |
| runtime/VBRUN300_alt_394384.DLL | 394,384 | 962e94adf08e | archive.org VBRUN300_ZIP | — | Version 3.00（另一版本，盲測用主檔） |

## 2. 盲測量化（現版解碼器，`--runtime` 給對應 DLL）

16 支全部 exit 0、無 stderr、0.3–2.6 秒跑完，但**完成度全為 0.0%**：

| 指標 | VB2（8 支） | VB3（8 支） |
|---|---|---|
| completion | 0.0%（全） | 0.0%（全） |
| modules 辨識 | 0（全） | 0（全） |
| procs / procs_ok | 0 / 0（totals 空） | 0 / 0 |
| tokens known/family/generic | 0/0/0 | 0/0/0 |
| desyncs（失步） | 0（未進入解碼） | 0 |
| calls / slot_ops / pseudo | 0/0/0 | 0/0/0 |
| skipped RCDATA | 每支 3–19 個全略過 | 每支 4–28 個全略過 |
| 專案 .FRM 清單解析 | 成功（1–9 個 .FRM） | 成功（1–13 個 .FRM） |
| runtime interpreter 段定位 | 成功：seg 23，NEXT 樣式 332 處，段長 31,112 | 成功：seg 25，NEXT 339 處，段長 35,428 |

逐支結果在 `blind/<ver>_<name>/`（report.json/txt、pseudo_basic.txt、stdout/stderr），彙總 `blind/blind_results.json`。
解碼器有正確警告「匯入 runtime 為 VBRUN200/300，非 VBRUN100，結果不可信」，沒有誤報完成度。

## 3. 格式差異初步結論（VB1 → VB2/VB3）

對照基準 VB1 Rodent：align_shift=1、2 段（stub+data）、RCDATA 5 個、表單模組以 `23 CC` 開頭且含符號池+程序鏈、runtime NEXT 259 處。

1. **容器佈局根本改變（盲測歸零主因）**：VB2/VB3 align_shift=8（256B 對齊），段數 4–16。VB1 的「模組全在 RCDATA」不成立：VB2/VB3 每個表單是一個 `FF CC 2B 00`（VB2）/ `FF CC 2C 00`（VB3）開頭的 RCDATA（數量與專案 .FRM 數相等，如 FS 8=8、Bogle 13=13），但內含**無符號池、無程序表頭鏈**（以解碼器 `find_symbol_pools`/`walk_procs` 實測皆空）——推定只是表單定義（控件/圖片），程式碼搬到 NE code segment。
2. **魔數/版本標記**：表單 RCDATA 頭 VB1=`23 CC 24 00`、VB2=`FF CC 2B 00`、VB3=`FF CC 2C 00`；專案 RCDATA id1 頭 VB1=`02 10 8B 4B`、VB2=`03 20 D9 6F`、VB3=`03 20 81 80`。第 3 byte 0x24/0x2B/0x2C 似版本碼。專案 .FRM 清單格式大致相容（解碼器仍解析成功）。
3. **程式碼段**：seg1 恆為 25B stub、seg2 data、seg3 恆以 `00 00 19 00 00 00 00 00 16 00...` 開頭（推定描述子/全域表段，VB2/VB3 相同），seg4 起每表單一 code segment，內含 token 串流+內嵌字串常數（如 Hangem seg5 首 bytes `A1 47 35 0E A1 47...`，`A1 47` 高頻重複；VB3 Amazons 為 `35 49 E2 37...`，token 編號空間已不同）。程序切分、描述子、slot 命名須以 segment 為單位重做，VB1 的 RCDATA 程序鏈走訪完全不適用。
4. **Handler 表**：NEXT 樣式（`26 AD FF E0`）在 VBRUN200/300 仍存在且可定位 interpreter 段，數量 259（VB1）→332（VB2）→339（VB3），handler 數增加；operand 長度模擬法原理可望沿用，但 token→handler 對應與 INLINE_TOKENS 須重新對照，不能假設編號相同。
5. **VB3 特有**：RCDATA id 跳過 3（id1 專案、id2 全域表、id4 起表單），且解碼器資源表解析多出一個 id=0/len=0 幻影項（8 支全有，VB2 無）——資源表終止格式差異，擴充時須處理。
6. **RCDATA id2**：VB2/VB3 皆以 `00 00 00 00 xx xx 00 00 00 00 00 00 yy yy xx xx` 開頭（推定全域符號/描述子表），VB1 無對應物（VB1 符號池在各模組內）。

**結論**：現版解碼器對 VB2/VB3 是「正確拒絕」而非解錯——容器層（模組定位）就已不相容，token 層尚未觸及。擴充 VB2/VB3 需新寫 segment 模組切分+描述子解析，handler operand 模擬與專案清單解析可沿用；token 語意表須以 VBRUN200/300 重新建立。以上第 1、3、6 點的「推定」部分未經反編譯證實，僅為靜態結構觀察。

## 產出清單

- `samples/{vb2,vb3}/<name>/` 16 支樣本（原 zip+解壓）、`samples/sources.json`
- `runtime/VBRUN200.DLL`、`VBRUN300.DLL`、`VBRUN300_alt_394384.DLL`
- `blind/blind_results.json`、`blind/format_diff.json`、`blind/<ver>_<name>/` 逐支輸出、本報告
- 工具：`ne_import.py`（NE import 解析）、`szdd.py`（LZEXPAND 解壓）、`assemble.py`、`run_blind.py`、`analyze_diff.py`
- `tmp/` 為下載暫存（含排除樣本 confound/cardshark37/memgm 原 zip）
