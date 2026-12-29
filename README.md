# VB1/VB2/VB3 萬用解碼器（Visual Basic 1.0/2.0/3.0 p-code 反編譯器）v21

純 Python 標準函式庫寫成的 Visual Basic 1.0/2.0/3.0
（VBRUN100/200/300）p-code 靜態解碼器／反編譯器，附繁體中文
GUI 與表單預覽。把 1990 年代 Win3.1 時代的 VB 程式解回可讀的
偽 Basic、常數表、符號表、表單預覽與完成度報告。

第二十一輪（2026-12-29）：四路研究整合（長尾 token 逐類攻、
表單殘餘、語意守衛、新盲測 34 支），語料擴至 **126 支**；
全語料偽 Basic restored **212,090/235,488＝90.06%**、desync 4；
主 31 支 VB2 96.70%、VB3 98.75%、VB1 85.43%；新盲測 34 支
87.11%（desync 13→0）；語意抽查 n=210 加權可接受 99.66%
（Wilson 95% CI 97.4–99.9%，身分名口徑）。詳見
`vb1_decoder/DECODER_README.md` 第二十一輪與
`vb1_decoder/work_v21/integrate_report.md`。

**展示頁**：https://game76420.github.io/vb1-decoder/
**下載輕量包（建議）**：[vb1-decoder-v21-輕量.zip](vb1-decoder-v21-%E8%BC%95%E9%87%8F.zip)
（329,948 B，SHA-256 `93f89e888022c3248b93874932ba00f1c0480e8574ce5469aa1a240d3ca2bc1f`；核心+GUI+啟動檔+說明+LICENSE）
**下載完整包**：[vb1-decoder-v21.zip](vb1-decoder-v21.zip)
（21,324,031 B，SHA-256 `d215f850a7141096e1c124f6289e42078b110aba2ec17baa6e6589f8f27b6f80`；含歷輪研究證據）
**附帶遊戲**：《老鼠復仇記》（Rodent's Revenge）HTML 重製版
https://game76420.github.io/vb1-decoder/game/

> **只做靜態分析，絕不執行原版 exe/dll。**
> 本 repo 不含原版程式二進位（樣本 exe、vbrun100/200/300.dll、
> VBX 等版權屬原權利人），使用時請自備合法取得的 VB 程式檔案與
> 對應 runtime，解碼器只讀取其位元組做靜態分析。
> 授權：自寫程式碼 MIT（見 [LICENSE](LICENSE)，著作權人 game76420）。

## 開始使用

Windows：輕量包解壓到全新資料夾（勿覆蓋舊版），雙擊
`啟動GUI.bat`，確認視窗標題含「v21（第二十一輪）」，
開啟 VB 程式 .exe 後按「開始解碼」。需 Python 3（勾選 tcl/tk）。

```bash
python3 vb1_decoder.py <程式.exe> --out <輸出目錄>  # CLI，版本自動判定
python3 vb1_gui.py [程式.exe]                     # 繁中 GUI
```

AI agent 請先讀 `vb1_decoder/DECODER_README.md`「給 AI 的
使用說明」節（跑法、輸出判讀、證據分級、還原率口徑、硬邊界）。

## 畫面（第二十一輪，逐張分開）

VB1 表單預覽（BBRRW PrefList）：

![VB1 表單預覽](screenshots/formpreview-vb1-v21.png)

VB2 表單預覽（WavSorter MainForm）：

![VB2 表單預覽](screenshots/formpreview-vb2-v21.png)

VB3 FontMonster MainForm（隱藏頁子項不再疊繪）：

![FontMonster](screenshots/formpreview-fontmonster-v21.png)

偽 Basic（BCRYP）：

![偽 Basic](screenshots/pseudo-basic-v21.png)

新盲測 HebrewCalendar（ctCHECK 核取方塊）：

![HebrewCalendar](screenshots/formpreview-hebrew-vbx-v21.png)

VB1 WinCraps aboutfrm（零控制項表單破解）：

![WinCraps](screenshots/formpreview-wincraps-about-v21.png)

## 量化對照（v19 → v21，同口徑）

| 組 | v19 | v21 | desync |
|---|---|---|---|
| 全 92 支 | 88.06% | **90.96%** | 30→4 |
| 主 31 支 | 92.80% | 92.79%（守衛口徑變嚴） | 0 |
| 新盲測 34 支 | 83.74% | **87.11%** | 13→0 |
| 全 126 支 | — | **90.06%** | 4 |

表單全 126 支：1,068 表單、23,762 控制項；九維度（92 支）
等權證實 48.61%、覆蓋 99.91%。回歸 test_decoder 252、
test_samples 215、test_gui 86 全 PASS。

## 誠實邊界

VB2/VB3 程序/變數真名不在 exe 內，顯示名為推定；Tier B
推定不計 restored；z-order、疊頁預設頁、字族替代為推定；
完成度為公式口徑，不宣稱逐字原始碼還原；Windows 真機
GUI 未測（截圖為 Xvfb 模擬環境）。
