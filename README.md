# VB1/VB2/VB3 萬用解碼器（Visual Basic 1.0/2.0/3.0 p-code 反編譯器）v24

純 Python 標準函式庫寫成的 Visual Basic 1.0/2.0/3.0
（VBRUN100/200/300）p-code 靜態解碼器／反編譯器，附繁體中文
GUI 與表單預覽。把 1990 年代 Win3.1 時代的 VB 程式解回可讀的
偽 Basic、常數表、符號表、表單預覽與完成度報告。

第二十四輪（2026-12-29）：繼續提高各項解讀率，五路研究整合
（敘述長尾、Declare/屬性/VBX、表單、封裝/散裝、盲測/匯出），
語料擴至 **185 支**；全 185 支偽 Basic restored
**321,179/350,999＝91.50%**、desync 0；全 166 支 89.63→91.06%；
主 31 VB2 98.64%/VB3 99.44%；Declare 對應鍵破解（對應
1,494/1,494、核心簽名 48.1%）；屬性真名率 92.65%；字型槽
漏讀 293→2；DOS packer 解包 7/7、散裝 .FRM 往返 28/28；
匯出往返 46/46（IDE 實開未測）。競品對照與領先項
（免費開源 MIT、繁中 GUI＋表單預覽、185 支量化、AI 說明）
見整合報告，不宣稱超越未實測競品。詳見
`vb1_decoder/DECODER_README.md` 第二十四輪與
`vb1_decoder/work_v24/integrate_report.md`。

**展示頁**：https://game76420.github.io/vb1-decoder/
**下載輕量包（建議）**：[vb1-decoder-v24-輕量.zip](vb1-decoder-v24-%E8%BC%95%E9%87%8F.zip)
（424,938 B，SHA-256 `57cf14a8c8fd742b353b6ba06eafb0e30a4b77669217aa7efcd0fcd99b0456a7`；核心+GUI+啟動檔+說明+LICENSE）
**下載完整包**：[vb1-decoder-v24.zip](vb1-decoder-v24.zip)
（26,632,703 B，SHA-256 `959e67e413c3ce55112e7034b907f73dc24479ff4316644e61ec72b4d79fff63`；含歷輪研究證據）
**附帶遊戲**：《老鼠復仇記》（Rodent's Revenge）HTML 重製版
https://game76420.github.io/vb1-decoder/game/

> **只做靜態分析，絕不執行原版 exe/dll。**
> 本 repo 不含原版程式二進位（樣本 exe、vbrun100/200/300.dll、
> VBX 等版權屬原權利人），使用時請自備合法取得的 VB 程式檔案與
> 對應 runtime，解碼器只讀取其位元組做靜態分析。
> 授權：自寫程式碼 MIT（見 [LICENSE](LICENSE)，著作權人 game76420）。

## 開始使用

Windows：輕量包解壓到全新資料夾（勿覆蓋舊版），雙擊
`啟動GUI.bat`，確認視窗標題含「v24（第二十四輪）」，
開啟 VB 程式 .exe 後按「開始解碼」。需 Python 3（勾選 tcl/tk）。

```bash
python3 vb1_decoder.py <程式.exe> --out <輸出目錄>          # CLI，版本自動判定
python3 vb1_decoder.py <程式.exe> --export-project <目錄>  # 匯出 VB 專案＋復原報告
python3 vb1_decoder.py <檔案> --scan                       # 格式掃描
python3 vb1_gui.py [程式.exe]                              # 繁中 GUI
```

AI agent 請先讀 `vb1_decoder/DECODER_README.md`「給 AI 的
使用說明」節（跑法、輸出判讀、證據分級、還原率口徑、硬邊界）。

## 畫面（第二十四輪，逐張分開）

EHI collmain 表單預覽（字型槽修復）：

![EHI](screenshots/formpreview-ehi-v24.png)

Noisy Video Poker 偽 Basic（事件簽名＋結構化）：

![偽 Basic](screenshots/pseudo-basic-v24.png)

## 量化對照（v23 → v24）

| 組 | v23 | v24 | desync |
|---|---|---|---|
| 全 166 支 | 89.63% | **91.06%** | 0 |
| 主 31 支 | 90.39% | **90.76%** | 0 |
| 主 31 VB2/VB3 | 97.50% / 98.94% | **98.64% / 99.44%** | 0 |
| 新盲測 19 支 | 92.15%（v23 本體） | **94.74%** | 0 |
| 全 185 支 | — | **91.50%** | 0 |

Declare 對應 1,494/1,494、屬性真名率 92.65%、DOS packer 7/7。
回歸 test_decoder 254/test_samples 215 ALL PASS、test_gui 86 PASS。

## 誠實邊界

VB2/VB3 程序/變數真名不在 exe 內，顯示名為推定；Tier B
推定不計 restored；z-order、疊頁預設頁、字族替代為推定；
完成度為公式口徑，不宣稱逐字原始碼還原；專案匯出 IDE 可開
未實測、VB2/3 Declare 逐引數型別未解；Windows 真機
GUI 未測（截圖為 Xvfb 模擬環境）。
