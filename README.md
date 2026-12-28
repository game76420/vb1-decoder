# VB1/VB2/VB3 萬用解碼器（Visual Basic 1.0/2.0/3.0 p-code 反編譯器）

純 Python 標準函式庫寫成的 Visual Basic 1.0/2.0/3.0
（VBRUN100/200/300）p-code 靜態解碼器／反編譯器，附繁體中文
GUI。把 1990 年代 Win3.1 時代的 VB 程式解回可讀的偽 Basic、
常數表、符號表與完成度報告。第六輪（2026-12-28）新增
VB2/VB3 支援，VB1 11 支樣本回歸維持全 100.0%。

**展示頁**：https://game76420.github.io/vb1-decoder/
**下載第六輪**：[vb1-decoder-v6.zip](vb1-decoder-v6.zip)
（1,223,477 B，SHA-256
`2506f35d7e9a96130e1680c14f03f1628d2eef649f91d9afed50cfeee1ce7027`）
**附帶遊戲**：《老鼠復仇記》（Rodent's Revenge）用本解碼器獨立
解碼重製的 HTML 版，線上試玩
https://game76420.github.io/vb1-decoder/game/

> **只做靜態分析，絕不執行原版 exe/dll。**
> 本 repo 不含原版程式二進位（樣本 exe、vbrun100/200/300.dll
> 等版權屬原權利人），使用時請自備合法取得的 VB 程式檔案與
> 對應 runtime，解碼器只讀取其位元組做靜態分析。

## 支援版本

| 版本 | NE import | runtime | 容器 | 語意表 | 樣本實測 |
|---|---|---|---|---|---|
| VB1 | VBRUN100 | vbrun100.dll | 模組在 RCDATA、程序表頭鏈、符號池 | 517 條精確 | 11 支完成度全 100.0% |
| VB2 | VBRUN200 | vbrun200.dll | seg3 描述子 + seg4 起 code segment；表單 RCDATA `FF CC 2B 00` id3 起成對 | 139 條精確 + 家族分類 | 8 支 69.8–73.4% |
| VB3 | VBRUN300 | vbrun300.dll | 同 VB2 骨架；表單 RCDATA `FF CC 2C 00` id4 起成對（id 跳過 3、id0 幻影項） | 136 條精確 | 8 支 59.8–72.9% |

版本由 NE import 判定，自動找 exe 同目錄對應 runtime 並驗證
常駐名配對（配錯版不使用、報告明示；VB2/VB3 無 runtime 時
token 層未解碼、完成度歸零，不冒充）。CLI 可用
`--vb-version auto/1/2/3`（預設 auto）。非
VBRUN100/200/300 檔案正確拒絕、完成度 0。

## 畫面

解碼器 GUI 總覽（VB1 rodent.exe 完成度 100.0%）：

![GUI 總覽](screenshots/gui-overview.png)

GUI 偽 Basic 分頁：

![GUI 偽 Basic](screenshots/gui-pseudo.png)

GUI 常數表分頁：

![GUI 常數表](screenshots/gui-constants.png)

VB2 樣本（Ball Climber）GUI 解碼：

![GUI VB2](screenshots/gui-vb2.png)

VB3 樣本（SWATM）GUI 解碼：

![GUI VB3](screenshots/gui-vb3.png)

命令列實際解碼 rodent.exe：

![命令列解碼](screenshots/decoder-cli.png)

HTML 改編遊戲《老鼠復仇記》桌機畫面：

![遊戲桌機畫面](screenshots/game-play.png)

HTML 改編遊戲手機豎版：

![遊戲手機豎版](screenshots/game-mobile.png)

## 功能

- NE 執行檔解析、版本偵測（VB1/VB2/VB3）、模組／程序切分、
  token 對齊（VB1/VB2/VB3 樣本失步皆 0）
- 語意命名（精確／家族分開統計）、型別分類、描述子對應、
  呼叫與 Declare 解析
- 偽 Basic 還原：If/ElseIf/Else、Select Case、Do/While、
  GoSub/Return、屬性與方法、圖形 Line/Step 座標等
  （VB2/VB3 做不到的敘述明標 partial，不假裝逐字原始碼）
- 常數表、符號表（VB2/VB3 為表單／控制項名）、完成度量化
  報告（report.txt / report.json / pseudo_basic.txt）
- 繁體中文 GUI（tkinter/ttk，純標準函式庫）：開啟 exe 即判
  版本、自動找對應 runtime、背景解碼、程序樹點選看偽
  Basic、搜尋、匯出報告
- 非支援檔案正確拒絕，不冒充

## 完成度

完成度為七元件加權公式口徑（程序切分 .15／token 對齊 .20／
語意命名 .15／型別 BOS .10／描述子對應 .15／呼叫 Declare
.10／偽 Basic .15），精確／家族語意分開統計，分母定義見
`vb1_decoder/DECODER_README.md`。

### VB1（11 支真樣本，全 100.0%）

**100.0% 指已測 11 支樣本與已定義七元件範圍內**，不宣稱
所有 VB1 程式絕對 100%。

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

### VB2／VB3（各 8 支真樣本，盲測 0% → 第六輪）

盲測為整合前現版解碼器（正確拒絕、完成度全 0.0%）。

| 樣本 | 版 | 盲測 | 第六輪 | 程序 | token | 精確語意 | 家族 | 偽 Basic |
|---|---|---:|---:|---|---:|---:|---:|---|
| Hangem | VB2 | 0.0% | **70.7%** | 28/28 | 5,947 | 95.3% | 251 | 77/1,176 |
| Ball Climber | VB2 | 0.0% | **72.5%** | 10/10 | 1,532 | 85.5% | 178 | 41/210 |
| Four Seasons | VB2 | 0.0% | **71.2%** | 84/84 | 7,334 | 91.2% | 533 | 390/1,188 |
| Double Match | VB2 | 0.0% | **72.5%** | 89/89 | 5,451 | 87.7% | 627 | 225/910 |
| Neural Ned | VB2 | 0.0% | **69.9%** | 73/73 | 9,503 | 96.0% | 355 | 245/1,640 |
| Zanti! | VB2 | 0.0% | **73.4%** | 38/38 | 3,822 | 92.5% | 276 | 149/570 |
| King's Corners | VB2 | 0.0% | **72.1%** | 61/61 | 5,297 | 93.2% | 344 | 294/985 |
| Icicle Solitaire | VB2 | 0.0% | **69.8%** | 27/27 | 1,815 | 88.1% | 212 | 42/270 |
| Cyberspace Crossword | VB3 | 0.0% | **60.6%** | 141/141 | 60,353 | 95.4% | 0 | 761/9,048 |
| Bogle | VB3 | 0.0% | **60.4%** | 62/62 | 12,812 | 94.1% | 0 | 100/1,009 |
| Noisy Video Poker | VB3 | 0.0% | **61.0%** | 63/63 | 7,801 | 92.0% | 0 | 150/1,010 |
| Game of the Amazons | VB3 | 0.0% | **59.8%** | 32/32 | 4,402 | 84.4% | 0 | 95/664 |
| Accordion Solitaire | VB3 | 0.0% | **59.9%** | 29/29 | 1,736 | 82.0% | 0 | 42/245 |
| SWATM | VB3 | 0.0% | **63.8%** | 68/68 | 10,544 | 96.0% | 0 | 419/1,438 |
| WinTriv | VB3 | 0.0% | **72.9%** | 27/27 | 1,240 | 95.5% | 0 | 52/219 |
| BCRYP | VB3 | 0.0% | **64.6%** | 242/242 | 30,967 | 99.2% | 0 | 1,460/4,644 |

合計：VB2 程序 410/410、token 40,701、精確語意 92.50%、
含家族 99.32%、失步 0、表單 44、控制項名 473/684；
VB3 程序 664/664、token 129,855、精確語意 95.46%、
失步 0、表單 44、控制項名 817/838。

## 誠實邊界（VB2/VB3 程序名 0%）

- **程序名／變數名本體不在 exe 內**（seg3 無字串、id2 無
  程序名），**直接還原 VB2 0/410、VB3 0/664（0%）**；
  顯示名為「模組標籤_Proc序號」推定，模組↔表單僅在 code
  segment 數與表單數相等時依順序推定並明標，事件名
  （`_Click` 等）未重建。
- 描述子對應元件 0%（load/store operand 無名可對）；VB3
  呼叫對應 0%（CALL_DESC4 描述子→程序未解，0/10,161）；
  VB2 呼叫推定名對應 442/568。Declare 記錄格式（id2）
  未解，只列 DLL／函數名字串。
- 表單定義屬性／控制項記錄完整格式、id2 全域表欄位、
  模組↔表單對應鍵未解；部分語意標籤為推定，格式報告
  （`vb1_decoder/work_v6/`）逐項標明。
- VB2/VB3 完成度約 60–73% 主要被描述子／呼叫命名
  （權重 .25）與偽 Basic partial 拉低，是誠實口徑，
  不宣稱與 VB1 100.0% 同等還原。
- VB1：DECL Currency/Variant 順序零實例維持推定；約 50
  條 VB 名稱為推測已標明；100.0% 為公式口徑，不冒充
  逐字原始碼還原。

## 用法

需要 Python 3，不依賴任何 pip 套件。

命令列：

```bash
cd vb1_decoder
python3 vb1_decoder.py <VB程式.exe> [--vb-version auto/1/2/3] [--runtime vbrun300.dll] [--out 輸出目錄]
```

繁體中文 GUI：

```bash
cd vb1_decoder
python3 vb1_gui.py [VB程式.exe]
```

範例輸出（老鼠復仇記）見 `vb1_decoder/sample_output/`；
第六輪格式研究證據見 `vb1_decoder/work_v6/`。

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

## 附帶遊戲：《老鼠復仇記》HTML 重製版

`game/` 是用本解碼器重新解碼 rodent.exe、逐式還原規則的
繁體中文 HTML 版（未參照任何現成重製版），index.html +
js/ + css/ + image/，瀏覽器直接玩，手機直橫可操作。
證據逐項見 `docs/證據報告.md`。

## 授權

解碼器與自寫程式碼採 MIT 授權（見 LICENSE）。原版遊戲素材
（精靈圖等）版權屬原權利人，僅供研究與保存，見 NOTICE。
