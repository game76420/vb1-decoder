# VB 解碼器第二十輪研究 D：新盲測一批（34 支全新樣本）

日期：2026-12-29。工作目錄 `work_v20/d_blind/`。樣本與 runtime 只靜態分析、絕不執行；樣本不打包；本地交付、未上傳 GitHub；主程式未修改（修法只在 `patched/` 副本，patch 見下）。

## 結論先行

- 新找 VB1 12 支、VB2 12 支、VB3 10 支，共 34 支，遊戲 13／應用 10／工具 11，全部以 NE import（VBRUN100/200/300）驗證版本，exe SHA-256 不在既有盤點 303 個 hash 中（比只避開正式 92 支語料更嚴）。
- v19 本體盲測：restored 43,587/52,051 = 83.74%，desync 13/4,158 程序，表單預覽九維度等權 proven 48.34%、coverage 99.92%。
- 通用缺口主因不是容器，而是新 VBX 類別屬性文法未登錄（ctCHECK/ctTIPS/SpinButton/MListBox 等）與 VB2/VB3 少數 token operand 長度模擬缺口。
- 副本修法後：desync 13→0，restored 45,942/54,716 = 83.96%（分母因失步段解出而增加，分子 +2,355），九維度等權 proven 48.34→49.32%、coverage 99.92→99.95%，座標 proven 94.37→98.32%。
- patch：`work_v20/d_blind/vb_decoder_v20_blind.patch`（175 行，SHA-256 ff211f4338e7517359bd49da98ad95b7004852807f9a80166c1bce36a3c0700a）；副本在 `work_v20/d_blind/patched/`。主檔 hash 未變：vb1_decoder.py a79af7cd…3774、vb1_gui.py 89a98764…67f3。

## 方法

比照第十六輪盲測：archive.org 真樣本、NE import 驗版本、來源 URL／zip 與 exe bytes+SHA-256 登記 `sources.json`；先以 v19 本體盲測（restored、desync、表單預覽九維度 metric v4，proven/inferred/unresolved 分開，近似不計 proven），再分類通用缺口、只在副本修通用問題並同口徑量化修前修後。既有盤點見 `existing_inventory.json`（303 個 exe/dll/vbx hash、84 個已用 archive ID）。VB1 單一應用項目稀少，部分取自 archive ID `630-windows-3x-games` 內個別遊戲 zip，完整 URL 與內層路徑在 `sources.json`。

## 樣本清單（34 支）

| 樣本 | 版 | 類別 | Archive ID | 主 exe | exe bytes | NE import |
|---|---|---|---|---|---:|---|
| CodeBreaker | VB1 | game | 630-windows-3x-games | CODEBRK.EXE | 246246 | VBRUN100 |
| NCC1701 | VB1 | game | NCC1701_1020 | NCC1701.EXE | 164409 | VBRUN100 |
| Tang | VB1 | game | 630-windows-3x-games | TANG.EXE | 34148 | VBRUN100 |
| FlipOut30 | VB1 | game | 630-windows-3x-games | FLIPOUT.EXE | 110975 | VBRUN100 |
| MissileMaster | VB1 | game | 630-windows-3x-games | MISSILE.EXE | 93351 | VBRUN100 |
| PatienceSolitaire | VB1 | game | 630-windows-3x-games | PATIENCE.EXE | 76414 | VBRUN100 |
| WinWumpus | VB1 | game | 630-windows-3x-games | WUMPUS.EXE | 44194 | VBRUN100 |
| DialWord | VB1 | tool | win31_festival_DIALWORD | DIALWORD.EXE | 67401 | VBRUN100 |
| InContact | VB1 | app | INCT100_ZIP | CONTACT.EXE | 276806 | VBRUN100 |
| DayCross | VB1 | app | DAYCROSS_ZIP | DAYCROSS.EXE | 124197 | VBRUN100 |
| WinEKG | VB1 | tool | WINEKG21_ZIP | WINEKG.EXE | 48833 | VBRUN100 |
| Winvelope41 | VB1 | app | WNVEL41_ZIP | WNVEL41E.EXE | 122806 | VBRUN100 |
| Nails | VB2 | game | win3_nails | NAILS.EXE | 178207 | VBRUN200 |
| Parsec | VB2 | game | win3_parsecnd | PARSEC.EXE | 225449 | VBRUN200 |
| HomersDoe | VB2 | game | win3_homrdoe_ | DOE!.EXE | 9537 | VBRUN200 |
| CatsCount | VB2 | app | win3_catcnt10 | CATCOUNT.EXE | 14123 | VBRUN200 |
| WinFin25 | VB2 | app | win3_winfin25 | WINFIN.EXE | 196261 | VBRUN200 |
| WealthPartner | VB2 | app | win3_wealth11 | WP.EXE | 124575 | VBRUN200 |
| SoundStage | VB2 | app | SNDSTAG1_ZIP | SNDSTGE.EXE | 184642 | VBRUN200 |
| OkFont | VB2 | tool | OKFONT | OKFONTS.EXE | 45121 | VBRUN200 |
| ScrollVB | VB2 | tool | SCROLVB_ZIP | SCROLL-1.EXE | 8546 | VBRUN200 |
| Pcx2Bmp | VB2 | tool | PCX2BMP_ZIP | PCX2BMP.EXE | 28318 | VBRUN200 |
| Cloner | VB2 | tool | CLONER_ZIP | CLONER.EXE | 97598 | VBRUN200 |
| PrintVB | VB2 | tool | PRVB13C_ZIP | PRINTVB.EXE | 76572 | VBRUN200 |
| WordsearchMania | VB3 | game | WSRCH113 | WS.EXE | 265744 | VBRUN300 |
| MegaJatsy | VB3 | game | JATZY | MEGAJAT.EXE | 178970 | VBRUN300 |
| TwoHandedSpades | VB3 | game | HSPAD | 2hspades.exe | 406660 | VBRUN300 |
| Notebook23 | VB3 | app | NOTEBK23_ZIP | NOTEBOOK.EXE | 137528 | VBRUN300 |
| ZipCodeBook | VB3 | app | ZCB32_ZIP | ZCB.EXE | 107343 | VBRUN300 |
| HebrewCalendar | VB3 | app | HBCL75A_ZIP | HEBCALW.EXE | 399798 | VBRUN300 |
| CripForWindows | VB3 | tool | CRIPWIN2_ZIP | CRIPWIN.EXE | 138421 | VBRUN300 |
| CtDiskCopy | VB3 | tool | CTDISK12_ZIP | DISKCOPY.EXE | 36151 | VBRUN300 |
| AsciiConvert | VB3 | tool | ASCIIC13_ZIP | ASCIICON.EXE | 72285 | VBRUN300 |
| VbIconBrowser | VB3 | tool | ICONB220_ZIP | ICONBROW.EXE | 96840 | VBRUN300 |

排除候選（詳見 `sources.json` excluded_candidates）：WinSimon（無 VBRUN，非 VB）、MemoryGame（hash 已下載過）、NorskTranslator／WizFormat／WordGrid／BudgetMaker／WinKillr／PrintersApprentice（主程式壓縮未展開或只有 SETUP/INSTALL）。

## 盲測數字（v19 本體）

| 群組 | 樣本 | 程序 | desync | restored | 九維等權 proven% | coverage% |
|---|---:|---:|---:|---|---:|---:|
| VB1 | 12 | 1334 | 0 | 15827/18514=85.49% | 51.38 | 99.92 |
| VB2 | 12 | 1175 | 3 | 9034/10552=85.61% | 48.06 | 100.00 |
| VB3 | 10 | 1649 | 10 | 18726/22985=81.47% | 45.28 | 99.82 |
| all | 34 | 4158 | 13 | 43587/52051=83.74% | 48.34 | 99.92 |
| game | 13 | 1286 | 1 | 18053/21204=85.14% | 49.75 | 99.93 |
| app | 10 | 2245 | 11 | 18062/22351=80.81% | 47.95 | 99.90 |
| tool | 11 | 627 | 1 | 7472/8496=87.95% | 46.86 | 99.93 |

九維度（分母、proven/inferred/unresolved、proven%）：

### VB1

| 維度 | 分母 | proven | inferred | unresolved | proven% |
|---|---:|---:|---:|---:|---:|
| 座標 | 1455 | 1410 | 43 | 2 | 96.91 |
| 尺寸 | 1455 | 1410 | 43 | 2 | 96.91 |
| Caption | 966 | 963 | 3 | 0 | 99.69 |
| 顏色 | 1554 | 1363 | 189 | 2 | 87.71 |
| 字型 | 1167 | 0 | 1167 | 0 | 0.00 |
| 邊框 | 1267 | 0 | 1265 | 2 | 0.00 |
| Z-order | 1455 | 0 | 1453 | 2 | 0.00 |
| 圖片模式 | 197 | 160 | 37 | 0 | 81.22 |
| 選單呈現 | 202 | 0 | 202 | 0 | 0.00 |

### VB2

| 維度 | 分母 | proven | inferred | unresolved | proven% |
|---|---:|---:|---:|---:|---:|
| 座標 | 2026 | 1990 | 36 | 0 | 98.22 |
| 尺寸 | 2026 | 1990 | 36 | 0 | 98.22 |
| Caption | 1440 | 1193 | 247 | 0 | 82.85 |
| 顏色 | 2127 | 1897 | 230 | 0 | 89.19 |
| 字型 | 1815 | 0 | 1815 | 0 | 0.00 |
| 邊框 | 1897 | 0 | 1897 | 0 | 0.00 |
| Z-order | 2026 | 0 | 2026 | 0 | 0.00 |
| 圖片模式 | 78 | 50 | 28 | 0 | 64.10 |
| 選單呈現 | 122 | 0 | 122 | 0 | 0.00 |

### VB3

| 維度 | 分母 | proven | inferred | unresolved | proven% |
|---|---:|---:|---:|---:|---:|
| 座標 | 1867 | 1647 | 214 | 6 | 88.22 |
| 尺寸 | 1867 | 1647 | 214 | 6 | 88.22 |
| Caption | 1218 | 1017 | 201 | 0 | 83.50 |
| 顏色 | 1975 | 1488 | 481 | 6 | 75.34 |
| 字型 | 1416 | 0 | 1416 | 0 | 0.00 |
| 邊框 | 1749 | 0 | 1743 | 6 | 0.00 |
| Z-order | 1867 | 0 | 1861 | 6 | 0.00 |
| 圖片模式 | 173 | 125 | 48 | 0 | 72.25 |
| 選單呈現 | 159 | 0 | 159 | 0 | 0.00 |

### all

| 維度 | 分母 | proven | inferred | unresolved | proven% |
|---|---:|---:|---:|---:|---:|
| 座標 | 5348 | 5047 | 293 | 8 | 94.37 |
| 尺寸 | 5348 | 5047 | 293 | 8 | 94.37 |
| Caption | 3624 | 3173 | 451 | 0 | 87.56 |
| 顏色 | 5656 | 4748 | 900 | 8 | 83.95 |
| 字型 | 4398 | 0 | 4398 | 0 | 0.00 |
| 邊框 | 4913 | 0 | 4905 | 8 | 0.00 |
| Z-order | 5348 | 0 | 5340 | 8 | 0.00 |
| 圖片模式 | 448 | 335 | 113 | 0 | 74.78 |
| 選單呈現 | 483 | 0 | 483 | 0 | 0.00 |

字型／邊框／Z-order／選單呈現 proven 0% 是既有 metric 設計：字型族替代、邊框語意、記錄序 Z-order、選單呈現皆計 inferred，不計 proven；coverage 接近 100% 表示多數已有推定呈現。

### 逐支數字（盲測）

| 樣本 | 版/類別 | 表單 | 視覺 | 選單 | 圖片 | VBX | 座標% | Caption% | 顏色% | 圖片% | restored | desync/程序 | 完成度% |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| CodeBreaker | VB1/game | 7 | 138 | 13 | 75 | 28 | 96.38 | 100.00 | 73.79 | 93.33 | 1562/1885=82.86% | 0/88 | 97.4 |
| NCC1701 | VB1/game | 15 | 110 | 16 | 3 | 0 | 100.00 | 100.00 | 72.80 | 33.33 | 2397/2674=89.64% | 0/161 | 98.4 |
| Tang | VB1/game | 5 | 81 | 0 | 20 | 0 | 100.00 | 100.00 | 91.86 | 75.00 | 166/205=80.98% | 0/18 | 97.1 |
| FlipOut30 | VB1/game | 6 | 150 | 0 | 1 | 1 | 99.33 | 100.00 | 88.46 | 0.00 | 1469/1701=86.36% | 0/91 | 98.0 |
| MissileMaster | VB1/game | 3 | 65 | 12 | 6 | 34 | 81.54 | 100.00 | 82.35 | 83.33 | 1242/1426=87.10% | 0/82 | 98.1 |
| PatienceSolitaire | VB1/game | 5 | 30 | 13 | 6 | 0 | 100.00 | 100.00 | 88.57 | 83.33 | 194/248=78.23% | 0/34 | 96.7 |
| WinWumpus | VB1/game | 3 | 24 | 0 | 5 | 0 | 100.00 | 100.00 | 81.48 | 20.00 | 334/392=85.20% | 0/34 | 97.8 |
| DialWord | VB1/tool | 7 | 60 | 0 | 12 | 0 | 100.00 | 100.00 | 98.51 | 41.67 | 928/1128=82.27% | 0/52 | 97.3 |
| InContact | VB1/app | 26 | 516 | 65 | 11 | 0 | 94.96 | 99.26 | 92.62 | 72.73 | 4208/5092=82.64% | 0/536 | 97.4 |
| DayCross | VB1/app | 7 | 73 | 31 | 41 | 0 | 100.00 | 100.00 | 92.50 | 92.68 | 911/999=91.19% | 0/81 | 98.6 |
| WinEKG | VB1/tool | 4 | 39 | 9 | 5 | 0 | 100.00 | 100.00 | 95.35 | 60.00 | 451/554=81.41% | 0/36 | 97.2 |
| Winvelope41 | VB1/app | 11 | 169 | 43 | 12 | 68 | 99.41 | 100.00 | 86.67 | 75.00 | 1965/2210=88.91% | 0/121 | 98.3 |
| Nails | VB2/game | 4 | 33 | 8 | 8 | 0 | 100.00 | 90.00 | 97.30 | 87.50 | 302/305=99.02% | 0/17 | 97.8 |
| Parsec | VB2/game | 16 | 383 | 20 | 45 | 89 | 98.43 | 82.12 | 94.49 | 64.44 | 1865/2079=89.71% | 0/95 | 98.1 |
| HomersDoe | VB2/game | 1 | 7 | 0 | 5 | 0 | 100.00 | 100.00 | 87.50 | 80.00 | 0/2=0.00% | 0/2 | 85.0 |
| CatsCount | VB2/app | 2 | 30 | 1 | 4 | 1 | 100.00 | 100.00 | 21.88 | 75.00 | 121/144=84.03% | 0/11 | 97.6 |
| WinFin25 | VB2/app | 22 | 760 | 0 | 1 | 0 | 100.00 | 72.82 | 93.48 | 0.00 | 2998/3506=85.51% | 0/518 | 97.5 |
| WealthPartner | VB2/app | 31 | 349 | 22 | 2 | 166 | 97.99 | 90.44 | 95.26 | 0.00 | 1245/1563=79.65% | 2/208 | 96.6 |
| SoundStage | VB2/app | 8 | 112 | 7 | 4 | 54 | 93.75 | 96.43 | 72.50 | 100.00 | 113/125=90.40% | 0/48 | 98.5 |
| OkFont | VB2/tool | 2 | 73 | 15 | 2 | 0 | 100.00 | 80.00 | 80.00 | 50.00 | 365/375=97.33% | 0/61 | 99.6 |
| ScrollVB | VB2/tool | 1 | 10 | 0 | 1 | 0 | 100.00 | 100.00 | 63.64 | 0.00 | 52/58=89.66% | 0/6 | 98.4 |
| Pcx2Bmp | VB2/tool | 2 | 79 | 16 | 1 | 0 | 98.73 | 84.75 | 85.19 | 0.00 | 314/316=99.37% | 0/62 | 99.9 |
| Cloner | VB2/tool | 3 | 34 | 11 | 2 | 1 | 100.00 | 95.83 | 56.76 | 50.00 | 823/959=85.82% | 0/84 | 97.1 |
| PrintVB | VB2/tool | 9 | 156 | 22 | 3 | 12 | 90.38 | 95.51 | 80.61 | 33.33 | 836/1120=74.64% | 1/63 | 95.0 |
| WordsearchMania | VB3/game | 24 | 230 | 36 | 19 | 89 | 90.87 | 65.48 | 84.65 | 84.21 | 2694/3351=80.39% | 1/274 | 96.0 |
| MegaJatsy | VB3/game | 5 | 195 | 11 | 19 | 70 | 99.49 | 94.05 | 97.50 | 89.47 | 1012/1243=81.42% | 0/138 | 97.2 |
| TwoHandedSpades | VB3/game | 9 | 244 | 38 | 8 | 0 | 97.54 | 80.75 | 83.40 | 75.00 | 4816/5693=84.60% | 0/252 | 96.8 |
| Notebook23 | VB3/app | 11 | 148 | 57 | 35 | 11 | 93.24 | 87.14 | 54.72 | 77.14 | 1588/1847=85.98% | 1/153 | 97.2 |
| ZipCodeBook | VB3/app | 6 | 81 | 0 | 23 | 0 | 95.06 | 80.43 | 62.07 | 91.30 | 1107/1377=80.39% | 0/54 | 96.6 |
| HebrewCalendar | VB3/app | 27 | 678 | 11 | 17 | 345 | 74.93 | 80.74 | 69.93 | 35.29 | 3806/5488=69.35% | 8/515 | 92.1 |
| CripForWindows | VB3/tool | 3 | 59 | 0 | 19 | 2 | 100.00 | 87.50 | 50.00 | 94.74 | 245/269=91.08% | 0/25 | 98.4 |
| CtDiskCopy | VB3/tool | 3 | 59 | 6 | 3 | 2 | 86.44 | 97.30 | 67.74 | 33.33 | 732/843=86.83% | 0/32 | 97.8 |
| AsciiConvert | VB3/tool | 3 | 9 | 0 | 1 | 1 | 100.00 | 100.00 | 66.67 | 0.00 | 1414/1456=97.12% | 0/95 | 99.5 |
| VbIconBrowser | VB3/tool | 17 | 164 | 0 | 29 | 0 | 100.00 | 99.19 | 83.98 | 44.83 | 1312/1418=92.52% | 0/111 | 98.7 |

HomersDoe restored 0/2 不是解碼 bug：只有 2 個空／註解程序，完成度 85.0 為小樣本組成效應。HebrewCalendar 一支占 VB3 多數缺口（ctCHECK 68、ctTIPS 46、SpinButton 24、desync 8），屬組成集中，但暴露的文法／token 缺口皆為通用型。

## 缺口分類

1. **新 VBX 屬性文法未登錄（最大宗）**：parse_error 共 306 例。ctCHECK prop1 60＋prop2 8、ctTIPS prop4 46、SpinButton prop1 20＋prop2 18、MMControl prop0 11、SSRibbon prop66 12、MListBox prop25 5、BL3DPush prop2 4 等。幾何因此多計 inferred，少數 unresolved（全批僅 8 例：MListBox 3、BLCtl3D 2、CommDlg/StatusBar/vsViewPort 各 1）。
2. **標準類別屬性缺口**：TextBox prop21 21（InContact）、ComboBox prop30 7、OptionButton prop25 8、Label prop22 3、VScrollBar prop18 5、DirListBox prop25 4、TextBox prop41 3。
3. **同 class/pid 版本或廠商變體衝突**：MMControl prop1 在 VB1 MissileMaster 為 u8 鏈、表內為 u16；CommonDialog prop5/8 在 SoundStage 為 str 鏈、表內為 u8 鏈。型別表目前只有 class 維度，硬改會傷既有語料，未採，待版本感知型別表。
4. **顏色推定**：inferred 900 例中近似硬編碼配色 535、預設繪製推定 346；CatsCount 顏色 proven 僅 21.88%（24 例落近似配色）。
5. **圖片模式推定**：inferred 113 例中表單圖示 fit 假設 104 例；圖片解碼本身 447/448 proven。SSRibbon prop66 疑第二張 pic 長度對齊差，未解。
6. **Caption 推定**：預設名 seq 缺席 296 例、VBX prop11/15 缺席空 146 例；本批未出現新的 caption 槽型別。
7. **token operand 長度／desync**：VB3 HebrewCalendar 8、WordsearchMania 1、Notebook23 1；VB2 WealthPartner 2、PrintVB 1；VB1 0。根因見修法。
8. **偽 Basic 長尾**：partial 主因 unknown/未解 620 行、堆疊殘留、DISPATCH_20_GUESS、FILE_PRINT_SETUP_GUESS、TABLE_DISPATCH_GUESS 等Tier B；本輪未動，避免灌分。

## 修法（只在副本）

屬性文法（`_fp_*` 共用段，decoder/gui 同步插入相同文字；證據：對齊求解唯一最佳且全走完，或整鏈走到 ff 尾段的位元組判讀，見 `solve_props_v20.py`／`proposed_props.json`／`dump_blocked.py`）：

- 標準類別：ComboBox30=str、Label22=str、TextBox21=str、TextBox34=u8、OptionButton25=u8、VScrollBar18=u8（鏡像 HScrollBar）。
- 新 VBX：ctCHECK（幾何4、顏色2/3/30、字型17、caption24、help 字串12 等）、ctTIPS（幾何4、字型6、顏色12 等）、SpinButton（幾何2、字串12 等）、MListBox（幾何16、顏色11/64/70/71 等）、BL3DPush（幾何2、caption12）、BLFormEx／BLCtl3D（幾何2）、Grid3=color、MMControl 16/18/20–25/27/29/35=u8、17=u16、39/40=str。
- caption 槽新增 ctCHECK=24、BL3DPush=12。語意未定名者只定寬度。
- 未採求解器的過擬合候選：SpinButton font/str 鏈、CommonDialog79/BLCtl3D2 geom16、Grid3 同寬 color/i32 邊際不足等，改以位元組判讀定案；單例（Editor/MsgHook/DBTTip/vsViewPort/vsPrinter/Ctl3D 等）不採。

token operand override（只在 decoder）：

- VB3 0x686D/0x6877/0x6895=4、0x6926/0x692D=2：ARG_FRAME_B 家族變體（handler mov dx,imm/mov cx,n/jmp 共通段，同已證 0x6845 型態）；HebrewCalendar desync 8→0。未觀察的家族成員 0x6881/0x688B 未加入。
- VB3 0x1CBE=4、0x1AA6=4：handler 尾 `mov si,es:[si]` 消費分支目標字，模擬器未計；WordsearchMania/Notebook23 desync 1→0。0x1AA6 長度 2/4 皆重同步，採分支目標判讀 4，明標未證。
- VB2 0x28E3=2：3 例 operand 恆 0x4000；WealthPartner/PrintVB desync 3→0。語意未解，不命名。
- 上述 VB3 語意身分標 GUESS Tier B，不計 restored，避免灌分。

## 修前修後量化（同 34 支、同 metric v4）

| 群組 | desync | restored 修前 | restored 修後 | 等權 proven% | coverage% |
|---|---:|---|---|---|---|
| VB1 | 0→0 | 15827/18514=85.49% | 15827/18514=85.49% | 51.38→51.95 | 99.92→99.92 |
| VB2 | 3→0 | 9034/10552=85.61% | 9566/11200=85.41% | 48.06→48.30 | 100.00→100.00 |
| VB3 | 10→0 | 18726/22985=81.47% | 20549/25002=82.19% | 45.28→47.40 | 99.82→99.91 |
| all | 13→0 | 43587/52051=83.74% | 45942/54716=83.96% | 48.34→49.32 | 99.92→99.95 |

restored 分母增加是失步段解出的誠實結果：VB2 百分比 85.61→85.41 但分子 +532、desync 歸零；全批分子 +2,355、分母 +2,665。

九維度變化（全批）：座標／尺寸 proven 5,047→5,258（94.37→98.32%，unresolved 8→5）、Caption 3,173→3,180（87.56→87.75%）、顏色 4,748→4,791（83.95→84.71%）、邊框／Z-order unresolved 8→5；字型、圖片模式、選單呈現不變。VB3 座標 88.22→97.11% 為最大改善（ctCHECK/ctTIPS/SpinButton/MListBox 幾何錨定）。parse_error 306→94 例（`probe_defects.json`→`probe_defects_after.json`）。

受影響樣本（code 層）：HebrewCalendar desync 8→0、restored 3,806/5,488=69.35%→5,592/7,468=74.88%、完成度 92.1→95.7；PrintVB 1→0、836/1,120→1,276/1,646、95.0→96.6；WealthPartner 2→0、1,245/1,563→1,337/1,685、96.6→96.8；WordsearchMania 1→0、2,694/3,351→2,721/3,374、96.0→96.6；Notebook23 1→0、1,588/1,847→1,598/1,861、97.2→97.4。

回歸 sanity：patched 副本跑既有語料每版 3 支（rodent/FONTER/VBDIAL、HANGEM/DBLMATCH/KINGCORN、3DXWD/SWATM/BCRYP，`regression_patched.py`），版本判定、desync 0、完成度下限、form_preview_data 皆 PASS，`_fp_*` 新增區塊兩檔同步。未跑完整 92 支回歸，整合前建議補跑。

## 未解／未採

- MMControl prop1、CommonDialog prop5/8 版本／廠商變體衝突，需版本感知型別表；MissileMaster 11 例、SoundStage CommonDialog 仍 parse_error。
- SSRibbon prop66（12 例）第二張 pic 對齊、ComboBox str-overrun 4／prop116 4、DirListBox prop25 4、MListBox prop54 4（修後新暴露）、Grid prop5/0/41（修後新暴露）等未解。
- 0x28E3 語意、0x1AA6 operand 2 vs 4、ARG_FRAME 家族身分皆未定案，已明標 GUESS／不命名。
- 單例 VBX（Editor、MsgHook、DBTTip、vsViewPort、vsPrinter、Ctl3D、CommDlg、PicBtn、StatusBar 等）依慣例不以單例入表。
- 字型族替代、邊框語意、Z-order、選單呈現、表單圖示 fit、預設 caption 等 inferred 層未動。

## 產出檔案

- `sources.json`：34 支來源 URL、zip/exe bytes+SHA-256、NE import、排除候選。
- `quantify.json`／`quantify_after.json`／`compare_quantify.json`：修前修後量化。
- `probe_defects.json`／`probe_defects_after.json`：缺口探針。
- `solve_props_v20.py`／`proposed_props.json`／`dump_blocked.py`：屬性求解與位元組判讀。
- `apply_patch_v20.py`、`patched/vb1_decoder.py`、`patched/vb1_gui.py`：副本與套用腳本。
- `vb_decoder_v20_blind.patch`：對主檔的 patch（未套用主檔）。
- `regression_patched.py`／`regression_patched.json`：回歸 sanity。
- 樣本在 `samples/`，只供本地盲測，不打包、不上傳。
