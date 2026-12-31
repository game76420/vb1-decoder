# VB1–VB4 16-bit 萬用解碼器（Visual Basic 1.0/2.0/3.0 p-code 反編譯器＋VB4 16-bit partial）v38

純 Python 標準函式庫寫成的 Visual Basic 1.0/2.0/3.0
（VBRUN100/200/300）p-code 靜態解碼器／反編譯器，新增 VB4 16-bit
（VB40016）容器/表單/控制項 partial（p-code 敘述未解明標），附繁體中文
GUI 與表單預覽。把 1990 年代 Win3.1 時代的 VB 程式解回可讀的
偽 Basic、常數表、符號表、表單預覽與完成度報告。

第三十八輪（2026-12-31）：繼續加強＋加入 VB4 16-bit，六路研究整合
（敘述長尾、完整簽名/Declare、IDE/WinLite、表單、盲測、VB4），
語料擴至 **479 支**（VB4 另列 11 支）；全 479 支偽 Basic restored
**699,670/739,874＝94.57%**、desync 1（WFORMAT）；同 458 支 94.60→**94.63%**；
主 31 VB2 99.85%/VB3 99.99%；
完整簽名證實 99.05%、敘述嚴格 94.57%（479 支）／可執行 99.52%（v33 量測）；VB4 16-bit partial（表單 56/控制項 1,260，p-code 0%）；
Declare 型別完整證實 46.32%（含轉移推定 100% 分開計）；
strict 2,288,826/2,288,853（IDE 實開未測）。
競品對照表見展示頁與 DECODER_README：領先免費開源 MIT、繁中
GUI＋表單預覽、479 支量化、AI 說明、證據分級；不宣稱超越
未實測競品，口徑不同明講。詳見
`vb1_decoder/DECODER_README.md` 第三十八輪與
`vb1_decoder/work_v38/integrate_report.md`。

**展示頁**：https://game76420.github.io/vb1-decoder/
**下載輕量包（建議）**：[vb1-decoder-v38-輕量.zip](vb1-decoder-v38-%E8%BC%95%E9%87%8F.zip)
（639,158 B，SHA-256 `fc194e332962b13e9386f4508828e3f6ed20e3bee24c670d22f538929593ce97`；核心+GUI+啟動檔+說明+LICENSE）
**下載完整包**：[vb1-decoder-v38.zip](vb1-decoder-v38.zip)
（35,276,641 B，SHA-256 `43f9204ac8eacefc3618ba09d9a81f58e61d6165fdff94eaf8cfbf6969a86cb1`；含歷輪研究證據）
**附帶遊戲**：《老鼠復仇記》（Rodent's Revenge）HTML 重製版
https://game76420.github.io/vb1-decoder/game/

> **只做靜態分析，絕不執行原版 exe/dll。**
> 本 repo 不含原版程式二進位（樣本 exe、vbrun100/200/300/vb40016.dll、
> VBX 等版權屬原權利人），使用時請自備合法取得的 VB 程式檔案與
> 對應 runtime，解碼器只讀取其位元組做靜態分析。
> 授權：自寫程式碼 MIT（見 [LICENSE](LICENSE)，著作權人 game76420）。

## 開始使用

Windows：輕量包解壓到全新資料夾（勿覆蓋舊版），雙擊
`啟動GUI.bat`，確認視窗標題含「v38（第三十八輪）」，
開啟 VB1–VB4 16-bit 程式 .exe（VB4 partial） 後按「開始解碼」。需 Python 3（勾選 tcl/tk）。

```bash
python3 vb1_decoder.py <程式.exe> --out <輸出目錄>          # CLI，版本自動判定
python3 vb1_decoder.py <程式.exe> --export-project <目錄>  # 匯出 VB 專案＋復原報告
python3 vb1_decoder.py <檔案> --scan                       # 格式掃描
python3 vb1_gui.py [程式.exe]                              # 繁中 GUI
```

AI agent 請先讀 `vb1_decoder/DECODER_README.md`「給 AI 的
使用說明」節（跑法、輸出判讀、證據分級、還原率口徑、硬邊界）。

## 畫面（第三十八輪，逐張分開）

FONTSEE 表單預覽（新盲測 VB1）：

![FONTSEE](screenshots/formpreview-fontsee-vb1-v38.png)

WCANVAS 表單預覽（新盲測 VB2）：

![WCANVAS](screenshots/formpreview-wcanvas-vb2-v38.png)

MMAKER 表單預覽（新盲測 VB3）：

![MMAKER](screenshots/formpreview-mmaker-vb3-v38.png)

QUOTEDAY 表單預覽（VB4 16-bit partial）：

![QUOTEDAY](screenshots/formpreview-quoteday-vb4-v38.png)

QUOTEDAY 偽 Basic 骨架（p-code 程序體未解）：

![偽 Basic](screenshots/pseudo-basic-quoteday-vb4-v38.png)

## 量化對照（v37 → v38）

| 組 | v37 | v38 | desync |
|---|---|---|---|
| 同 458 支 | 94.60% | **94.63%** | 0 |
| 主 31 VB2/VB3 | 99.85% / 99.99% | **99.85% / 99.99%** | 0 |
| 完整簽名（證實） | 98.49% | **99.05%** | 0 |
| 新盲測 21 支 | 92.32%（v37 本體） | **92.32%** | 1（WFORMAT） |
| 全 479 支 | — | **94.57%** | 1（WFORMAT） |
| VB4 16-bit（另列） | 辨識 0/11 | **辨識 11/11、表單 56、控制項 1,260（partial）** | 表單層 0 |

Declare 型別完整證實 46.32%（含轉移推定 100% 分開計）、
匯出 strict 2,288,826/2,288,853（IDE 實開未測）。
回歸 test_decoder 255/test_samples 215 ALL PASS、test_gui 86 PASS。

## 誠實邊界

VB2/VB3 程序/變數真名不在 exe 內，顯示名為推定；Tier B
推定不計 restored；z-order、疊頁預設頁、字族替代為推定；
完成度為公式口徑，不宣稱逐字原始碼還原；VB4 16-bit p-code 敘述未解；專案匯出 IDE 可開
未實測、VB2/3 Declare Alias 未解；Windows 真機
GUI 未測（截圖為 Xvfb 模擬環境）。
