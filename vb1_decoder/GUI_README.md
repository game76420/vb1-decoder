# VB1–VB4 16-bit 萬用解碼器 v41（第四十一輪）— 繁體中文 GUI 介面

VB4 16-bit（VB40016）為 **partial**：容器/表單/控制項解析與表單預覽、偽 Basic 骨架（明標 p-code 程序體未解），p-code 敘述解碼 0%，不與 VB1–VB3 敘述口徑混算。

`vb1_gui.py` 是解碼核心 `vb1_decoder.py` 的圖形介面，純 Python
標準函式庫 tkinter/ttk，不依賴 pip 套件。介面全繁體中文。
**只做靜態分析，絕不執行被解碼的 exe/dll。**

> 本文件為 GUI 獨立說明，第三十輪更新（標題顯示版號 v29、防開到舊版，見主 README 第三十輪）。

## 啟動方式

Windows：解壓到全新資料夾（勿覆蓋舊版），雙擊根目錄
`啟動GUI.bat`，確認視窗標題含「v41（第四十一輪）」；
標題無版號即開到舊版。詳見根目錄 `先看我.txt`。

```bash
# 開啟 GUI
python3 vb1_gui.py

# 開啟 GUI 並預載檔案
python3 vb1_gui.py <VB程式.exe>
```

- Windows：安裝 Python 3（勾選 tcl/tk）後，雙擊 `vb1_gui.py`
  或在命令列執行 `python vb1_gui.py`。
- `vb1_gui.py` 必須與 `vb1_decoder.py`（解碼核心）在同一目錄，
  GUI 以 import 呼叫核心，不修改核心邏輯。
- 若 Python 環境沒有 tkinter，GUI 會提示改用命令列版
  `python3 vb1_decoder.py <VB程式.exe> --out 報告目錄`。

## 功能

- **開啟 VB1–VB4 16-bit 程式**：檔案選擇對話框選 .exe；選檔即由
  NE import 判定版本（狀態列顯示 VB1/VB2/VB3/VB4 16-bit），自動尋找 exe
  同目錄對應 `vbrun100/200/300/vb40016.dll`（不分大小寫）填入 Runtime
  欄，也可手動指定；配錯版 runtime 不使用並在總覽警告。
  VB1 留空且找不到時以內建表解碼並明示覆蓋率可能降低；
  VB2/VB3 無 runtime 時 token 層未解碼、完成度歸零。
- **開始解碼**：背景執行緒執行，狀態列顯示進度提示與進度條，
  介面不卡住。
- **總覽報告分頁**：VB 版本、完成度大字百分比、各元件（程序切分／
  token 對齊／語意命名／型別分類／描述子對應／呼叫 Declare／
  偽 Basic）權重與覆蓋率進度條、模組清單與統計；VB1 另列
  Strict-A 同分母/可執行分母三口徑（口徑變嚴非退步）；VB2/VB3
  另列結構化 If/保留分支/Label/For 配對、間接呼叫 id2 模板命中、
  表單/控制項名與程序名直接還原 0%（顯示名為模組+序號推定）。
- **模組／程序樹**（左側）：點選程序自動切到「偽 Basic」分頁
  顯示該程序還原結果。
- **偽 Basic 分頁**：逐程序還原的偽原始碼。
- **表單/Declare 分頁**（VB2/VB3）：表單 caption/幾何、控制項記錄
  （類別推定/caption/幾何/font）、事件參照（控制項_事件推定名）、
  Declare 清單與外部描述子、各模組呼叫目標摘要。
- **表單預覽分頁**（第十一輪新增）：表單清單選擇後，Canvas 照
  解析出的座標/尺寸（twips，15 twips=1px）比例畫視窗框、標題列
  與控制項近似外觀（按鈕/標籤/文字框/圖片框/清單/框架/勾選等，
  caption 顯示），可縮放適應或實際大小；點控制項顯示名稱/類別/
  座標/caption。座標與類別皆為串流解析推定並明標；缺座標的控制項
  （選單/Timer/VBX/無記錄者）列在右側缺漏清單，不亂畫。
  VB1/VB2/VB3 皆支援（第十一輪 decoder patch 後報告含 forms/
  幾何，與 GUI 共用串流解析；VB1 exe 不可用時 GUI 退回報告 forms）。
- **常數表分頁**：陣列常數表（含上界、已賦值索引、名稱來源）、
  純量常數賦值、Declare 外部函式簽名。
- **符號表分頁**：表格列出全部模組符號（模組／名稱／偏移／
  Hash／Flag）；VB2/VB3 為表單/控制項名。
- **原始 JSON 分頁**：完整解碼報告 JSON（切換分頁時才載入，
  避免解碼完成瞬間卡 UI）。
- **搜尋**：上方搜尋框在目前文字分頁找文字（不分大小寫），
  命中標記黃底、再按一次找下一個、到底繞回開頭；「清除標記」
  移除標記。符號表為表格分頁，不適用文字搜尋。
- **匯出報告**：選資料夾後寫入 `report.txt`、`report.json`、
  `pseudo_basic.txt`（與命令列版 `--out` 相同格式）。
- **非支援檔案**：顯示友善訊息說明只支援匯入
  VBRUN100/200/300 的 VB1/VB2/VB3 程式，完成度 0%，不冒充
  解碼成功（判定只看版本欄位，不以有模組 fallback）；
  解碼例外也轉為繁中錯誤對話框。

## 測試

```bash
python3 test_gui.py                 # 純邏輯測試（不需顯示環境）
xvfb-run -a python3 test_gui.py     # 含 UI 建構與流程測試（Linux 虛擬顯示）
```

- 邏輯測試：runtime 自動尋找、rodent.exe 實測解碼（完成度、
  元件權重、常數表、符號表、偽 Basic、匯出三檔）、非支援判定與
  modules fallback 回歸、VB2/VB3 總覽/程序樹/偽 Basic/符號表、
  第十輪結構化第二期與間接命中總覽（本地交付，未上傳）。
- UI 測試：分頁籤、預載 exe、完成度顯示、程序樹點選顯示
  偽 Basic、搜尋標記與清除。
- GUI 截圖見 `gui_screenshots/`（01–03 rodent 總覽／偽 Basic／
  常數表，04 VB2 Ball Climber、05 VB3 SWATM、08 VB2 第七輪總覽、
  09 VB3 第七輪表單/Declare，虛擬顯示實跑截取）。

## 未驗證事項

- Windows 真機未測：字型（微軟正黑體）與 ttk 主題在 Windows
  的實際呈現、雙擊啟動行為，需真機確認。
- 大型程式（如 Rockford 213 程序、VB3 BCRYP 242 程序）GUI 載入效能未量化；
  原始 JSON 已做延遲載入，符號表一次填入全部列。
