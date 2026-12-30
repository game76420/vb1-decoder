#!/usr/bin/env python3
"""v35 文件更新：README 首節、GUI_README、先看我、bat。"""
import os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
assert readme.startswith("# VB1/VB2/VB3 萬用解碼器（Python 版，第三十四輪）")
head = """# VB1/VB2/VB3 萬用解碼器（Python 版，第三十五輪）

Visual Basic 1.0/2.0/3.0（VBRUN100/200/300）p-code 靜態解碼器／
反編譯器，純 Python 標準函式庫，不依賴 pip 套件。
**只做靜態分析，絕不執行原版 exe/dll。**

## 第三十五輪（2026-12-31）：繼續加強不如競品項目

五路研究（`work_v35/a_tail|b_sig|c_ide|d_form|e_blind/report.md`）
整合為 v35，整合報告 `work_v35/integrate_report.md`。語料擴至
**416 支**（新盲測 21 支），全 416 支 restored
**641,307/679,673＝94.36%**、desync 0；全 395 支
94.45→**94.47%**（+130、逐支退步 0、改善 27 支）；主 31 支 VB2
**99.80%**/VB3 **99.97%**；新盲測 v34 本體 91.11%（desync 1）
→**91.27%**（desync 0，TIMEBILL 根因修復見下）。

- **敘述長尾**：unknown 130→**0**、family 38→**0**（全 395
  口徑）；OBJECT_ASSIGN 方向翻正（文字修正、計數不變）。
- **TIMEBILL desync 修復**：VB1 條件分支鏈（Double/Currency/
  Variant 真跳等 20 入口）handler 證據 oplen=2 補齊，全 416
  支 desync 0。
- **完整簽名**：參數描述子掃描 v2＋呼叫端標記嚴格升級，
  證實 94.73→**96.36%**（4,074/4,228、未完整 223→154）、
  含推定 **97.92%** 分開計。
- **Declare**：證實 46.32% 天花板再確認（727 支無呼叫點）；
  含轉移推定 100→**99.93%**（剩 1 支，推定衝突揭露、非證實
  退步，推定分開計）；Alias 格式未存再查證。
- **IDE 證據**：匯出 256 支、strict 159 種
  **1,888,203/1,888,231**（失敗 28 為原版值保留）；
  **IDE 實開未測明標**。WinLite 新假設全否證，維持僅偵測；
  VB5/VB6 轉介＋VB4/.NET 區分。
- **表單**：九維度等權證實 88.81→**88.88%**（保守 88.83%
  並列不擇高）。

### 競品對照（VB Source Code Recovery 宣稱，未實測；口徑不同明講）

| 項目 | 競品宣稱 | 本工具 v35 | 判定 |
|---|---|---|---|
| 價格/授權 | US$149 起付費 | 免費開源 MIT | 領先 |
| 繁中 GUI＋表單預覽 | 未宣稱 | 有（Win3.1 外觀預覽） | 領先 |
| 量化語料 | 其樣本口徑 | 416 支公開量化、desync 0 | 領先（口徑不同） |
| AI 使用說明/證據分級 | 復原報告 | 有，證實/推定/未解逐項明標 | 領先 |
| UPX/PKLite/Shrinker 解包/DLL·OCX/散裝.FRM/掃描 | 有 | 有（WinLite 僅偵測） | 做到 |
| VB5/VB6 | 一支搞定 VB1–VB6 | 辨識＋轉介 VB6 反編譯器（非整合）、VB4/.NET 區分 | 部分 |
| 事件簽名 | 真名＋簽名全對宣稱 | 名 99.9%、完整證實 96.36%（含推定 97.92% 分開計） | 接近，未超越 |
| Declare 簽名 | 56/58 宣稱 | 型別證實 46.32%（含轉移推定 99.93% 分開計） | 部分→接近 |
| 專案匯出 IDE 可開 | VB3/VB6 直接開宣稱 | strict 1,888,203/1,888,231，IDE 實開未測 | 部分，未證實 |
| 敘述還原率 | 98.1% 宣稱 | 嚴格 94.36%（416 支）／94.47%（395 支）／可執行 99.52%（v33 量測，分母口徑不同）；VB2 99.42%/VB3 99.46%（416 支） | 差距（不可直接比） |
| VB1 真名 | 識別字 99.5% 宣稱 | 程序名 99.80% | 接近（口徑不同） |

不宣稱超越未實測的競品數字；差距項逐輪攻。

"""
# 舊首節標題降為歷史節：保留原文自「## 第三十四輪」起
idx = readme.index("## 第三十四輪")
open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8").write(head + readme[idx:])

g = open(os.path.join(ROOT, "GUI_README.md"), encoding="utf-8").read()
g = g.replace("v34（第三十四輪）", "v35（第三十五輪）")
open(os.path.join(ROOT, "GUI_README.md"), "w", encoding="utf-8").write(g)

bat = open(os.path.join(ROOT, "啟動GUI.bat"), encoding="utf-8").read()
bat = bat.replace("v34（第三十四輪）", "v35（第三十五輪）")
open(os.path.join(ROOT, "啟動GUI.bat"), "w", encoding="utf-8").write(bat)

look = """VB 解碼器 v35（第三十五輪）— 先看我
================================

【重要】請解壓到「全新資料夾」，不要覆蓋舊版資料夾，
也不要在壓縮檔裡直接點開。舊資料夾裡若留有舊的
vb1_gui.py，很容易開到舊版還以為沒更新。

開啟步驟（Windows）：
1. 解壓 vb1-decoder-v35.zip（完整包，含歷輪研究報告）
   或 vb1-decoder-v35-輕量.zip（輕量包，約 0.6 MB，
   只有程式+說明）到全新資料夾。
2. 雙擊根目錄的「啟動GUI.bat」
   （或雙擊根目錄 vb1_gui.py，需已安裝 Python 3 並勾選 tcl/tk）。
3. 確認視窗標題是「VB1/VB2/VB3 萬用解碼器 v35（第三十五輪）」。
   標題沒有 v35，就是開到舊版，請回第 1 步。
4. 按「開啟檔案…」選 VB 程式的 .exe，再按「開始解碼」。
5. 切到「表單預覽」分頁。預設乾淨外觀、預設選 MainForm/Form1；
   右上「除錯標記」按鈕可切換除錯標記模式。

注意：
- 只開根目錄的 vb1_gui.py。work_vXX 資料夾是研究報告，
  不是程式入口（包內已移除舊版程式副本；輕量包
  根目錄只有一份程式入口）。
- 本工具只做靜態分析，絕不執行被解碼的 exe/dll。
- Windows 真機字型/主題尚未實測，若畫面異常請截圖回報，
  截圖請包含視窗標題列以便確認版號。
"""
open(os.path.join(ROOT, "先看我.txt"), "w", encoding="utf-8").write(look)
print("docs updated")
