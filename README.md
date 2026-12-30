# VB1/VB2/VB3 萬用解碼器（Visual Basic 1.0/2.0/3.0 p-code 反編譯器）v33

純 Python 標準函式庫寫成的 Visual Basic 1.0/2.0/3.0
（VBRUN100/200/300）p-code 靜態解碼器／反編譯器，附繁體中文
GUI 與表單預覽。把 1990 年代 Win3.1 時代的 VB 程式解回可讀的
偽 Basic、常數表、符號表、表單預覽與完成度報告。

第三十三輪（2026-12-30）：加強不如競品的項目，四路研究整合
（敘述雙口徑、完整簽名/Declare、IDE/WinLite/VB5-VB6 轉介、
盲測），語料擴至 **374 支**；全 374 支偽 Basic restored
**588,191/623,274＝94.37%**、desync 0；全 353 支 94.35→**94.45%**；
主 31 VB2 99.80%/VB3 99.94%；
完整簽名證實 94.63%（含推定 97.09% 分開計）、敘述雙口徑嚴格 94.37%／可執行 99.52%；
Declare 型別完整證實 46.32%（含轉移推定 99.87% 分開計）；
strict 1,271,123/1,271,142（IDE 實開未測）。
競品對照表見展示頁與 DECODER_README：領先免費開源 MIT、繁中
GUI＋表單預覽、374 支量化、AI 說明、證據分級；不宣稱超越
未實測競品，口徑不同明講。詳見
`vb1_decoder/DECODER_README.md` 第三十三輪與
`vb1_decoder/work_v33/integrate_report.md`。

**展示頁**：https://game76420.github.io/vb1-decoder/
**下載輕量包（建議）**：[vb1-decoder-v33-輕量.zip](vb1-decoder-v33-%E8%BC%95%E9%87%8F.zip)
（561,727 B，SHA-256 `45a285bf64eb98ac7a56c4a6640ee586fea3b9e85cdcea94a3aa99093e800f39`；核心+GUI+啟動檔+說明+LICENSE）
**下載完整包**：[vb1-decoder-v33.zip](vb1-decoder-v33.zip)
（33,953,380 B，SHA-256 `d886186873f197973853aec6c32d824c2503ff94901bb9e23d68be6680730d7a`；含歷輪研究證據）
**附帶遊戲**：《老鼠復仇記》（Rodent's Revenge）HTML 重製版
https://game76420.github.io/vb1-decoder/game/

> **只做靜態分析，絕不執行原版 exe/dll。**
> 本 repo 不含原版程式二進位（樣本 exe、vbrun100/200/300.dll、
> VBX 等版權屬原權利人），使用時請自備合法取得的 VB 程式檔案與
> 對應 runtime，解碼器只讀取其位元組做靜態分析。
> 授權：自寫程式碼 MIT（見 [LICENSE](LICENSE)，著作權人 game76420）。

## 開始使用

Windows：輕量包解壓到全新資料夾（勿覆蓋舊版），雙擊
`啟動GUI.bat`，確認視窗標題含「v33（第三十三輪）」，
開啟 VB 程式 .exe 後按「開始解碼」。需 Python 3（勾選 tcl/tk）。

```bash
python3 vb1_decoder.py <程式.exe> --out <輸出目錄>          # CLI，版本自動判定
python3 vb1_decoder.py <程式.exe> --export-project <目錄>  # 匯出 VB 專案＋復原報告
python3 vb1_decoder.py <檔案> --scan                       # 格式掃描
python3 vb1_gui.py [程式.exe]                              # 繁中 GUI
```

AI agent 請先讀 `vb1_decoder/DECODER_README.md`「給 AI 的
使用說明」節（跑法、輸出判讀、證據分級、還原率口徑、硬邊界）。

## 畫面（第三十三輪，逐張分開）

TRAN Translate 表單預覽（新盲測 VB1）：

![TRAN](screenshots/formpreview-tran-vb1-v33.png)

DIGITIZE 表單預覽（新盲測 VB2）：

![DIGITIZE](screenshots/formpreview-digitize-vb2-v33.png)

EMAIL MailBox 表單預覽（新盲測 VB3）：

![EMAIL](screenshots/formpreview-email-vb3-v33.png)

EMAIL 偽 Basic：

![偽 Basic](screenshots/pseudo-basic-email-v33.png)

## 量化對照（v32 → v33）

| 組 | v32 | v33 | desync |
|---|---|---|---|
| 全 353 支 | 94.35% | **94.45%** | 0 |
| 主 31 VB2/VB3 | 99.77% / 99.91% | **99.80% / 99.94%** | 0 |
| 完整簽名（證實） | 90.96% | **94.63%**（含推定 97.09% 分開計） | 0 |
| 新盲測 21 支 | 91.49%（v32 本體） | **91.82%** | 0 |
| 全 374 支 | — | **94.37%** | 0 |

Declare 型別完整證實 46.32%（含轉移推定 99.87% 分開計）、
匯出 strict 1,271,123/1,271,142（IDE 實開未測）。
回歸 test_decoder 254/test_samples 215 ALL PASS、test_gui 86 PASS。

## 誠實邊界

VB2/VB3 程序/變數真名不在 exe 內，顯示名為推定；Tier B
推定不計 restored；z-order、疊頁預設頁、字族替代為推定；
完成度為公式口徑，不宣稱逐字原始碼還原；專案匯出 IDE 可開
未實測、VB2/3 Declare Alias 未解；Windows 真機
GUI 未測（截圖為 Xvfb 模擬環境）。
