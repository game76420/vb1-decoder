# VB1 解碼器（Visual Basic 1.0 p-code 反編譯器）

純 Python 標準函式庫寫成的 Visual Basic 1.0（VBRUN100）p-code
靜態解碼器／反編譯器，附繁體中文 GUI。把 1990 年代 Win3.1
時代的 VB1 程式解回可讀的偽 Basic、常數表、符號表與完成度報告。

**展示頁**：https://game76420.github.io/vb1-decoder/
**附帶遊戲**：《老鼠復仇記》（Rodent's Revenge）用本解碼器獨立
解碼重製的 HTML 版，線上試玩
https://game76420.github.io/vb1-decoder/game/

> **只做靜態分析，絕不執行原版 exe/dll。**
> 本 repo 不含原版程式二進位（rodent.exe、field100.dll、
> vbrun100.dll 等版權屬原權利人），使用時請自備合法取得的
> VB1 程式檔案，解碼器只讀取其位元組做靜態分析。

## 畫面

解碼器 GUI 總覽（解碼 rodent.exe 完成度 100.0%）：

![GUI 總覽](screenshots/gui-overview.png)

GUI 偽 Basic 分頁：

![GUI 偽 Basic](screenshots/gui-pseudo.png)

GUI 常數表分頁：

![GUI 常數表](screenshots/gui-constants.png)

命令列實際解碼 rodent.exe：

![命令列解碼](screenshots/decoder-cli.png)

HTML 改編遊戲《老鼠復仇記》桌機畫面：

![遊戲桌機畫面](screenshots/game-play.png)

HTML 改編遊戲手機豎版：

![遊戲手機豎版](screenshots/game-mobile.png)

## 功能

- NE 執行檔解析、模組／程序切分、token 對齊（失步 0）
- 語意命名、型別分類、描述子對應、呼叫與 Declare 解析
- 偽 Basic 還原：If/ElseIf/Else、Select Case、Do/While、
  GoSub/Return、屬性與方法、圖形 Line/Step 座標等
- 常數表、符號表、完成度量化報告（report.txt / report.json /
  pseudo_basic.txt）
- 繁體中文 GUI（tkinter/ttk，純標準函式庫）：開啟 exe 自動找
  同目錄 vbrun100.dll、背景解碼、程序樹點選看偽 Basic、搜尋、
  匯出報告
- 非 VB1 檔案正確拒絕，不冒充

## 完成度（11 支真 VB1 樣本）

完成度為七元件加權公式口徑（程序切分／token 對齊／語意命名／
型別分類／描述子對應／呼叫 Declare／偽 Basic），精確／家族／
generic 語意分開統計。**100.0% 指已測 11 支樣本與已定義七
元件範圍內**，不宣稱所有 VB1 程式絕對 100%。

| 樣本 | 完成度 | 精確語意 | 家族/generic/未知 | slot | 呼叫 | 偽 Basic | 失步 |
|---|---|---:|---|---|---|---|---:|
| rodent（老鼠復仇記） | 100.0% | 100% | 0/0/0 | 1355/1355 | 141/141 | 1097/1097 | 0 |
| Rattler | 100.0% | 100% | 0/0/0 | 1507/1507 | 148/148 | 1145/1145 | 0 |
| Jigsawed | 100.0% | 100% | 0/0/0 | 1465/1465 | 118/118 | 1266/1266 | 0 |
| Rockford | 100.0% | 100% | 0/0/0 | 2827/2827 | 143/143 | 3588/3588 | 0 |
| Filer | 100.0% | 100% | 0/0/0 | 333/333 | 29/29 | 663/663 | 0 |
| BBRRW | 100.0% | 100% | 0/0/0 | 1132/1132 | 109/109 | 2995/2995 | 0 |
| FONTER | 100.0% | 100% | 0/0/0 | 110/110 | 0/0 | 279/279 | 0 |
| GAPS | 100.0% | 100% | 0/0/0 | 1766/1766 | 82/82 | 3216/3216 | 0 |
| SOTCALC | 100.0% | 100% | 0/0/0 | 455/455 | 17/17 | 905/905 | 0 |
| VBDIAL | 100.0% | 100% | 0/0/0 | 1558/1558 | 218/218 | 2792/2792 | 0 |
| WINWIS | 100.0% | 100% | 0/0/0 | 1358/1358 | 79/79 | 1827/1827 | 0 |

## 用法

需要 Python 3，不依賴任何 pip 套件。

命令列：

```bash
cd vb1_decoder
python3 vb1_decoder.py <VB1程式.exe> [--runtime vbrun100.dll] [--out 輸出目錄]
```

繁體中文 GUI：

```bash
cd vb1_decoder
python3 vb1_gui.py [VB1程式.exe]
```

範例輸出（老鼠復仇記）見 `vb1_decoder/sample_output/`。

## 稽核修正紀錄（用遊戲實測驗證解碼器）

本專案的驗證方式：用解碼器輸出獨立重製《老鼠復仇記》HTML 版，
實測抓到的 bug 回頭稽核解碼器，修正後 11 樣本回歸不退步。

1. **推磚到底 bug → Else 本體漏標＋比較方向全錯**
   磚推到底應推不動卻消失。根因是偽 Basic 未輸出 `Else` 行，
   `FPushBlock` 的 `Else: Exit Do`（碰牆回傳 False）被誤讀為
   越過牆繼續掃描。另依 vbrun100 handler 定案 Integer 比較
   方向舊表全錯位（`>=`/`>`/`<`/`<=`），一併修正。
2. **時鐘座標不一樣 → 五類系統性錯誤**
   原版時鐘 HUD 置中公式 `pixTime.left = (ScaleWidth -
   pixTime.width) \ 2` 讀不出來，原因是：限定屬性名未解析
   （`prop_043b` 看不出是 left）、Sin/Cos 誤列 IDENTITY、
   Variant 運算誤列 IDENTITY、單行 If 本體遺失、控制項陣列
   與圖形 Step 座標誤呈。全部依 handler 反組譯定案修正，
   rodent 偽 Basic 的 `prop_` 歸零。

詳見 `vb1_decoder/DECODER_README.md` 與 `docs/證據報告.md`。

## 證據邊界（誠實揭露）

- DECL 372d/3736 Currency/Variant 順序：11 樣本約 10.9 萬
  token 零實例，維持推定（信心約 65%），定案需含
  `Dim x As Currency/Variant` 的可靠樣本。
- 約 50 條 VB 名稱為推測，已標明；偽 Basic 仍有少數
  `(? = …)` 缺運算元與 `field_xx` 未定名。
- 100.0% 為公式口徑，不冒充逐字原始碼還原。判讀邊界條件
  時須對照 token 層分支目標，不能只看偽 Basic 敘述順序。

## 附帶遊戲：《老鼠復仇記》HTML 重製版

`game/` 是用本解碼器重新解碼 rodent.exe、逐式還原規則的
繁體中文 HTML 版（未參照任何現成重製版），index.html +
js/ + css/ + image/，瀏覽器直接玩，手機直橫可操作。
證據逐項見 `docs/證據報告.md`。

## 授權

解碼器與自寫程式碼採 MIT 授權（見 LICENSE）。原版遊戲素材
（精靈圖等）版權屬原權利人，僅供研究與保存，見 NOTICE。
