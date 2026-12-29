# VB1/VB2/VB3 萬用解碼器（Visual Basic 1.0/2.0/3.0 p-code 反編譯器）v23

純 Python 標準函式庫寫成的 Visual Basic 1.0/2.0/3.0
（VBRUN100/200/300）p-code 靜態解碼器／反編譯器，附繁體中文
GUI 與表單預覽。把 1990 年代 Win3.1 時代的 VB 程式解回可讀的
偽 Basic、常數表、符號表、表單預覽與完成度報告。

第二十三輪（2026-12-29）：朝超越競品 VB Source Code Recovery
進步，五路研究整合（UPX 解包、事件簽名、匯出 IDE 化、
Declare/DLL、VB1 真名/盲測），語料擴至 **166 支**；全 166 支
偽 Basic restored **277,091/309,162＝89.63%**、desync 0；
UPX 解包 38/38（與 upx -d 逐位元組同 37/37）；事件名證實
99.9%、完整簽名 80.3%；匯出屬性真名率 92.47%、往返 1.0
（IDE 實開未測）；Declare VB1 完整 449/489；VBX 95/101、
OCX 17/17 解碼；VB1 程序名 99.80%。競品對照與領先項
（免費開源 MIT、繁中 GUI＋表單預覽、166 支量化、AI 說明）
見整合報告，不宣稱超越未實測競品。詳見
`vb1_decoder/DECODER_README.md` 第二十三輪與
`vb1_decoder/work_v23/integrate_report.md`。

**展示頁**：https://game76420.github.io/vb1-decoder/
**下載輕量包（建議）**：[vb1-decoder-v23-輕量.zip](vb1-decoder-v23-%E8%BC%95%E9%87%8F.zip)
（403,587 B，SHA-256 `49d5e7fd19b40f4d9f29750e8880088814cd495354fb420dc4b3da8d2bf0178f`；核心+GUI+啟動檔+說明+LICENSE）
**下載完整包**：[vb1-decoder-v23.zip](vb1-decoder-v23.zip)
（25,383,605 B，SHA-256 `ad482239c9d3f93b3c273bf3af674ecf2bb20fc4ad1ca34ea922bc492f2c0610`；含歷輪研究證據）
**附帶遊戲**：《老鼠復仇記》（Rodent's Revenge）HTML 重製版
https://game76420.github.io/vb1-decoder/game/

> **只做靜態分析，絕不執行原版 exe/dll。**
> 本 repo 不含原版程式二進位（樣本 exe、vbrun100/200/300.dll、
> VBX 等版權屬原權利人），使用時請自備合法取得的 VB 程式檔案與
> 對應 runtime，解碼器只讀取其位元組做靜態分析。
> 授權：自寫程式碼 MIT（見 [LICENSE](LICENSE)，著作權人 game76420）。

## 開始使用

Windows：輕量包解壓到全新資料夾（勿覆蓋舊版），雙擊
`啟動GUI.bat`，確認視窗標題含「v23（第二十三輪）」，
開啟 VB 程式 .exe 後按「開始解碼」。需 Python 3（勾選 tcl/tk）。

```bash
python3 vb1_decoder.py <程式.exe> --out <輸出目錄>          # CLI，版本自動判定
python3 vb1_decoder.py <程式.exe> --export-project <目錄>  # 匯出 VB 專案＋復原報告
python3 vb1_decoder.py <檔案> --scan                       # 格式掃描
python3 vb1_gui.py [程式.exe]                              # 繁中 GUI
```

AI agent 請先讀 `vb1_decoder/DECODER_README.md`「給 AI 的
使用說明」節（跑法、輸出判讀、證據分級、還原率口徑、硬邊界）。

## 畫面（第二十三輪，逐張分開）

CapClock 2.5 表單預覽（新盲測 VB3）：

![CapClock](screenshots/formpreview-capclock-v23.png)

Ball Climber 偽 Basic（簽名標頭＋證據註解）：

![偽 Basic](screenshots/pseudo-basic-v23.png)

## 量化對照（v22 → v23）

| 組 | v22 | v23 | desync |
|---|---|---|---|
| 全 147 支 | 89.53% | **89.58%** | 0 |
| 主 31 支 | 90.39% | 90.39%（不退步） | 0 |
| 主 31 VB2/VB3 | 97.50% / 98.94% | **97.50% / 98.94%** | 0 |
| 新盲測 19 支 | 90.52%（v22 本體） | **90.52%** | 0 |
| 全 166 支 | — | **89.63%** | 0 |

UPX 解包 38/38、事件名證實 99.9%、匯出真名率 92.47%。
回歸 test_decoder/test_samples ALL PASS、test_gui Xvfb 86 PASS。

## 誠實邊界

VB2/VB3 程序/變數真名不在 exe 內，顯示名為推定；Tier B
推定不計 restored；z-order、疊頁預設頁、字族替代為推定；
完成度為公式口徑，不宣稱逐字原始碼還原；專案匯出 IDE 可開
未實測、VB2/3 Declare 名稱對應未可靠；Windows 真機
GUI 未測（截圖為 Xvfb 模擬環境）。
