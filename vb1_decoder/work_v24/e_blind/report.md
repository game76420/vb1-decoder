# VB 解碼器第二十四輪 E 路：新盲測＋匯出往返擴大驗證

日期：2026-12-29。工作目錄 `work_v24/e_blind/`，只改副本
`vb1_decoder.py`（SHA-256 `1726e862…6db9`），根目錄本體未改
（SHA-256 `98ce3212…ecbb`，與 `work_v24/backup_v23_decoder.py`
相同）。修法以 `vb_decoder_v24_e.patch`（242 行，diff 對
backup_v23，套回基線逐位相同已驗）＋ `apply_patch.py` 交付。
樣本只靜態分析、絕不執行、不打包、不上傳。

## 結論先行

1. **新盲測 19 支**（VB1 7／VB2 6／VB3 6，exe SHA-256 不在既有
   952 hash 盤點內、archive ID 不在歷輪 189 個已用 ID 內）：
   v23 本體 restored **39,383/42,740＝92.15%**、**desync 0**、
   表單 140、控制項 3,058；唯一表單缺口 InvMaze parse_error 20。
2. **缺口已修**：PicBtn VBX 型別表（隨包 VBPICBTN.VBX MODEL
   證據）＋ScrollBar MousePointer／TabStop 補齊，parse_error
   **20→0**；restored 不變 92.15%（修法在表單/匯出層）。
3. **匯出往返擴大到 46 支**（新盲 19＋v23 盲 19＋v23-C 8）：
   解碼器內建往返一致率 **46/46 皆 1.0**，獨立嚴格檢查器
   **46/46 皆 1.0**（83,911/83,911 項）。遺失屬性 **2→0**、
   圖片 794→834（+40）、真名匯出 31,126→31,283（+157）。
4. **IDE 實開未測**：本機無 VB3/VB6 IDE。以下為格式規範逐項
   核對＋真專案檔對照＋雙檢查器往返，**不宣稱 IDE 可直接開啟**。

## 1. 新盲測選樣與量化

選樣：archive.org advancedsearch VBRUN100/200/300 未用單品
`*_ZIP`（VB1 未用池僅 1、VB2 僅 6，歷輪已試者全排除）＋
630 合輯未用內層（池 374，試取 110 個）。NE import 驗版本
（VBRUN100/200/300），來源 URL／archive id／zip 與 exe
bytes+SHA-256 全登記 `sources.json`（含排除候選 145 項）。

| 樣本 | 版 | restored | desync | 表單/控制項 | parse_err 修前→修後 |
|---|---|---|---|---|---|
| Crispy / Dare2Dream / FishNLog / InvMaze / Daleks / 3Yahtz / HangJr | VB1 | 420/538、46/60、268/410、596/809、320/418、528/636、459/570（合計 **76.63%**） | 0 | 34 / 643 | 20→**0**（全在 InvMaze） |
| SotCalc20 / FontMonster31 / GroceryMgr200 / Scramble / Tyahoo / WinDog | VB2 | 合計 17,415/18,792＝**92.67%** | 0 | 38 / 1,435 | 0→0 |
| Seekwell13 / Docuthek15 / ViaPrint15 / PrintSwitch21d / WinCover32 / Bridge630 | VB3 | 合計 19,331/20,507＝**94.27%** | 0 | 68 / 980 | 0→0 |
| **合計 19** | | **39,383/42,740＝92.15%** | **0** | 140 / 3,058 | 20→0 |

未 restored 主因（VB2/VB3 reasons）：expr_operand_lost 700、
family 416、comment_only 298、bare_array_fragment 148、
FORMAT_VARIANT_GUESS 109、bare_var_ident 93、underflow 147、
unknown 72 等，皆既有 Tier B 長尾，本輪未取得新 handler 證據，
不以推定灌 restored（`blind_before.json`/`blind_after.json`
逐支相同 restored，修後僅 parse_error 歸零）。

## 2. 修法一：PicBtn 型別表＋MousePointer/TabStop

InvMaze（VB1）20 個 parse_error：`VBX:PicBtn` 未知 prop
1/3/4（17 個）、DirListBox prop25、H/VScrollBar prop8。
InvMaze zip 隨包 `VBPICBTN.VBX`（5,056 B），靜態 MODEL 解析
得 26 槽 pprops（Name/Index/Parent/BackColor/Left..Height/
Enabled/Visible/MousePointer/Caption/FontName…/DragMode/
DragIcon/TabIndex/（-25 未解）/Tag/**PicUp/PicDown/Stretch**）。
型別由 17 條 PicBtn 串流整段走完定案（1=u16 Index、3=color
BackColor、4=geom8、8/9/10=u8、11=str Caption、12=font、
18=u8、19=pic DragIcon、20=u16 TabIndex、21=u8、22=str Tag、
23/24=pic、25=bool Stretch）；同樣本 DirListBox 25=TabStop、
ScrollBar 8=MousePointer（VB1 runtime propmap 序號），連同
Drive/File TabStop、DragMode/DragIcon/Tag 同序號補齊。
匯出名表 `_EXP_VBX_PROP_NAMES` 補 PicBtn 26 名（index21 留空
不猜）、caption/tab pid、BackColor/font 槽、類別→VBPICBTN.VBX。
效果：InvMaze 串流 251/251 parse_ok（修前 231/251），匯出
解析屬性 1,828→1,971（+143）、真名 1,676→1,818（+142）、
圖片 86→120（PicUp/PicDown 34 張）。

## 3. 修法二：圖片 payload 循序補齊（遺失 2→0）

46 支匯出修前遺失 2 項，皆圖片 payload 未找回：
Dare2Dream 表單 Icon（head 掃描僅前 512 B，36,118 B 大
Picture 後的 Icon 被漏）、Daleks Picture2（掃描格式驗證不過）。
VB2/VB3 匯出已有循序位置補圖（`_exp_stream_pictures`），
VB1 控制項串流與表單 head 未接。本輪：(a) 補圖改逐 occ、
以 payload hash 去重（同 pid 同長度不同圖不再誤跳）；
(b) `_fp_parse_control_stream` 與 VB1 head 接上補圖。
效果：遺失 **2→0**，46 支圖片 794→834（新盲 +36、v23-C 8
支 +4，舊樣本亦受益），解析屬性 32,845→33,001、真名匯出
31,126→31,283（94.77%→94.79%）、名稱已知 95.88%→95.90%。

## 4. 匯出往返擴大驗證（46 支）

同組同口徑修前（v23 本體）→修後（副本）：

| 指標 | 修前 | 修後 |
|---|---|---|
| 樣本 | 46（新盲19+v23盲19+C8），errors 0 | 同左 |
| 內建往返一致率 | 46/46＝1.0（5,210/5,210 項） | 46/46＝1.0（**7,193/7,193** 項，檢查器強化後） |
| 嚴格檢查器 | 46/46＝1.0（83,569/83,569） | 46/46＝1.0（**83,911/83,911**） |
| 解析屬性 / 真名匯出 | 32,845 / 31,126（94.77%） | 33,001 / 31,283（94.79%） |
| 遺失 / 圖片 | 2 / 794 | **0** / 834 |
| VB1 真名（15 支） | 6,861/7,460＝91.97% | 7,018/7,616＝92.15% |
| VB2（15）/ VB3（16） | 97.04% / 94.04% | 同值不退步 |

嚴格檢查器（`strict_checker.py`，獨立實作）檢查：專案檔
單一/CRLF/清單存在/無重複/無孤兒 FRM·BAS、MAK/VBP meta
齊全、FRM VERSION 與目標一致、Begin 類別/名稱識別字
（無 `VBX:` 洩漏）、區塊閉合、屬性名無 prop_ 洩漏、字串
引號（VB `""` 跳脫）、FRX 參照引號規則/檔案存在/記錄可
解析/**自 0 起無空洞恰覆蓋全檔**、同名控制項須有 Index、
BAS CRLF/Attribute/程序平衡、IconForm/Startup＝第一表單。
修前首跑抓到 190+6+2 項皆檢查器自身 bug（空字串 `""`、
FRX 參照尾註解），修正檢查器後修前亦 1.0——如實揭露，
非匯出端缺陷。

解碼器內建 `parse_exported_project` 同步強化（patch 內）：
孤兒 FRM/BAS、清單重複、BAS 程序平衡、FRM VERSION、
VB6 Attribute VB_Name、FRX 無空洞＋精確覆蓋；檢查項
5,210→7,193 全過。負向測試 `test_checker_v24.py` 8/8 PASS
（孤兒/FRX 尾垃圾/VERSION 錯/BAS 不平衡皆被抓，真檔
SCROLL-1 雙檢查器皆 1.0）。

## 5. IDE 可開證據：格式規範逐項核對（IDE 實開未測）

| 項目 | 規範/真檔證據 | 我方匯出 | 判定 |
|---|---|---|---|
| VB3 MAK | 真檔 SCROLL-1.MAK/ATT.MAK：裸檔名清單、VBX 行（真檔全路徑 `C:\WINDOWS\SYSTEM\THREED.VBX`）、ProjWinSize/Show、Title、ExeName、CRLF；IconForm 真檔可缺 | 裸檔名＋VBX 裸檔名行＋ProjWinSize/Show/IconForm/Title/ExeName、CRLF | 對齊（VBX 路徑差異：裸名需 IDE 搜尋路徑，未實測） |
| VB3 FRM | 真檔 VERSION 2.00、Begin 類別 名、屬性對齊、`Icon = X.FRX:0000` 不加引號、CRLF | 同左 | 對齊 |
| VB3 FRX | 真檔 ADVSETTI/ALLTHETI/SETTIME：u32 長度+payload、自 0 無空洞恰覆蓋全檔（逐筆驗證） | 同左，46 支精確覆蓋全過 | 對齊（證實） |
| VB1→VB6 VBP | 公開格式：Type=Exe、Reference/Object GUID 行、Form=/Module=、Startup/IconForm/Title/ExeName32/Name | 同左，格式 regex 全過 | 格式對齊；未對映 VBX 類別（如 PicBtn）Begin 裸類別名＋註解明標，VB6 無此 OCX 必載入失敗——**明標未解** |
| VB6 FRM/FRX | VERSION 5.00、Attribute VB_Name、`Picture = "X.frx":0000` 加引號、lt 表頭/StdPicture 記錄（v23-C，StdPicture 長度語意推定） | 同左，往返解析全過 | 格式對齊，推定處明標 |
| 二進位專案檔 | VB1 MAK 為二進位（MIDPLAY2.MAK）、VB3 可混二進位 FRM/BAS（ATT） | 匯出一律文字格式 | IDE 兩者皆收（推定，未實測） |

結論：格式層級與真檔/公開規範逐項對齊且雙檢查器往返 1.0，
但 **VB3/VB6 IDE 實開未測**，不宣稱可直接開啟；需使用者在
Windows VB3/VB6 實開回報（優先 InvMaze VB6 目標含 PicBtn
未對映類別、WinCover32 VB3 MAK）。

## 6. 交付物與測試

- `vb_decoder_v24_e.patch`（242 行）＋`vb1_decoder.py` 副本＋
  `apply_patch.py`（基線重跑逐位相同，PATCH_REPRO_OK）。
- `sources.json`（19 支來源/zip/exe bytes+SHA-256/NE import、
  排除 145 項）、`existing_inventory.json`（952 hash/189 ID）、
  `blind_before/after.json`、`export_before/after.json`、
  `strict_before.json`、`exports_before/`、`exports_after/`。
- `strict_checker.py`＋`test_checker_v24.py`（8/8 PASS）、
  `probe_streams.py`/`probe_picbtn2.py`（PicBtn 證據）。
- 回歸：`test_decoder.py`（副本、路徑調整）**254 PASS、
  ALL PASS**（`test_decoder.log`）。

## 7. 未解

1. IDE 實開（VB3/VB6）未測；VBX→OCX GUID 對映僅 CommonDialog，
   PicBtn 等未對映類別 VB6 目標必載入失敗（明標）。
2. PicBtn index21（std -25）語意未解，型別 u8、匯出留空。
3. Tier B 長尾（expr_operand_lost/family/unknown 等）本輪無新
   handler 證據，restored 維持 92.15%（新盲口徑）。
4. StdPicture 記錄長度、VB2/VB3 字串 FRX、ItemData 仍推定
   （沿 v23-C）；MAK VBX 裸檔名 vs 真檔全路徑差異未實測。
5. GUI 未改：共用 `_fp_parse_control_stream` 圖片補齊會增加
   GUI 預覽圖片數（正面），整合時需確認效能（每串流多一次
   循序解析）。
