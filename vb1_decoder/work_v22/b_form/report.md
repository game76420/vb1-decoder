# VB 解碼器第二十二輪 B 路報告：表單視覺（重疊/溢出/VBX）

- 日期：2026-12-29（Asia/Taipei）
- 範圍：研究＋副本實作，**未改主程式**（`vb1_gui.py` SHA-256
  `c24145a7…af6f`、`vb1_decoder.py` `df5470b0…6f7f`，任務前後相同）、
  未打包、未上傳；樣本/runtime/VBX 只靜態分析絕不執行。
- 副本：`gui_v22.py`/`decoder_v22.py`，可跑目錄 `pkg_v22/`（修前 `pkg_v21/`）。
  Patch：`patch_gui.diff`（474 行）、`patch_decoder.diff`（78 行）；
  共用 `_fp_*`/`_FP_*` 62 項兩檔逐字一致（AST 比對，GUI 專有
  `_fp_finish_control`/`_fp_picture_png` 為既有差異）。

## 結論先行

1. **重疊對 2,090 → 2,062**（92 支，-28；126 支 2,938 → 2,903）。
   主體仍是口徑假象與設計疊放：祖孫 1,209、容器包含 330、
   裝飾包含/重疊 261、透明標籤 101、Line/Shape bbox 86、
   同矩形疊頁 13、互動-互動候選 60（多為設計疊牌/切換鈕）。
   真 bug 是 **runtime 不可見控制項在乾淨模式照繪**（92 支 17 個、
   126 支 68 個，含 vsInForm 掃描假幾何 1287×29249 巨型灰框、
   PictureClip、ctTIPS 30×30 圖示），修後移出繪製集。
2. **文字溢出 223/6,271＝3.56% → 220/6,264＝3.51%**（92 支；
   126 支 312/9,547＝3.27% → 309/9,540＝3.24%）。降幅來自
   vsInForm 3 例假幾何移出，不以模型調整灌水。另修真繪製溢出：
   `_clip_single` 窄寬（≤4px）舊版回全字串，92 支 92 例
   （CheckBox 82、OptionButton 10）caption 全溢框外，修後裁切；
   VideoSoftElastic 乾淨模式畫控制項名、Grid/GRAPH/TxtWnd/
   通用分支未裁切文字一併修。
3. **VBX EV 未對映類別再清 14 類**：7 類補 MODEL 槽位
   （ctCHECK/ctTIPS/SpinButton/MListBox/BL3DPush/Editor/PicBtn）、
   7 類證實 MODEL 無 EV（BLCtl3D/BLFormEx/CommDlg/Ctl3D/
   DBTTip/MsgHook/VBIO）。VBX 實例 EV 未解 274 → 112。
   只剩 TxtWnd（語料無 VBX 檔）、AniPushButton（ANIBUTON.VBX
   無 MODEL 字串表）、vsViewPort（Visible pid 12/26 重複歧義）。
4. **對齊證實並實作**：SSPanel 九宮格（prop36，儲存非中中 327 例
   舊版位置錯）、SSFrame 置中（prop22=2，50 例）、ctCHECK/
   SSCheck/SSOption 右置方框、BL3DPush 對齊。列舉字串在
   THREED/CTCHECK/BLFX10.VBX 靜態證實。
5. **VBX 外觀分支續攻**：未覆蓋視覺類別 21 類全補分支
   （MhFileList/csPicture/vsPrinter/MhState/MhTool/MhCommand/
   HMeter/Gauge/MhSpread/VideoSoftIndexTab/CurTimeCtl/
   SSDrive/VBAScroll/Editor 等，126 支 drawn 合計 24 個）；
   SSRibbon 補切換按鈕斜邊＋Value 按下態（85 個）。
6. 九維度等權證實/覆蓋 **48.61/99.91 不變**（measure_preview
   --code-dir pkg_v22 重跑）。測試：decoder 251 PASS＋1 FAIL
   （意圖性語意變更，見 §6）、samples ALL PASS、gui 86 PASS。

## 1. 重疊對 2,090 逐類分解（92 支，new 口徑）

口徑同 v20 stats（clean drawn、重疊 >50% 較小者、排除直接父子名），
再拆非視覺/Line-Shape/透明標籤（`analyze_v22.py`/`analyze_v21.log`）：

| 類 | 對數 | 判定 |
|---|---|---|
| A 祖先-後代 | 1,209 | 口徑假象（容器子項，FontMonster 834） |
| B 容器包含非子項 | 330 | 設計疊放為主（SSPanel 巢狀頁面） |
| E1 裝飾包含 | 151 | 設計（SSRibbon 格＋Image、Label 疊圖） |
| E2 裝飾重疊 | 110 | 設計 |
| J 透明標籤參與 | 101 | 設計（BackStyle=0 疊底圖/面板） |
| I Line/Shape bbox | 86 | 口徑假象（bbox 非實際形狀） |
| F 互動-互動候選 | 60 | 多為設計（GOLF 瀑布疊牌、ToggleChar 同矩形切換、Grid+TextBox 編輯覆蓋、Elastic 包按鈕） |
| H 非視覺參與 | 30 | **真 bug**（見下） |
| C 同矩形疊頁 | 13 | 設計（PrintNow/Stop 同位切換等） |

集中度：FontMonster 1,180（56%）、DBLMATCH 187、InvestorsToolkit 133。
類別對 top：SSPanel-SSPanel 335、Label-SSPanel 250、TextBox-SSPanel 148
——面板巢狀設計，非幾何錯誤（幾何證實率同 v20）。

真 bug：runtime 不可見類別乾淨模式照繪。證據：MODEL 無 Visible
屬性（PictureClip/ctTIPS/DBTTip/CommonDialog/CommDlg/MsgBlaster/
VBMsg/MsgHook/Init/VBIO/SSMenu/VBMailslots/VideoSoftAwk/Ctl3D/
BLCtl3D/BLFormEx/vsInForm/CSFORM）＋類別語意（工具/對話/提示/
表單增強）＋PictureClip 既有 `runtime_visible=False`＋ctTIPS
幾何 30×30 twips 圖示形＋vsInForm 幾何為 marker 掃描假值
（1287×29249，截圖 qdialer_v21 表單下方巨型灰框）。
修法比照 MhInvisible 既有先例：`_fp_appearance` 設
`visible=False`、confidence「推定」、source 明標；乾淨模式隱藏、
除錯模式照繪。vsPrinter 有 Visible 槽且可作預覽面，不列入。

修後：clean drawn 9,948 → 9,931（92 支，-17＝PictureClip 7＋
vsInForm 7＋VideoSoftAwk/VBMsg/Init 各 1）；126 支 14,942 →
14,874（-68，含 ctTIPS 46）。重疊 2,090 → 2,062（H 類 30 → 2，
剩 ClfFld100 欄位與 vsPrinter 皆視覺控制項）；排除祖孫
881 → 853。F 類 60 不變，逐項查證為設計疊放，不猜 runtime 切換。

## 2. 文字溢出 3.56% 逐類

修前 223 例：Label 111、CheckBox 83、OptionButton 14、
SSCommand 10、vsInForm 3、CommandButton 2；BioBase 78、
MultiLabel 32、WindowsMailManager 25；無解析字型 150；
ratio >2 者 135、1.5–2 者 57、<1.1 者 7。

- **設計裁切（主體）**：BioBase 77 例 CheckBox 寬 255 twips
  僅容方框、caption 為預設「Check44」，runtime 本就裁切；
  SSCommand 方形鈕長 caption 同理。不縮字、不改行高口徑。
- **假幾何**：vsInForm 3 例（掃描假幾何）修後移出，溢出
  223 → 220（3.56% → 3.51%）。
- **真繪製溢出（GUI）**：`_clip_single` width≤4 回全字串，
  窄 CheckBox/OptionButton caption 全溢框外（92 支 92 例、
  126 支 118 例含 ctCHECK 8），截圖 biobase_bibedit_v21
  可見「Check44」疊滿勾選格；修後回空字串（runtime 裁切語意），
  v22 截圖格線乾淨。另修 VideoSoftElastic 乾淨模式畫控制項名
  （QDialer VSElastic 名稱溢按鈕）、Grid/ClfFld100/GRAPH/
  TxtWnd 名稱文字未裁切、通用分支與 Elastic caption 高度溢出
  改 `_wrap_clip`。
- **字族度量**：裝飾展示字族（Minstrel/Americo Outline/
  Wet Paint/Wedgie/Kaplan/Outline，126 支普查各 2–3 例）舊對映
  落 sans 窄估，改襯線度量近似（推定明標）。其餘溢出字型
  （MS Sans Serif 36、Helv 10、Times 11、Dingbats1 6）對映
  已在 v21 覆蓋，屬設計裁切非度量誤判。
- **對齊**：溢出例 alignment 多為未儲存（預設），對齊修正
  （§4）影響位置正確性，不改變溢出計數口徑，如實並列。

## 3. VBX EV 槽與 TxtWnd

`research_vbx_ev_v22.py` 靜態解析全語料 139 支唯一 VBX/DLL
MODEL pprops（放寬 PROPINFO 名稱驗證＋MODEL 奇數偏移步長 1，
CTTIPS.VBX MODEL 在偏移 359，舊 finder 步長 2 漏檢）：

- 補槽 7 類（Enabled, Visible）：ctCHECK (16,8)、ctTIPS (19,None)、
  SpinButton (6,7)（兩變體一致）、MListBox (4,23)、
  BL3DPush (9,8)、Editor (9,10)、PicBtn (8,9)。
  實例效果：ctCHECK Enabled=False 儲存 7 例修後灰化、
  ctTIPS Enabled 預設推定 46 例；MListBox/Editor/PicBtn
  串流未走完，實例維持未解（槽位定案待串流補齊）。
- MODEL 無 EV 7 類入 `_FP_EV_NO_PROP`：BLCtl3D、BLFormEx、
  CommDlg、Ctl3D、DBTTip、MsgHook、VBIO（共 8 實例定案）。
- VBX 實例（126 支 2,639 個）EV 任一未解 274 → 112；
  剩餘多為槽位已知但串流解析未走完（SSRibbon 30、MMControl 12、
  Mh3dButn 11 等），非槽位未解。
- **TxtWnd 仍未解**：全語料無 txtwnd/termwindow 檔名或 MODEL，
  唯一實例 VBDIAL Terminal/TermWind 維持未解明標，不猜。
- AniPushButton：ANIBUTON.VBX data segment 無屬性名字串表、
  MODEL 不可定位，維持未解。vsViewPort：MODEL Visible 出現
  pid 12（共通 -11）與 pid 26（具名）兩處，歧義不入表。

## 4. 對齊與 VBX 外觀分支

對齊槽 MODEL 定案＋VBX 列舉字串證實，入 `_FP_ALIGN_MAP`
（證實分級）並在 GUI 實作：

- SSPanel prop36 九宮格（0–2 左上/中/下、3–5 右、6–8 中）：
  儲存分布 0:174、1:92、7:36、4:18、2:15、8:14、6:14，
  舊版一律置中，327 例位置錯誤；無儲存預設推定中中（7）。
- SSFrame prop22（0左/1右/2中）：儲存 2 者 50 例舊版畫左。
- SSCheck/SSOption prop23、ctCHECK prop29 右置方框
  （ctCHECK 儲存 1 者 6 例，截圖 hebrew_cfs 對照）；
  ctCHECK Value prop31=255 勾選 X 一併實作。
- BL3DPush prop27（0左/1右/2中，無儲存實例，預設推定中）。

外觀分支：SSRibbon（85 個）圖片外補斜邊、Value prop14 按下態；
未覆蓋視覺類別補分支（清單見結論 5，類別語意推定、幾何/顏色/
caption 解析值）。runtime 不可見類別乾淨模式隱藏後，
通用灰框只剩真正未知類別。

## 5. 量化修前修後（同口徑）

| 指標 | v21 | v22 副本 |
|---|---|---|
| 92 支 clean drawn | 9,948 | 9,931（-17 非視覺） |
| 92 支重疊對 | 2,090 | **2,062**（排除祖孫 881→853） |
| 126 支重疊對 | 2,938 | **2,903**（排除祖孫 1,449→1,418） |
| 92 支文字溢出（換行感知） | 223/6,271＝3.56% | **220/6,264＝3.51%** |
| 126 支文字溢出 | 312/9,547＝3.27% | **309/9,540＝3.24%** |
| 窄框 caption 繪製溢出 | 92 例（92 支） | 0（裁切） |
| VBX EV 未解實例 | 274 | **112** |
| Visible=False 隱藏（92 支） | 945 | 966（+21 含祖先傳播差） |
| 九維度等權證實/覆蓋 | 48.61/99.91 | 48.61/99.91（不退步） |
| 回歸測試 | 252/215/86 PASS | 251+1 FAIL* / ALL PASS / 86 PASS |

\* decoder 1 FAIL 為意圖性語意變更：PictureClip 等 runtime
不可見類別 `visible` 由 None（MODEL 無此屬性）改 False（推定），
比照 MhInvisible 先例；`test_decoder.py` 第十九輪該項斷言
需整合者更新為 `visible is False`。其餘 251 項 PASS。

量化腳本：`collect_v22.py`（126 支收集）、`analyze_v22.py`
（分解＋同口徑統計）、`analyze_v21.log`/`analyze_v22.log`、
`measure_v22.log`/`preview_v22_92.json`。

## 6. 截圖（逐張，Xvfb，親看）

- `screenshots/biobase_bibedit_v21.png` / `_v22.png`：
  「Check44」溢字疊滿勾選格 → 格線乾淨（隱藏計數不變）。
- `screenshots/qdialer_v21.png` / `_v22.png`：vsInForm 假幾何
  巨型灰框（表單下方）與 VSElastic 名稱溢按鈕 → 皆消失，
  Visible=False 隱藏 2 → 4，IndexTab 分頁外觀補上。
- `screenshots/hebrew_cfs_v21.png` / `_v22.png`：ctCHECK
  右置方框（Capitalize Holidays/Monochrome 文字左、框右）、
  ctTIPS 隱藏 1 個；紅色橫線為原設計 Line 控制項，兩版相同。
- 截圖腳本 `screenshot_v22.py`（pkg/exe/版本/表單/輸出）。

## 7. 仍未解（誠實列）

- TxtWnd EV 槽：語料無 VBX/DLL，無法定案（唯一實例維持未解）。
- AniPushButton MODEL 不可定位、vsViewPort Visible 雙 pid 歧義。
- F 類互動重疊 60 與疊頁預設頁：設計疊放/runtime 切換，
  無證據不猜；z-order 仍推定。
- 文字溢出主體為設計裁切（BioBase 窄勾選框等），3.51% 不再
  以模型調整壓低；字族替代為推定。
- MListBox/Editor/PicBtn 等串流未走完實例 EV 值維持未解。
- Windows 真機 GUI 未測；副本未整合，整合時共用段兩檔同步、
  更新 test_decoder PictureClip 斷言。

## 8. 產出清單（work_v22/b_form/）

- 報告 `report.md`；Patch `patch_gui.diff`/`patch_decoder.diff`；
  套用腳本 `apply_patch_v22b.py`/`apply_gui_draw_v22.py`
- 副本 `gui_v22.py`/`decoder_v22.py`、`pkg_v22/`、`pkg_v21/`（修前）
- 量化 `collect_v22.py`、`analyze_v22.py`、`analyze_v21/v22.log/.json`、
  `measure_v22.log`、`preview_v22_92.json`、`rows_v21/v22.pkl`
- 研究 `research_vbx_ev_v22.py/.log`
- 測試 `run_tests_v22.py`、`test_*_v22.log`
- 截圖 `screenshots/` 6 張＋`screenshot_v22.py`
