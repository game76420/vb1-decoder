# VB1–VB4 16-bit 萬用解碼器（Visual Basic 1.0/2.0/3.0 p-code 反編譯器＋VB4 16-bit 結構化偽 Basic）v40

純 Python 標準函式庫寫成的 Visual Basic 1.0/2.0/3.0
（VBRUN100/200/300）p-code 靜態解碼器／反編譯器，VB4 16-bit
（VB40016）容器/表單/事件綁定＋p-code 結構化偽 Basic（事件命名 446/446、簽名 600/604，member 真名未解明標），附繁體中文
GUI 與表單預覽。把 1990 年代 Win3.1 時代的 VB 程式解回可讀的
偽 Basic、常數表、符號表、表單預覽與完成度報告。

第四十輪（2026-12-31）：繼續加強，六路研究整合
（VB4 偽 Basic、VB4 真名/簽名、敘述長尾、簽名/IDE、表單、盲測），
語料擴至 **509 支**（VB4 另列 23 支）；全 509 支偽 Basic restored
**752,597/795,149＝94.65%**、desync 0；同 494 支 94.67→**94.68%**；
主 31 VB2 99.88%/VB3 100.00%；
完整簽名證實 99.05%、敘述嚴格 94.65%（509 支）／可執行 99.52%（v33 量測）；VB4 16-bit 結構化偽 Basic（11 支 thunk 600/604、偽 Basic 949/1,232＝77.0%、事件命名 446/446）；
Declare 型別完整證實 46.32%（含轉移推定 100% 分開計）；
strict 2,757,881/2,757,910（355 支分批，IDE 實開未測）。
競品對照表見展示頁與 DECODER_README：領先免費開源 MIT、繁中
GUI＋表單預覽、509 支量化、AI 說明、證據分級；不宣稱超越
未實測競品，口徑不同明講。詳見
`vb1_decoder/DECODER_README.md` 第四十輪與
`vb1_decoder/work_v40/integrate_report.md`。

**展示頁**：https://game76420.github.io/vb1-decoder/
**下載輕量包（建議）**：[vb1-decoder-v40-輕量.zip](vb1-decoder-v40-%E8%BC%95%E9%87%8F.zip)
（696,433 B，SHA-256 `28eb9cc67213a021fd36bd3b2f411d80d2cf97b007b849961d3c00337e8c3ef0`；核心+GUI+啟動檔+說明+LICENSE）
**下載完整包**：[vb1-decoder-v40.zip](vb1-decoder-v40.zip)
（36,225,099 B，SHA-256 `f7a7b513e7770d781ad302df5cecd0da5a5741b52d098725f6e20fae1bdffbff`；含歷輪研究證據）
**附帶遊戲**：《老鼠復仇記》（Rodent's Revenge）HTML 重製版
https://game76420.github.io/vb1-decoder/game/

> **只做靜態分析，絕不執行原版 exe/dll。**
> 本 repo 不含原版程式二進位（樣本 exe、vbrun100/200/300/vb40016.dll、
> VBX 等版權屬原權利人），使用時請自備合法取得的 VB 程式檔案與
> 對應 runtime，解碼器只讀取其位元組做靜態分析。
> 授權：自寫程式碼 MIT（見 [LICENSE](LICENSE)，著作權人 game76420）。

## 開始使用

Windows：輕量包解壓到全新資料夾（勿覆蓋舊版），雙擊
`啟動GUI.bat`，確認視窗標題含「v40（第四十輪）」，
開啟 VB1–VB4 16-bit 程式 .exe 後按「開始解碼」。需 Python 3（勾選 tcl/tk）。

```bash
python3 vb1_decoder.py <程式.exe> --out <輸出目錄>          # CLI，版本自動判定
python3 vb1_decoder.py <程式.exe> --export-project <目錄>  # 匯出 VB 專案＋復原報告
python3 vb1_decoder.py <檔案> --scan                       # 格式掃描
python3 vb1_gui.py [程式.exe]                              # 繁中 GUI
```

AI agent 請先讀 `vb1_decoder/DECODER_README.md`「給 AI 的
使用說明」節（跑法、輸出判讀、證據分級、還原率口徑、硬邊界）。

## 畫面（第四十輪，逐張分開）

DDEUTIL 表單預覽（新盲測 VB1）：

![DDEUTIL](screenshots/formpreview-ddeutil-vb1-v40.png)

VLIBVB 表單預覽（新盲測 VB2）：

![VLIBVB](screenshots/formpreview-vlibvb-vb2-v40.png)

WEB 表單預覽（新盲測 VB3）：

![WEB](screenshots/formpreview-web-vb3-v40.png)

CTR-TEXT 表單預覽（新盲測 VB4，零控制項表單修復）：

![CTR-TEXT](screenshots/formpreview-ctrtext-vb4-v40.png)

QUOTEDAY 偽 Basic 結構化實解（VB4 Select Case）：

![偽 Basic](screenshots/pseudo-basic-quoteday-vb4-v40.png)

## 量化對照（v39 → v40）

| 組 | v39 | v40 | desync |
|---|---|---|---|
| 同 494 支 | 94.67% | **94.68%** | 0 |
| 主 31 VB2/VB3 | 99.88% / 100.00% | **99.88% / 100.00%** | 0 |
| 完整簽名（證實） | 99.05% | **99.05%**（含推定 99.79%） | 0 |
| 新盲測 15 支 VB1–3 | 93.97%（v39 本體） | **94.09%** | 0 |
| 全 509 支 | — | **94.65%** | 0 |
| VB4 16-bit（另列） | 偽 Basic 129/1,041 | **thunk 600/604、偽 Basic 949/1,232、結構化 If 770/Select 22** | 0 |

Declare 型別完整證實 46.32%（含轉移推定 100% 分開計）、
匯出 strict 2,757,881/2,757,910（355 支分批，IDE 實開未測）。
回歸 test_decoder 255/test_samples 215 ALL PASS、test_gui 86 PASS。

## 誠實邊界

VB2/VB3 程序/變數真名不在 exe 內，顯示名為推定；Tier B
推定不計 restored；z-order、疊頁預設頁、字族替代為推定；
完成度為公式口徑，不宣稱逐字原始碼還原；VB4 member 真名未解；專案匯出 IDE 可開
未實測、VB2/3 Declare Alias 未解；Windows 真機
GUI 未測（截圖為 Xvfb 模擬環境）。
