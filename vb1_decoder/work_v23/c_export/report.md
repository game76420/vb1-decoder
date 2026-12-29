# VB 解碼器第二十三輪 C 路——專案匯出 IDE 可開化

日期：2026-12-29。工作範圍：僅 `work_v23/c_export/` 副本，未改根目錄本體
（根目錄 `vb1_decoder.py` md5 `8086646b…`、`vb1_gui.py` md5 `6fe86a23…`
與基線副本相同）。樣本只靜態分析、未執行任何 exe；未拆競品核心，
格式依據公開文件與語料內真專案檔對照。

> **IDE 實開未測**：本機無 VB3/VB6 IDE，以下「標準格式」皆為格式層級
> 對齊與自寫解析器往返驗證，**不宣稱 VB3/VB6 IDE 可直接開啟**，
> 也不宣稱超越競品。需使用者在 Windows VB3/VB6 實開回報後才能定論。

## 1. FRX 正確序列化

v22 的 FRX 是原始圖片 payload 直接串接；v23 依目標版本序列化記錄，
FRM 參照格式同步切換（offset 一律 hex）：

| 目標 | 記錄格式 | FRM 參照 | 證據 |
|---|---|---|---|
| VB2/VB3 圖片 | `u32 payload長度 + payload` | `Icon = X.FRX:0000`（不加引號） | 語料真專案 `SCROLL-1.FRM/.FRX`：FRX 770 B、首 u32=766、其後 766 B ICO；公開 VB3 文字 FRM 範例一致 |
| VB6 內建 Picture/Icon/DragIcon | `u32(len+8) + 'lt\0\0' + u32(len) + payload`（12 B 表頭） | `Picture = "X.frx":0000`（加引號） | 公開 FRX 結構討論多例（GIF/BMP 表頭 `C6 08 00 00 6C 74 00 00 BE 08 00 00`） |
| VB6 自訂控制項圖片 | `u32(16+len) + StdPicture CLSID {0BE35204-8F91-11CE-9DE3-00AA004BB851} + payload` | 加引號 | PropertyBag StdPicture 公開形式；**長度語意為推定**（推定含 16 B CLSID），IDE 未實測 |
| VB6 多行 TextBox.Text | `u8 長度`（≥255 時 `0xFF + u16`）+ 位元組 | 加引號 | 公開 VBForums 實測摘要 |
| Caption 等含控制字元字串 | `u32 長度 + 位元組` | 依目標 | VBLM `VBCaption` 形式；VB2/VB3 字串 FRX 格式**未由真檔證實，明標推定** |
| ListBox/ComboBox List | `u16 計數 + u16 最長項 + 逐項 u16 長度+位元組` | 依目標 | VBLM `VBList` 形式 |
| ItemData | `u16 計數 + i32 逐項` | 依目標 | **推定**，無公開證據；8 支樣本無此值 |

實作：`_exp_frx_record_picture/string/list/itemdata`、`parse_frx_record`、
`_ExpFrx`（依目標序列化、記錄 kind/offset/長度）。字串以 latin1 保留
原始位元組，不以 UTF-8 改寫。8 支樣本實際觸發：圖片 177 張
（641,946 B）、字串 FRX 記錄 14 筆（CodeBreaker 多行 Text）、
List/ItemData 0 筆（合成測試覆蓋）。

另修一處既有靜默丟棄：掃描找回的 VBX 圖片以內建 propmap 查名必為
None 而被丟棄，改以 VBX 名表 fallback。

## 2. MAK/VBP 補引用行

**VB2/VB3 `.MAK`**（真檔 SCROLL-1.MAK、公開 VISDATA.MAK 格式：
裸檔名清單、無 `Object=/Reference=`，那是 VB4+ 格式）：

```text
<表單>.FRM … <模組>.BAS … <VBX>.VBX …
ProjWinSize=100,373,248,215
ProjWinShow=2
IconForm="<第一表單>"
Title="<專案名>"
ExeName="<原 exe 檔名>"
```

- VBX 行證據優先：exe RCDATA 專案資訊的 `.VBX` 清單
  （CodeBreaker 4 支、WordsearchMania `THREED.VBX/ANIBUTON.VBX`、
  CalendarMaster `CMDIALOG.VBX`）。
- 專案資訊未涵蓋的 VBX 類別，以 MODEL 盤點的類別→檔對映推定補行，
  並在 `export_stats.json` 的 `vbx_inferred` 與復原報告明標。
- 移除 v22 的 `Name="…"`（真 VB3 MAK 無此行）；`ProjWinSize` 為生成
  預設值、啟動表單以第一表單推定，皆明標未證實。

**VB1→VB6 `.vbp`**：補 `Reference=*\G{00020430-…}#2.0#0#StdOle2.tlb#OLE
Automation`、`IconForm`、`Startup`、`HelpFile=""`、`Title`、`ExeName32`。
`Object=` 只對證據充分者產生：`VBX:CommonDialog` →
`Object={F9043C88-F6F2-101A-A3C9-08002B2F49FB}#1.2#0; COMDLG32.OCX`，
FRM 同步加 `Object = "…"#1.2#0"; "COMDLG32.OCX"` 標頭、Begin 類別改
`MSComDlg.CommonDialog`。其餘 VBX 無已知 OCX GUID，**不捏造**，
未對映類別列入 stats/復原報告。FRM/MAK/VBP/BAS 全改 CRLF。

## 3. 屬性真名率 83.5% → 92.47%（遺失維持 0）

8 支樣本（與 v22 同組：rodent/Hangem/Bogle/CodeBreaker/Nails/
WordsearchMania/PIM/CalendarMaster），以未修改副本跑基線、
修改副本跑 v23，同一驗證腳本量化：

| 指標 | v22 基線 | v23-C |
|---|---|---|
| 已解析屬性 | 5,244 | 5,244 |
| 真名匯出 | 4,379（83.50%） | **4,849（92.47%）** |
| 註解保留 | 865 | 395 |
| 遺失 | 0 | **0** |
| 推定屬性名（VBX） | 340 | 519 |

逐支真名率：rodent 76.4→84.0%、Hangem 89.5→89.5%、Bogle 90.2→96.1%、
CodeBreaker 73.8→89.0%、Nails 80.6→87.5%、WordsearchMania 88.9→93.6%、
PIM 87.9→99.7%、CalendarMaster 83.0→94.0%。

推升來源：
1. **Index 改具名匯出**（約 +286）：Index 是設計時陣列索引（真文字
   FRM 有 `Index = n`），v22 誤列 runtime-only 且另產推定行重複；
   v23 直接具名、抑制推定重複行。
2. **VBX MODEL pprops 名表**（約 +184）：由既有靜態盤點
   （`work_v19/vbx_model.log` 58 支 VBX、`work_v22/c_blind/vbx_models.json`
   等）生成 67 類別、2,608 槽位名表併入；共通代碼（-4 BackColor、
   -23 DragIcon、-26 Tag…）與串流值域交叉吻合。變體衝突槽位、
   `(About)`、含空白名留空不猜；匯出行註 `[inferred VBX prop name]`。
   圖片類名稱但值為整數（Label3D PictureUp=0、SSRibbon PictureDn=382
   等 sentinel）不具名、註解保留，避免 IDE 誤載。

剩餘註解 395 項主要為無證據者，維持不猜：Form/PictureBox prop66
（198，值全 0）、Icon/Picture 無圖哨兵（52）、Label3D PictureUp/Down
整數（48）、Menu prop6/7（33，值 255）、prop98（20）、SSRibbon
PictureDn（12）等。

註：基線 4,379/5,244 與 v22-E 報告 4,376/5,242 略異，因根目錄已是
v22 多路整合版（CalendarMaster 771/929 vs 768/927）；本報告以同副本
基線對照為準。

## 4. 往返驗證

新增 `parse_exported_project(out_dir)`：解析 MAK/VBP 清單與
Object/Reference/VBX 行格式、FRM 區塊閉合、FRX 參照引號規則、
每筆記錄 offset/長度/簽名（lt）/CLSID、圖片 payload 魔數、
記錄不重疊不越界、Startup/IconForm 與第一表單一致。

- 8 支匯出往返一致率 **皆 1.0**：專案檔案存在 78/78、FRM 區塊
  65/65、FRX 參照 191/191（引號規則、檔案存在、記錄可解析）、
  圖片魔數 177/177、記錄不重疊 151/151、IconForm 8/8、
  MAK VBX 行 3/3、VBP Reference 2/2。
- **真專案對照**：以同一解析器讀語料真專案
  `work_v20/d_blind/samples/ScrollVB/extracted/SCROLL-1.*`
  （只讀）：一致率 1.0，Icon 記錄解析為 u32 長度形式
  （payload 766 B、記錄 770 B），與本輪 VB2/VB3 序列化格式吻合。
- 合成測試 `test_export_v23.py` 28/28 PASS：三種圖片記錄、長字串、
  List/ItemData、損壞記錄拒絕、CommonDialog Object/Reference、
  Caption 換行 FRX、StdPicture、MAK 推定 VBX 行、Index 去重。

## 5. GUI

匯出專案按鈕 v22 整合版已存在（`export_proj_btn`/`on_export_project`）。
本輪僅更新完成訊息：顯示專案檔名、表單/控制項/圖片/FRX 記錄數、
VBX/OCX 引用，並明標「VB3/VB6 IDE 實開未測」。patch 與 decoder 分開。

## 回歸測試

- `test_decoder.py`（副本、路徑調整）：254 PASS / ALL PASS。
- `test_gui.py`（副本、路徑調整）：48 PASS / 0 FAIL
  （無顯示環境，UI 建構測試 SKIP）。
- `test_export_v23.py`：28/28 PASS。
- patch 乾淨套用驗證：兩 patch 套回基線副本與工作副本逐位元相同。

## 交付檔案

- `vb_decoder_v23_export.patch`（974 行，基線→v23 decoder）
- `vb_gui_v23_export.patch`（26 行，基線→v23 GUI）
- `vb1_decoder.py` / `vb1_gui.py`（工作副本）
- `validate_export_v23.py`、`validation_exports_v22base.json`、
  `validation_exports_v23.json`、`exports_v22base/`、`exports_v23/`
- `test_export_v23.py`、`frx_section_v23.py`、
  `roundtrip_section_v23.py`、`vbx_prop_names_literal.py`、
  `apply_patch_v23*.py`（套用腳本，留痕）

## 未解 / 推定（誠實列出）

- **VB3/VB6 IDE 實開未測**，不能宣稱可直接開啟；VBX 控制項仍需原
  `.VBX` 檔且須註冊，VB6 目標中未對映 VBX 類別必載入失敗（已明標）。
- StdPicture 記錄長度語意、VB2/VB3 字串 FRX、ItemData 格式為推定。
- 啟動表單以第一表單推定；`ProjWinSize` 為生成預設。
- 除 CommonDialog 外 VBX→OCX GUID 對映未建立，不捏造。
- prop64/66/98、Menu prop6/7、Timer prop6 語意未解，註解保留。
- VBX MODEL 名稱跨版本可能位移，已交叉檢查主要類別，仍標 inferred。
- 偽 Basic 程序、生成名、Declare 未解等 v22 既有限制不因本輪消失。
