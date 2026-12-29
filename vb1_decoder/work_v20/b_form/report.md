# VB 解碼器第二十輪 B 路報告：表單預覽殘餘攻堅

- 日期：2026-12-29（Asia/Taipei）
- 範圍：研究＋副本實作，**未直接改主程式**、未上傳 GitHub、樣本/runtime 只靜態分析絕不執行、樣本不打包。
- 主程式雜湊（任務前後相同）：`vb1_decoder.py` SHA-256 `a79af7cda0c3e183c5156dee443b7847425124748d7829ffa9514e1ce3013774`（13,676 行）；`vb1_gui.py` SHA-256 `89a98764b3986c242bfbafd20d5362e40c5d064dd80bf88392a26054dd4567f3`（6,837 行）。
- 副本：`decoder_v20.py`（13,749 行）、`gui_v20.py`（6,941 行）；可直接跑的副本目錄 `pkg_v20/`（內含改名後的 `vb1_decoder.py`/`vb1_gui.py`），修前對照 `pkg_v19/`。
- Patch：`patch_decoder.diff`（152 行）、`patch_gui.diff`（230 行）；套用腳本 `apply_patch_v20b.py`（共用 `_fp_*` 段對兩檔逐字相同套用，GUI 專屬段只套 GUI）。

## 結論先行

1. **VB1 剩 3 張表單已破解**：皆為真正零控制項表單，結束標記為零 mark 形 `FF 04 <u32>`。VB1 循序走完 225/228 → **228/228**，控制項總數不變。
2. **VBX Enabled/Visible 類別層級幾乎全解**：未對映 26 類 → 只剩 TxtWnd 1 類（語料無其 VBX/DLL 檔）。16 類補 MODEL 槽位、9 類證實 MODEL 無此屬性（明標「不適用」，不灌證實分）。
3. **重疊 3,218 的主體不是幾何錯誤**：真 bug 是 GUI 乾淨模式只隱藏 `Visible=False` 本體、不隱藏子孫（285 個子孫照繪，涉及 1,128 對）。修後同口徑重疊 **3,218 → 2,090（-35.0%）**；再排除祖孫對（口徑假象 1,209）剩 881，其中互動-互動真錯誤候選僅 60，且多數仍為設計疊放。
4. **文字溢出 3.67% → 3.56%**（236/6,432 → 223/6,271，換行感知口徑）：降幅來自隱藏祖先子孫移出繪製集。主體為設計本身裁切＋量測模型，不以縮字或改行高口徑灌水；另修 SSCheck/SSOption/SSFrame 未裁切的真繪製溢出。
5. **九維度不退步**：全 92 支等權證實/覆蓋 48.60/99.91 → **48.61/99.91**；主 31 支 48.26/100.0 不變。回歸測試 252/215/86 PASS、0 FAIL（與 v19 同口徑計數相同）。

## 1. VB1 三表單：零控制項，根因與證據

三表單 head 屬性串流恰填滿整個 area，尾端直接接結束標記 `FF 04 <u32>`（零個 02/03 pop mark，因無控制項可彈出）。v19 `_fp_vb1_seq_records` 只認 `FF (02|03)+ 04` 且要求先找到記錄起點，故判 scan-fallback。

| 表單 | 樣本 | 證據 |
|---|---|---|
| JREABOUT | JREHOME.EXE（RCDATA id=19，area_end=1,630） | head props 解析恰到 area_end；尾 `05 46 6f 72 6d 31 ff 04 5e 05 00 00`（prop36="Form1" 後 `FF04`+u32 1374）；Picture/Icon 皆 766B ICO |
| aboutfrm | CRAPS.EXE（RCDATA id=9，area_end=39,549） | prop33 Picture BMP 39,454B 幾乎填滿 area；尾 `2b 00 ff 04 b3 02 00 00`；head 卡在未知 Form prop43=0 |
| Form1 | CSCHANGE.EXE（RCDATA id=2，area_end=837） | 尾 `…6d 31 2e 00 ff 04 7a 0b 00 00`（prop36、prop46=0 後 `FF04`+u32 2938）；符號只有 Form_Click/Load/Unload，程式繪圖 |

全 VB1 語料普查（29 支、228 表單，`research1c.log`）：225 張循序 complete 且尾為 `FF(02|03)+04<u32>`；僅此 3 張無記錄且尾為 `FF04<u32>`；228/228 皆以 `..04<u32>` 結尾。文法推廣為 `FF (02|03)* 04 <u32>` 與全語料吻合。

附帶 bug 一併修：零控制項時 appearance 切片到 area_end，把 `FF04<u32>` 誤解析為 prop4 ForeColor（JREABOUT=1374、CSChange=2938 皆假色）；aboutfrm 因 prop43 未知而 parse_ok=False。修後三表單皆 `tree_source="record-tree（零控制項，FF04 結束標記，第二十輪）"`、controls=[]、parse_ok=True、fore_color 回預設證實、背景圖照繪（見截圖 wincraps_aboutfrm）。

推定明標：
- Form prop43 型別 u8 為**推定**（單例，值 0，比照相鄰 prop42/46 u8；語意未解不指派欄位）。
- JREABOUT/aboutfrm 模組符號含 `Command1_Click`，但記錄區無空間容納控制項記錄，推定為刪除按鈕後遺留的 orphan 程序；不憑此捏造控制項。

Patch 做法：`_fp_vb1_seq_records` 無記錄起點時，若尾為 `FF04<u32>` 且 head props 循序解析恰走到結束標記前，判 complete 零控制項；complete 尾檢查允許零 mark；`_fp_parse_vb1_form` 零控制項分支＋appearance 切片改到結束標記前；型別表加 `("Form",43)="u8"`。

## 2. VBX Enabled/Visible：26 類 → 剩 1 類

v19 finder 漏失三因（皆靜態證實）：(1) 只走 `*.vbx`，漏 `.dll` 形 VBX（field100.dll、QPRO.DLL、STATUS.DLL）；(2) PROPINFO 名稱指標指向字串中段（如 CommonDialog）或名稱為單一空格（MhSpread prop22），嚴格名稱驗證整表拒絕；(3) 長尾類別 MODEL 已盤點但未入 `_FP_EV_MAP`。

補入槽位（MODEL pprops，-10=Enabled/-11=Visible；Enabled/Visible pid）：

- 有槽 16 類：vsPrinter (12,9)、MhTool (7,8)、MhCommand (8,9)、MhState (6,7)、Mh3dCalendar (6,22)、SSFile (10,11)、SSDir (10,11)、SSDrive (9,10)、ImageMan (17,7)、CurTimeCtl (None,8)、StatusBar (None,7)、MhSpread (8,9)、MhFileList (6,7)、MHChart (7,21)、csPicture (22,25)、VBMailslots (3,None)。MhSpread/MhFileList 兩變體 MODEL 一致。
- MODEL 無 Enabled/Visible 9 類（入 `_FP_EV_NO_PROP`，confidence 明標「不適用」）：CommonDialog（CMDIALOG.VBX 三變體 38/38/36 props）、ClfFld100（field100.dll，14 props）、MsgBlaster、SSMenu、VBAScroll、VBMsg、Init、CSPict、VideoSoftAwk。共 38 實例由「未解」改為類別層級定案。
- 仍未解：TxtWnd（1 實例，VBDIAL Terminal/TermWind），全語料無其 VBX/DLL 檔，維持未解明標。

實例層級誠實口徑：63 個長尾實例中，38 個 NO_PROP 定案、1 個 TxtWnd 未解、24 個有槽；有槽者僅 2 個串流解析完整可判預設 True（SSDir、vsPrinter 各 1，推定），其餘 22 個串流 props 解析中斷或為空（首 prop 未知等），維持「未解」，不宣稱預設 True。槽位定案的價值在串流解析補齊後可直接判讀，且合成串流驗證 prop=0 正確判 False/證實。`Visible=False` 隱藏數不增（945、VBX 125 不變），因長尾實例無 stored 0 可判。

附帶疑點（未擅改）：型別表 `("VBX:CommonDialog",5)="font"` 與 MODEL prop5=DialogTitle(str)、prop15=FontName 衝突，3 實例 props 3–9 皆 u8=0；影響未驗證，列待查。

## 3. 重疊分類與真 bug

修前分類（母體同 stats_v19 clean drawn，互斥優先序，`classify_overlap.py`）：祖先-後代 1,519（stats 只排除直接父子名，口徑假象）、容器包含非子項 754、裝飾重疊 458、裝飾包含 289、同矩形疊頁 56、互動-互動候選 121、其他 21。集中度：FontMonster 2,159/3,218（67%）；幾何證據 6,369/6,436 為「證實」，幾何本身幾乎無誤。

真 bug：GUI 乾淨模式 `_draw_preview` 只隱藏 Visible=False 本體，不隱藏子孫；stats 口徑同。285 個有 Visible=False 祖先的子孫應隱藏而未隱藏（FontMonster 160、CARDWAR2 22、CLOCKSOL 20 等 17 支），涉及重疊對 1,128。例：FontMonster MainForm 雙頁同矩形、隱藏頁子項全疊繪（截圖修前隱藏 1 個、修後 80 個，畫面由疊頁混亂變單頁乾淨）；AMAZONS Frame2/Frame3 皆 Visible=False，兩頁子項全疊（修後皆隱藏，符合設計時真值，runtime 切換不猜）；FS.EXE picHidden 子 PictureClip 疊全表單。

Patch：GUI 以 `parent_pos` 祖先鏈（form_preview_data 已重建）傳播隱藏；`Enabled=False` 祖先子孫同灰（94 個）；stats 新口徑同步（隱藏祖先移出繪製集、重疊排除祖孫對）。

修後分類（2,090 對）：祖孫 1,209、容器包含 370、裝飾包含 227、裝飾重疊 157、同矩形疊頁 48、互動-互動候選 60、其他 19。排除祖孫口徑假象後剩 881，其中裝飾/容器/疊頁 802 為設計疊放，F 類 60 多數仍為設計（GOLF 瀑布疊牌、跨頁疊放等），真錯誤已壓到極小且逐項可查（`classify_overlap2.log`）。

## 4. 文字溢出

分母/分子：換行感知 236/6,432=3.67% → 223/6,271=**3.56%**；單行口徑 971/6,432=15.10% → 948/6,271=15.12%（分母同步下降，如實並列）。13 個溢出屬隱藏祖先子孫，修後移出。

分類（修前 236）：Label 118（換行後高度不足）、CheckBox 83、OptionButton 16、SSCommand 10、CommandButton 6、vsInForm 3；集中 BioBase 78、MultiLabel 32、WindowsMailManager 25。156/236 無解析字型（預設 8.25pt 估計）。ratio>2 者 109（窄 CheckBox 寬 255 twips 僅容方框等，runtime 本就裁切）；ratio 1.0–1.1 者 105（Label 高度邊際）。Label 儲存高/字級中位 1.46，1.25 行高模型不高估；文字寬縮至 0.8 倍仍剩 108/118 非換行類——字寬校準救不了設計裁切。故不縮字、不改行高口徑灌水。

真繪製溢出修正：SSCheck/SSOption 分支 `create_text` 未裁切（DBLMATCH/NEDWORLD 5 例溢出框外）、SSFrame caption 未裁切，皆補 `_clip_single` 比照 CheckBox。Label/TextBox/SSPanel/Label3D 原已 `_wrap_clip`，CheckBox/OptionButton/CommandButton/SSCommand 原已 `_clip_single`。

## 5. 量化修前修後（92 支、760 表單、16,540 控制項）

| 指標 | v19 | v20 副本 | 說明 |
|---|---|---|---|
| VB1 循序走完表單 | 225/228 | **228/228** | 零控制項文法 |
| 控制項總數 / 有幾何 | 16,540 / 11,396 | 不變 | 舊口徑 stats 全項相同（無回歸） |
| Visible=False 隱藏（VBX） | 945（125） | 不變 | 長尾無 stored 0 |
| 隱藏祖先子孫 | 285 照繪 | **285 隱藏** | GUI 真 bug 修復 |
| clean drawn | 10,233 | 9,948 | -285 |
| 非父子重疊對 | 3,218 | **2,090** | -1,128（-35.0%） |
| 重疊再排除祖孫 | — | 881 | 其中 F 候選 60 |
| 文字溢出（換行感知） | 236/6,432=3.67% | **223/6,271=3.56%** | |
| 文字溢出（單行） | 971/6,432=15.10% | 948/6,271=15.12% | 分母同步降 |
| VBX EV 未對映類別 | 26 類 | **1 類（TxtWnd）** | 16 補槽＋9 NO_PROP |
| 九維度全 92 支 | 48.60 / 99.91 | **48.61 / 99.91** | 證實/覆蓋 |
| 九維度主 31 支 | 48.26 / 100.0 | 48.26 / 100.0 | 不退步 |
| 回歸測試 | 252/215/86 PASS | 252/215/86 PASS、0 FAIL | decoder/samples/gui |

量化腳本：`quant_v20_run.py`（記憶體內收集＋分析）、`stats_v20.py`（舊/新口徑＋分類＋EV 普查）、`quant_v20.log`、`stats_v20.json`；九維度 `measure_v20.log`、`preview_v20.json`（`work_v16/measure_preview.py --code-dir pkg_v20`）；測試 `run_tests_v20.py`＋`test_*_v20.log`。

## 6. 截圖（逐張，Xvfb，無視窗管理員標題列不入鏡）

- `screenshots/fontmonster_mainform_v19.png` / `fontmonster_mainform_v20.png`：隱藏頁子項疊繪 → 單頁乾淨（隱藏計數 1 → 80）。
- `screenshots/wincraps_aboutfrm_v19.png` / `wincraps_aboutfrm_v20.png`：零控制項表單背景圖照繪、0 控制項定案（修前 scan-fallback、head parse 失敗）。
- `screenshots/amazons_form1_v19.png` / `amazons_form1_v20.png`：雙隱藏頁子項不再疊繪（隱藏計數至 22）。
- 截圖腳本 `screenshot_v20.py`（參數 gui_dir/exe/版本/表單/輸出）。

## 7. 仍未解（誠實列）

- TxtWnd Enabled/Visible 槽：語料無 VBX/DLL，無法定案。
- 有槽 VBX 22 實例串流解析中斷，實例值維持未解（待 props 型別補齊，非槽位問題）。
- Form prop43 u8 為推定（單例）；Command1_Click orphan 為推定。
- 執行期疊頁預設頁不猜：設計時 Visible=False 頁全隱藏，runtime 切換行為不在靜態證據內。
- z-order 全域序仍推定；文字溢出主體為設計裁切，3.56% 不再以模型調整壓低。
- CommonDialog prop5 型別衝突待查（未擅改）。
- 真機/Windows GUI 未測；副本未整合進主程式，整合時共用 `_fp_*` 段須兩檔同步、GUI 專屬段只進 GUI。

## 8. 產出清單（work_v20/b_form/）

- 報告：`report.md`（本檔）
- Patch：`patch_decoder.diff`、`patch_gui.diff`、`apply_patch_v20b.py`
- 副本：`decoder_v20.py`、`gui_v20.py`、`pkg_v20/`、`pkg_v19/`（修前對照）
- 量化：`quant_v20_run.py`、`stats_v20.py`、`quant_v20.log`、`stats_v20.json`、`measure_v20.log`、`preview_v20.json`
- 測試：`run_tests_v20.py`、`test_decoder_v20.log`、`test_samples_v20.log`、`test_gui_v20.log`
- 截圖：`screenshots/` 6 張＋`screenshot_v20.py`
- 研究：`research1*.py/.log`（三表單）、`research2*.py/.log`（VBX MODEL）、`classify_overlap*.py/.log`、`hidden_ancestor.py/.log`、`classify_text.py/.log`
