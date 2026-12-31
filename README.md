# VB1/VB2/VB3 萬用解碼器（Visual Basic 1.0/2.0/3.0 p-code 反編譯器）v36

純 Python 標準函式庫寫成的 Visual Basic 1.0/2.0/3.0
（VBRUN100/200/300）p-code 靜態解碼器／反編譯器，附繁體中文
GUI 與表單預覽。把 1990 年代 Win3.1 時代的 VB 程式解回可讀的
偽 Basic、常數表、符號表、表單預覽與完成度報告。

第三十六輪（2026-12-31）：繼續加強，五路研究整合
（敘述長尾、完整簽名/Declare、IDE/WinLite、表單、盲測），
語料擴至 **437 支**；全 437 支偽 Basic restored
**655,699/695,093＝94.33%**、desync 0；全 416 支 94.36→**94.37%**；
主 31 VB2 99.80%/VB3 99.97%；
完整簽名證實 97.33%（含推定 98.32% 分開計）、敘述嚴格 94.33%／可執行 99.52%（v33 量測）；
Declare 型別完整證實 46.32%（含轉移推定 99.93% 分開計）；
strict 2,044,960/2,044,981（IDE 實開未測）。
競品對照表見展示頁與 DECODER_README：領先免費開源 MIT、繁中
GUI＋表單預覽、437 支量化、AI 說明、證據分級；不宣稱超越
未實測競品，口徑不同明講。詳見
`vb1_decoder/DECODER_README.md` 第三十六輪與
`vb1_decoder/work_v36/integrate_report.md`。

**展示頁**：https://game76420.github.io/vb1-decoder/
**下載輕量包（建議）**：[vb1-decoder-v36-輕量.zip](vb1-decoder-v36-%E8%BC%95%E9%87%8F.zip)
（605,403 B，SHA-256 `b0ffea519ccd98e50cb5985a48a49258437fef23ae0cd9ddc19bd0b027b4baec`；核心+GUI+啟動檔+說明+LICENSE）
**下載完整包**：[vb1-decoder-v36.zip](vb1-decoder-v36.zip)
（36,660,884 B，SHA-256 `8b1f9db5bce5d352c9c2cf73de5eda02e410904589e392a603cbcd3e8b5dbcf7`；含歷輪研究證據）
**附帶遊戲**：《老鼠復仇記》（Rodent's Revenge）HTML 重製版
https://game76420.github.io/vb1-decoder/game/

> **只做靜態分析，絕不執行原版 exe/dll。**
> 本 repo 不含原版程式二進位（樣本 exe、vbrun100/200/300.dll、
> VBX 等版權屬原權利人），使用時請自備合法取得的 VB 程式檔案與
> 對應 runtime，解碼器只讀取其位元組做靜態分析。
> 授權：自寫程式碼 MIT（見 [LICENSE](LICENSE)，著作權人 game76420）。

## 開始使用

Windows：輕量包解壓到全新資料夾（勿覆蓋舊版），雙擊
`啟動GUI.bat`，確認視窗標題含「v36（第三十六輪）」，
開啟 VB 程式 .exe 後按「開始解碼」。需 Python 3（勾選 tcl/tk）。

```bash
python3 vb1_decoder.py <程式.exe> --out <輸出目錄>          # CLI，版本自動判定
python3 vb1_decoder.py <程式.exe> --export-project <目錄>  # 匯出 VB 專案＋復原報告
python3 vb1_decoder.py <檔案> --scan                       # 格式掃描
python3 vb1_gui.py [程式.exe]                              # 繁中 GUI
```

AI agent 請先讀 `vb1_decoder/DECODER_README.md`「給 AI 的
使用說明」節（跑法、輸出判讀、證據分級、還原率口徑、硬邊界）。

## 畫面（第三十六輪，逐張分開）

WINSTOCK 表單預覽（新盲測 VB1）：

![WINSTOCK](screenshots/formpreview-winstock-vb1-v36.png)

MINICAL 表單預覽（新盲測 VB2）：

![MINICAL](screenshots/formpreview-minical-vb2-v36.png)

ELIM1 表單預覽（新盲測 VB3）：

![ELIM1](screenshots/formpreview-elim1-vb3-v36.png)

ELIM1 偽 Basic：

![偽 Basic](screenshots/pseudo-basic-elim1-v36.png)

## 量化對照（v35 → v36）

| 組 | v35 | v36 | desync |
|---|---|---|---|
| 全 416 支 | 94.36% | **94.37%** | 0 |
| 主 31 VB2/VB3 | 99.80% / 99.97% | **99.80% / 99.97%** | 0 |
| 完整簽名（證實） | 96.36% | **97.33%**（含推定 98.32% 分開計） | 0 |
| 新盲測 21 支 | 92.65%（v35 本體） | **92.73%** | 0 |
| 全 437 支 | — | **94.33%** | 0 |

Declare 型別完整證實 46.32%（含轉移推定 99.93% 分開計）、
匯出 strict 2,044,960/2,044,981（IDE 實開未測）。
回歸 test_decoder 254/test_samples 215 ALL PASS、test_gui 86 PASS。

## 誠實邊界

VB2/VB3 程序/變數真名不在 exe 內，顯示名為推定；Tier B
推定不計 restored；z-order、疊頁預設頁、字族替代為推定；
完成度為公式口徑，不宣稱逐字原始碼還原；專案匯出 IDE 可開
未實測、VB2/3 Declare Alias 未解；Windows 真機
GUI 未測（截圖為 Xvfb 模擬環境）。
