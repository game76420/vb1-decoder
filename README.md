# VB1/VB2/VB3 萬用解碼器（Visual Basic 1.0/2.0/3.0 p-code 反編譯器）v32

純 Python 標準函式庫寫成的 Visual Basic 1.0/2.0/3.0
（VBRUN100/200/300）p-code 靜態解碼器／反編譯器，附繁體中文
GUI 與表單預覽。把 1990 年代 Win3.1 時代的 VB 程式解回可讀的
偽 Basic、常數表、符號表、表單預覽與完成度報告。

第三十二輪（2026-12-30）：各項朝超越競品，五路研究整合
（敘述長尾、完整簽名/Declare、IDE/WinLite、表單九維度、
盲測），語料擴至 **353 支**；全 353 支偽 Basic restored
**568,444/602,494＝94.35%**、desync 0；全 332 支 94.40→**94.54%**；
主 31 VB2 99.77%/VB3 99.91%；
expr_operand_lost 693→253、call_indirect 102→7、完整簽名證實 90.96%（含推定 93.80% 分開計）；
Declare 型別完整證實 46.32%（含轉移推定 99.13% 分開計）；
strict 1,170,144/1,170,156（IDE 實開未測）。
競品對照表見展示頁與 DECODER_README：領先免費開源 MIT、繁中
GUI＋表單預覽、353 支量化、AI 說明、證據分級；不宣稱超越
未實測競品，口徑不同明講。詳見
`vb1_decoder/DECODER_README.md` 第三十二輪與
`vb1_decoder/work_v32/integrate_report.md`。

**展示頁**：https://game76420.github.io/vb1-decoder/
**下載輕量包（建議）**：[vb1-decoder-v32-輕量.zip](vb1-decoder-v32-%E8%BC%95%E9%87%8F.zip)
（555,434 B，SHA-256 `030cbce2683f1c53987830e1486603c235b041a43fbff63d3006c58ebc234433`；核心+GUI+啟動檔+說明+LICENSE）
**下載完整包**：[vb1-decoder-v32.zip](vb1-decoder-v32.zip)
（30,658,660 B，SHA-256 `7c5ca3ba20f7baa81dc32f02444eb9d34966365bb22a5a33365b5a0791e22016`；含歷輪研究證據）
**附帶遊戲**：《老鼠復仇記》（Rodent's Revenge）HTML 重製版
https://game76420.github.io/vb1-decoder/game/

> **只做靜態分析，絕不執行原版 exe/dll。**
> 本 repo 不含原版程式二進位（樣本 exe、vbrun100/200/300.dll、
> VBX 等版權屬原權利人），使用時請自備合法取得的 VB 程式檔案與
> 對應 runtime，解碼器只讀取其位元組做靜態分析。
> 授權：自寫程式碼 MIT（見 [LICENSE](LICENSE)，著作權人 game76420）。

## 開始使用

Windows：輕量包解壓到全新資料夾（勿覆蓋舊版），雙擊
`啟動GUI.bat`，確認視窗標題含「v32（第三十二輪）」，
開啟 VB 程式 .exe 後按「開始解碼」。需 Python 3（勾選 tcl/tk）。

```bash
python3 vb1_decoder.py <程式.exe> --out <輸出目錄>          # CLI，版本自動判定
python3 vb1_decoder.py <程式.exe> --export-project <目錄>  # 匯出 VB 專案＋復原報告
python3 vb1_decoder.py <檔案> --scan                       # 格式掃描
python3 vb1_gui.py [程式.exe]                              # 繁中 GUI
```

AI agent 請先讀 `vb1_decoder/DECODER_README.md`「給 AI 的
使用說明」節（跑法、輸出判讀、證據分級、還原率口徑、硬邊界）。

## 畫面（第三十二輪，逐張分開）

Einstein Form1 表單預覽（新盲測 VB1）：

![Einstein](screenshots/formpreview-einstein-vb1-v32.png)

EQUATOR Equator 表單預覽（新盲測 VB2）：

![EQUATOR](screenshots/formpreview-equator-vb2-v32.png)

STAFF Form1 表單預覽（新盲測 VB3）：

![STAFF](screenshots/formpreview-staff-vb3-v32.png)

DAEDALUS 偽 Basic：

![偽 Basic](screenshots/pseudo-basic-daedalus-v32.png)

## 量化對照（v31 → v32）

| 組 | v31 | v32 | desync |
|---|---|---|---|
| 全 332 支 | 94.40% | **94.54%** | 0 |
| 主 31 VB2/VB3 | 99.75% / 99.91% | **99.77% / 99.91%** | 0 |
| 完整簽名（證實） | 90.96% | **90.96%**（含推定 93.80% 分開計） | 0 |
| 新盲測 21 支 | 91.47%（v31 本體） | **91.57%** | 0 |
| 全 353 支 | — | **94.35%** | 0 |

Declare 型別完整證實 46.32%（含轉移推定 99.13% 分開計）、
匯出 strict 1,170,144/1,170,156（IDE 實開未測）。
回歸 test_decoder 254/test_samples 215 ALL PASS、test_gui 86 PASS。

## 誠實邊界

VB2/VB3 程序/變數真名不在 exe 內，顯示名為推定；Tier B
推定不計 restored；z-order、疊頁預設頁、字族替代為推定；
完成度為公式口徑，不宣稱逐字原始碼還原；專案匯出 IDE 可開
未實測、VB2/3 Declare Alias 未解；Windows 真機
GUI 未測（截圖為 Xvfb 模擬環境）。
