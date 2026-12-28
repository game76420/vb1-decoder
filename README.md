# VB1/VB2/VB3 萬用解碼器（Visual Basic 1.0/2.0/3.0 p-code 反編譯器）

純 Python 標準函式庫寫成的 Visual Basic 1.0/2.0/3.0
（VBRUN100/200/300）p-code 靜態解碼器／反編譯器，附繁體中文
GUI。把 1990 年代 Win3.1 時代的 VB 程式解回可讀的偽 Basic、
常數表、符號表與完成度報告。第六輪新增 VB2/VB3 支援，
第七輪修正描述子身分/真呼叫口徑與事件命名，第八輪
（2026-12-28）專攻偽 Basic 還原率（VB2 70.8%→75.9%、
VB3 77.7%→84.5%），VB1 11 支樣本回歸維持全 100.0%。

**展示頁**：https://game76420.github.io/vb1-decoder/
**下載第七輪**：[vb1-decoder-v7.zip](vb1-decoder-v7.zip)
（1,757,812 B，SHA-256
`cc6e1b99f0fff3fabeb32d4a5c6e45bca28d931a997aaeb3e34e8bfca69aaa50`）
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
| VB2 | VBRUN200 | vbrun200.dll | seg3 描述子 + seg4 起 code segment；表單 RCDATA `FF CC 2B 00` id3 起成對 | 139 條精確 + 家族分類 | 8 支 90.1–98.0%（第八輪） |
| VB3 | VBRUN300 | vbrun300.dll | 同 VB2 骨架；表單 RCDATA `FF CC 2C 00` id4 起成對（id 跳過 3、id0 幻影項） | 137 條精確 | 8 支 86.9–99.5%（第八輪） |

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

VB2 樣本（Hangem）偽 Basic 分頁（第八輪）：

![GUI VB2](screenshots/gui-vb2-v8.png)

VB3 樣本（BCRYP）偽 Basic 分頁（第八輪）：

![GUI VB3](screenshots/gui-vb3-v8.png)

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

### VB2／VB3（各 8 支真樣本，第七輪 → 第八輪）

第八輪專攻偽 Basic：runtime dispatch id 系統定案（&/Chr$/Mid$）、Variant 運算子表、參照載入族、For Integer、Single 運算/比較，並修 BOOL_CMP 方向與 SET_PROP operand 丟棄真 bug。描述子分母因新 LOAD/STORE 標籤擴大一處。程序名直接還原仍 0%。詳見 `vb1_decoder/DECODER_README.md` 第八輪。

| 樣本 | 版 | 第七輪 | 第八輪 | 偽 Basic 第七輪 | 偽 Basic 第八輪 |
|---|---|---:|---:|---|---|
| Hangem | VB2 | 97.1% | **98.0%** | 968/1,176 | 1,043/1,176 |
| Ball Climber | VB2 | 92.0% | **92.4%** | 104/210 | 109/210 |
| Four Seasons | VB2 | 90.4% | **91.3%** | 766/1,188 | 840/1,188 |
| Double Match | VB2 | 91.6% | **92.9%** | 498/910 | 571/910 |
| Neural Ned | VB2 | 94.7% | **95.1%** | 1,326/1,640 | 1,367/1,640 |
| Zanti! | VB2 | 95.3% | **96.3%** | 412/570 | 447/570 |
| King's Corners | VB2 | 93.5% | **94.2%** | 722/985 | 764/985 |
| Icicle Solitaire | VB2 | 89.2% | **90.1%** | 121/270 | 137/270 |
| Cyberspace Crossword | VB3 | 95.8% | **97.1%** | 7,170/9,125 | 7,793/9,125 |
| Bogle | VB3 | 90.4% | **94.0%** | 441/1,025 | 679/1,025 |
| Noisy Video Poker | VB3 | 88.3% | **90.2%** | 563/1,043 | 675/1,043 |
| Game of the Amazons | VB3 | 90.9% | **92.2%** | 375/681 | 420/681 |
| Accordion Solitaire | VB3 | 82.0% | **86.9%** | 78/257 | 137/257 |
| SWATM | VB3 | 93.3% | **93.5%** | 1,085/1,443 | 1,104/1,443 |
| WinTriv | VB3 | 96.3% | **96.7%** | 182/228 | 187/228 |
| BCRYP | VB3 | 98.9% | **99.5%** | 4,905/5,249 | 5,108/5,249 |

合計 restored：VB2 4,917/6,949（70.8%）→ 5,278/6,949（75.9%）；VB3 14,799/19,051（77.7%）→ 16,103/19,051（84.5%）。含盲測 20 支 VB2 76.0%、VB3 84.3%，失步全 0。

## 誠實邊界（VB2/VB3 程序名 0%）

- **程序名／變數名本體不在 exe 內**（seg3 無字串、id2 無
  程序名），**直接還原 VB2 0/410、VB3 0/664（0%）**。
  事件處理器 209/382 筆以「控制項真名_事件推定名」命名
  （事件參照證實、事件名推定），其餘模組+序號推定明標；
  模組↔表單由事件參照投票證實，無票模組標全域/BAS 推定。
- 描述子元件計**身分對應**（34,958/35,093），**真名對應
  另報** 163/35,093；身分名不是原變數名。真呼叫 VB2
  442/568、VB3 1,082/1,211（間接 slot 未對應）；第六輪
  VB3 呼叫分母誤把陣列存取當呼叫，第七輪已修正。
- Declare 池格式定案、外部描述子數量逐支相等；逐參數
  型別/Alias、描述子→函式名（link=0 者）未驗證。
- 屬性 ID→屬性名、heap 物件→控制項真名（VB3）、選單
  控制項名、表單本體事件參照未解；偽 Basic restored 為
  堆疊平衡+handler 角色口徑，Variant 運算子等 placeholder
  明標，不宣稱逐字原始碼還原。
- VB1：DECL Currency/Variant 順序零實例維持推定；約 50
  條 VB 名稱為推測已標明；100.0% 為公式口徑。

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
格式研究證據見 `vb1_decoder/work_v6/` 與 `vb1_decoder/work_v7/`。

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
