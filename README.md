# VB1/VB2/VB3 萬用解碼器（Visual Basic 1.0/2.0/3.0 p-code 反編譯器）v22

純 Python 標準函式庫寫成的 Visual Basic 1.0/2.0/3.0
（VBRUN100/200/300）p-code 靜態解碼器／反編譯器，附繁體中文
GUI 與表單預覽。把 1990 年代 Win3.1 時代的 VB 程式解回可讀的
偽 Basic、常數表、符號表、表單預覽與完成度報告。

第二十二輪（2026-12-29）：五路研究整合（desync/Tier B、表單、
新盲測 21 支、語意、專案匯出/格式掃描），語料擴至 **147 支**，
desync 全語料歸零；全 147 支偽 Basic restored
**263,904/294,755＝89.53%**；全 126 支 89.32%（分子 +67，
百分比降為 VB1 epilogue 口徑收緊與分母露出，舊口徑換算
91.12% 推導）；主 31 支 VB2 97.50%、VB3 98.94%、VB1 79.33%
（口徑收緊）；新盲測 21 支 90.41%（desync 5→0）；語意抽查
n=210 加權可接受 99.85%（Wilson 95% CI 97.4–99.9%，身分名
口徑）。新增專案匯出（.MAK/.FRM/.FRX/.BAS、VB1 VB6 組合）、
散裝 .FRM 轉文字、格式掃描（138/138）、復原報告；競品
VB Source Code Recovery 宣稱逐項對照見整合報告（宣稱未實測，
差距明標：IDE 可開未實測、UPX 僅偵測、敘述率低於宣稱）。
詳見 `vb1_decoder/DECODER_README.md` 第二十二輪與
`vb1_decoder/work_v22/integrate_report.md`。

**展示頁**：https://game76420.github.io/vb1-decoder/
**下載輕量包（建議）**：[vb1-decoder-v22-輕量.zip](vb1-decoder-v22-%E8%BC%95%E9%87%8F.zip)
（357,244 B，SHA-256 `60e1bbb2f73e6d144f868f7c0afc578b2e8228a0d1b3d9270d4bb8468d6eae06`；核心+GUI+啟動檔+說明+LICENSE）
**下載完整包**：[vb1-decoder-v22.zip](vb1-decoder-v22.zip)
（23,929,611 B，SHA-256 `9c5f48a8c463573ba1ac31de34fa9444f7b44d686b4edd50355082220e42a44b`；含歷輪研究證據）
**附帶遊戲**：《老鼠復仇記》（Rodent's Revenge）HTML 重製版
https://game76420.github.io/vb1-decoder/game/

> **只做靜態分析，絕不執行原版 exe/dll。**
> 本 repo 不含原版程式二進位（樣本 exe、vbrun100/200/300.dll、
> VBX 等版權屬原權利人），使用時請自備合法取得的 VB 程式檔案與
> 對應 runtime，解碼器只讀取其位元組做靜態分析。
> 授權：自寫程式碼 MIT（見 [LICENSE](LICENSE)，著作權人 game76420）。

## 開始使用

Windows：輕量包解壓到全新資料夾（勿覆蓋舊版），雙擊
`啟動GUI.bat`，確認視窗標題含「v22（第二十二輪）」，
開啟 VB 程式 .exe 後按「開始解碼」。需 Python 3（勾選 tcl/tk）。

```bash
python3 vb1_decoder.py <程式.exe> --out <輸出目錄>          # CLI，版本自動判定
python3 vb1_decoder.py <程式.exe> --export-project <目錄>  # 匯出 VB 專案＋復原報告
python3 vb1_decoder.py <檔案> --scan                       # 格式掃描
python3 vb1_gui.py [程式.exe]                              # 繁中 GUI
```

AI agent 請先讀 `vb1_decoder/DECODER_README.md`「給 AI 的
使用說明」節（跑法、輸出判讀、證據分級、還原率口徑、硬邊界）。

## 畫面（第二十二輪，逐張分開）

BioBase 表單預覽（窄勾選框 caption 繪製溢出修正）：

![BioBase](screenshots/formpreview-biobase-v22.png)

QDialer 表單預覽（VBX 外觀分支補齊後）：

![QDialer](screenshots/formpreview-qdialer-v22.png)

HebrewCalendar 表單預覽（ctCHECK 右置方框對齊）：

![HebrewCalendar](screenshots/formpreview-hebrew-v22.png)

## 量化對照（v21 → v22；口徑變化明標）

| 組 | v21 | v22 | desync |
|---|---|---|---|
| 全 126 支 | 90.06% | 89.32%（分子 +67，口徑變嚴） | 4→0 |
| 主 31 支 | 92.79% | 90.39%（epilogue −1,206） | 0 |
| 主 31 VB2/VB3 | 96.70% / 98.75% | **97.50% / 98.94%** | 0 |
| 新盲測 21 支 | 87.57%（v21 本體） | **90.41%** | 5→0 |
| 全 147 支 | — | **89.53%** | 0 |

表單重疊（92 支）2,090→2,062、文字溢出 3.56%→3.51%、
VBX Enabled/Visible 未解 274→112。回歸測試 555 PASS
（test_decoder 254＋test_samples 215＋test_gui 86）。

## 誠實邊界

VB2/VB3 程序/變數真名不在 exe 內，顯示名為推定；Tier B
推定不計 restored；z-order、疊頁預設頁、字族替代為推定；
完成度為公式口徑，不宣稱逐字原始碼還原；專案匯出 IDE 可開
未實測、UPX 僅偵測未解包、DLL/OCX 本體不解碼；Windows 真機
GUI 未測（截圖為 Xvfb 模擬環境）。
