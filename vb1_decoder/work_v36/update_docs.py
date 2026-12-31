#!/usr/bin/env python3
"""v36 文件更新：README 首節、GUI_README、先看我、bat。"""
import os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
assert readme.startswith("# VB1/VB2/VB3 萬用解碼器（Python 版，第三十五輪）")
head = """# VB1/VB2/VB3 萬用解碼器（Python 版，第三十六輪）

Visual Basic 1.0/2.0/3.0（VBRUN100/200/300）p-code 靜態解碼器／
反編譯器，純 Python 標準函式庫，不依賴 pip 套件。
**只做靜態分析，絕不執行原版 exe/dll。**

## 第三十六輪（2026-12-31）：繼續加強

五路研究（`work_v36/a_tail|b_sig|c_ide|d_form|e_blind/report.md`）
整合為 v36，整合報告 `work_v36/integrate_report.md`。語料擴至
**437 支**（新盲測 21 支），全 437 支 restored
**655,699/695,093＝94.33%**、desync 0；全 416 支
94.36→**94.37%**（+93、逐支退步 0）；主 31 支 VB2
**99.80%**/VB3 **99.97%**；新盲測 v35 本體 92.65%
→**92.73%**（desync 0）。

- **敘述長尾**：unknown 148→**0**、family 5→**0**（全 416
  口徑）；三處 oplen 少計根因修正，Tier B 猜測明標不計分。
- **完整簽名**：間接呼叫納入呼叫端證據＋參數描述子 DESC
  上下文，證實 96.36→**97.33%**（4,115/4,228、未完整
  154→113）、含推定 **98.32%** 分開計。
- **Declare**：證實 46.32% 天花板維持；含轉移推定
  **99.93%**（剩 1 支，推定衝突揭露，推定分開計）。
- **IDE 證據**：匯出驗證擴至 277 支、strict 163 種
  **2,044,960/2,044,981**（失敗 21 皆 TabIndex 原版值保留，
  另 7 項檢查器口徑修正分開揭露）；IDE 載入風險盤點寫入
  復原報告；**IDE 實開未測明標**。WinLite 新假設全否證，
  維持僅偵測。
- **表單**：九維度等權證實 88.88→**88.90%**（保守 88.88%
  並列不擇高）。

### 競品對照（VB Source Code Recovery 宣稱，未實測；口徑不同明講）

| 項目 | 競品宣稱 | 本工具 v36 | 判定 |
|---|---|---|---|
| 價格/授權 | US$149 起付費 | 免費開源 MIT | 領先 |
| 繁中 GUI＋表單預覽 | 未宣稱 | 有（Win3.1 外觀預覽） | 領先 |
| 量化語料 | 其樣本口徑 | 437 支公開量化、desync 0 | 領先（口徑不同） |
| AI 使用說明/證據分級 | 復原報告 | 有，證實/推定/未解逐項明標 | 領先 |
| UPX/PKLite/Shrinker 解包/DLL·OCX/散裝.FRM/掃描 | 有 | 有（WinLite 僅偵測） | 做到 |
| VB5/VB6 | 一支搞定 VB1–VB6 | 辨識＋轉介 VB6 反編譯器（非整合）、VB4/.NET 區分 | 部分 |
| 事件簽名 | 真名＋簽名全對宣稱 | 名 99.9%、完整證實 97.33%（含推定 98.32% 分開計） | 接近，未超越 |
| Declare 簽名 | 56/58 宣稱 | 型別證實 46.32%（含轉移推定 99.93% 分開計） | 部分→接近 |
| 專案匯出 IDE 可開 | VB3/VB6 直接開宣稱 | strict 2,044,960/2,044,981，IDE 實開未測 | 部分，未證實 |
| 敘述還原率 | 98.1% 宣稱 | 嚴格 94.33%（437 支）／可執行 99.52%（v33 量測，分母口徑不同）；VB2 99.42%/VB3 99.49%（437 支） | 差距（不可直接比） |
| VB1 真名 | 識別字 99.5% 宣稱 | 程序名 99.80% | 接近（口徑不同） |

不宣稱超越未實測的競品數字；差距項逐輪攻。

"""
idx = readme.index("## 第三十五輪")
open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8").write(head + readme[idx:])
for fn in ("GUI_README.md", "啟動GUI.bat"):
    t = open(os.path.join(ROOT, fn), encoding="utf-8").read()
    t = t.replace("v35（第三十五輪）", "v36（第三十六輪）")
    open(os.path.join(ROOT, fn), "w", encoding="utf-8").write(t)
look = open(os.path.join(ROOT, "先看我.txt"), encoding="utf-8").read()
look = look.replace("v35", "v36").replace("第三十五輪", "第三十六輪")
open(os.path.join(ROOT, "先看我.txt"), "w", encoding="utf-8").write(look)
print("docs updated")
