# VB 解碼器第七輪 B 線：VB2/VB3 呼叫對應與 Declare 記錄

研究範圍：16 支樣本（VB2 8 支、VB3 8 支，`work_v6/samples/`）與
`VBRUN200.DLL` / `VBRUN300.DLL` interpreter segment 靜態反組譯。
只研究、不改解碼器本體；樣本與 runtime 只靜態分析，絕不執行。
原型 `proto.py`（唯讀 import `vb1_decoder.py`），輸出 `output.txt` / `output.json`。

## 結論先行

1. **第六輪 VB3 分母 10,161 是誤分類**：CALL_DESC4 家族
   `{00CC,006A,0609,050F,0481,024A,0425,007E}` 不是程序呼叫，
   是**陣列元素存取**（handler 證據見 §2）。operand0 恆為 1 或 2
   （維度數），operand1 是陣列描述子/資料偏移，本來就不該對到
   seg3 程序描述子，0/10,161 不是「對應失敗」而是「問錯問題」。
2. **真呼叫家族 VB2/VB3 同構**：VB2 `{55F6 直A, 55F9 直B, 55C0 間接}`、
   VB3 `{62DD 直A, 62E0 直B, 62A7 間接}`，operand 皆 4 bytes
   `[operand0][operand1]`。直呼叫 operand1 = seg3 描述子位址；
   間接 operand1 = 模組資料區 slot 偏移，執行期才填入描述子位址。
3. **VB2 剩餘 126/568 恰好全是間接呼叫 55C0**（126 次），直呼叫
   442 次全數對到程序描述子（442/442），不是直呼叫解析失敗。
4. **VB3 真呼叫共 1,211 次**（直 1,082 + 間接 129）。直呼叫目標
   919 程序描述子 + 163 外部（Declare）描述子 + 0 其他，
   描述子對應 1,082/1,082 = 100%。前提是修正 VB3 程序記錄起點：
   第六輪表起點比真 56-byte 記錄起點晚 36 bytes（§3）。
5. **Declare 記錄已定案大半**：seg3 外部描述子數與 RCDATA id2 字串池
   函式數在 16 支樣本逐支相等（VB2 27=27、VB3 37=37，含零 Declare
   樣本）。池格式 `[len u8][name][link u16][00]`；link 非零者
   17 筆全數等於對應外部描述子的 w23。未解：slot→描述子對應、
   逐參數型別、Alias 欄位（§5、§6）。
6. 建議第七輪修正第六元件口徑：分母改真呼叫家族、分子計直呼叫
   描述子對應（程序+外部）、間接計未對應。VB2 442/568 = 77.8%
   （數字不變、意義不同），VB3 1,082/1,211 = 89.3%
   （取代 0/10,161）。陣列家族另列元件，不混入呼叫。

## 1. 舊口徑重現（proto 驗證）

proto 以第六輪 desc_off 集合重算，精確重現 README 第六元件數字：

| 版本 | 舊分母 | 舊分子 | 備註 |
|---|---|---|---|
| VB2 | 568 | 442 | 442 = 直呼叫全數；126 = 間接全數 |
| VB3 | 10,161 | 0 | 分母為陣列存取，見 §2 |

VB3 陣列家族逐 token 次數（8 支合計）：00CC=4,459、006A=3,199、
0609=801、050F=591、0481=349、024A=343、0425=300、007E=119，
合計 10,161；另同家族 00E0=42 次不在第六輪集合內，合計 10,203。
operand0 分佈：1 出現 5,374 次、2 出現 4,829 次，無其他值——
與「維度數」一致，與「引數個數」不一致（真呼叫 operand0 可達 9–20）。

## 2. Runtime handler 證據

Token 值即 interpreter segment 內 handler 偏移。以下 offset 皆該 segment 內偏移。

### 2.1 陣列家族（VB3，VBRUN300 interpreter）

- `006A`（load）：`lodsw→CX`（operand0）、`lodsw→BX`（operand1）、
  `mov bx,[bx]`、DS 取 `ss:0x1CFA`、`lea bx,[bx+6]`、`call 0x0B57`
  （以 CX 維度數與堆疊索引算元素位址）、`push [bx]`、NEXT。
- `00CC`（store）：同定址，最後 `pop [bx]`。`00E0` 同 store 路徑。
- `007E`：不先 `[bx]` 解參照的直接描述子 load 變體。
- `024A`：同定址後 `fstps [bx]`，Single 元素 store。
- `0425`：算址後 `push dx; push bx`，far pointer（字串/Variant 類）load。
- `0481`：push dx:bx 後 `call 0x7958`；`050F`：push dx:bx、`push [bx-2]`
  後 `call 0x793F`；兩者確切型別未定案，列未解。
- `0609`：算址後取型別 word、`shl di,1`、跳表 `cs:0x2AFF[di]`，
  Variant 元素 load 分派。

上下文亦吻合陣列初始化/存取：BCRYP `0609 [1,530]` 出現 800 次；
Crossword `00CC [1,46/52/58/64/70…]`、`006A [2,140/146/152…]`
operand1 呈步距 6 序列。

### 2.2 真呼叫家族（VB2/VB3 同構）

VB2 入口 55C0/55F6/55F9、共用本體 55FD；VB3 入口 62A7/62DD/62E0、
共用本體 62E4。兩版指令序列除位址常數外相同：

- 直A（55F6/62DD）：`mov ax,0x0023` 後落入直B 入口。
- 直B（55F9/62E0）：`inc si; inc si`（跳過 operand0）、
  `lodsw`（operand1→AX 描述子位址）。
  A/B 執行路徑相同（AX 標記被 lodsw 覆寫），差別應在描述子種類/
  載入器 metadata，**推定**，未證實。
- 間接（55C0/62A7）：`inc si; inc si; lodsw→BX`（operand1=slot）、
  `mov ax,[bx]`（DS:slot 內容才是描述子位址）、跳共用本體。
  這證明間接 operand1 不是描述子位址，靜態對不到 seg3 是必然。
- operand 長度：三者皆消費 4 bytes，與解碼器 operand 切分一致。
- operand0：handler 跳過不讀（引數框已在堆疊）。**推定為引數個數**：
  直呼叫程序目標的記錄 w7 高 byte = 2×operand0 者
  VB2 430/442（97.3%）、VB3 906/919（98.6%）；間接呼叫上下文亦吻合
  已知 Declare 引數數（King slot336 operand0=9 對 BitBlt、
  slot554 operand0=4 對 mciSendString、SWATM slot108 operand0=6
  對 GetPrivateProfileString）。

### 2.3 共用本體：描述子分派

- 描述子位址 AX→BX；`BX & 6` 選 segment（表 `ss:0x1CEC` VB2 /
  `ss:0x1CCC` VB3），描述子偏移 = `addr & 0xFFF8`。
- 測描述子 byte `+0x0E & 0x20`：
  - **置位 = p-code 程序**：push 描述子 `+0x10`；CX = `+0x0A + +0x06`
    以 ES:CX push；SI = `+0x18`（w12，code 入口偏移）；
    框大小 CX = `+0x00 + +0x02 + +0x08 - 22`；清框、還原 code
    segment、於 SI NEXT。VB2 本體 560D–56BC、VB3 62F4 起同構。
  - **清零 = 外部/Declare**（VB2 5701、VB3 63E8）：描述子 `+0x02`
    為 0 時 far-call 佔位 `lcall 0xFFFF:0x004A`（未解析 import 處理，
    推定）；call 解析 helper（VB2 `0x709B`、VB3 `0x8143`）；
    byte `+0x0C == 1` 時直接 `lcall *ES:[BX]`；否則
    DL = byte `+0x0D & 7`（回傳型別碼）依型別備回傳槽後 far call。

## 3. 描述子記錄格式（56 bytes，VB2/VB3 統一）

VB3 第六輪表起點（reloc 錨定）比真記錄起點晚 36 bytes：直呼叫
operand1 = 第六輪 desc_off − 36。例 Game of the Amazons 表起點 300、
真首筆 264，264 處 words 含 w11=0x0109=265=self+1、w12=0（code 起始）、
w20=0x0FFE。修正後 VB3 欄位與 VB2 統一，第六輪 VB3 欄位表為旋轉錯位。

程序記錄全掃描判準（proto）：w11=self+1、w7 低 byte=0x34、
w20=0x0FFD（VB2）/0x0FFE（VB3）。掃描數 VB2 410、VB3 664，
與程序切分數逐支相等（16/16）。

| 欄位 | 程序記錄 | 外部（Declare）記錄 | 證據/備註 |
|---|---|---|---|
| w0 +0x00 | 框大小成分 | 多為 22 或雜值 | 本體框公式 |
| w1 +0x02 | 框/segment 成分 | 0（未解析） | 外部路徑判 0 |
| w2 | 符號 id（遞增） | 符號 id（遞增） | 記錄序依 w2，非 code 序 |
| w3 +0x06、w5 +0x0A | 和以 ES:CX push | 0 | 確切語意未解 |
| w4 +0x08 | 框大小成分（常 0/8） | 0 | 本體框公式 |
| w6 +0x0C | 低 byte 多 1（亦有 0x102/0x602/0x801 等） | 低 byte 1 或 2；高 byte = 回傳型別碼 | 外部路徑讀 +0x0C/+0x0D |
| w7 +0x0E | 低 0x34；高 ≈ 2×引數數 | 低 0x0C；高恆 0 | +0x0E bit5 分派 |
| w8 +0x10 | push（多 0） | 0 | 本體 |
| w9 +0x12 | heap/描述子偏移類 | 0xFFFF | 語意未解 |
| w10 +0x14 | 模組基底類 | = w11（模組基底） | 同模組記錄共用 w10 |
| w11 +0x16 | self+1 | = w10 | 掃描判準 |
| w12 +0x18 | code 入口偏移 | 遞增偏移（語意未解） | 本體 SI=w12 |
| w13 | 下一記錄鏈（常 +56） | 下一記錄鏈 | Crossword 實測 |
| w18 +0x24 | 下一程序 code 偏移 | 0 | 與程序切分 end 吻合 |
| w20 +0x28 | 0x0FFD/0x0FFE | 多 0x005A（亦有其他） | 掃描判準 |
| w23 | — | = id2 池 link（非零時） | §5 |
| w25 | 陳述/行數類 | 0 | 推定 |
| w26 | code 偏移重複（多數） | 0 | |
| w27 +0x36 | 0 | 0x0100 | 掃描判準 |

跨模組直呼叫不需額外機制：operand1 本身即 seg3 全域描述子位址，
w12 給目標模組內 code 偏移。VB2 直呼叫程序目標同模組 256、
跨模組 186；VB3 同模組 764、跨模組 155（同/跨判定依模組記錄集合，
VB3 以表起點−36 起算程序數筆，**推定**；Crossword seg5+6、seg7+8+9
共用 w10 群組，記錄 w12/w18 仍可唯一對到程序）。

## 4. 呼叫對應量化（16 支）

### VB2（直A=55F6、直B=55F9、間接=55C0）

| 樣本 | 程序 | 直A | 直B | 程序同 | 程序跨 | 外部 | 其他 | 間接 | ext記錄 | Declare函式 |
|---|---|---|---|---|---|---|---|---|---|---|
| hangem | 28 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ball-climber | 10 | 0 | 10 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| four-seasons | 84 | 1 | 129 | 64 | 66 | 0 | 0 | 67 | 9 | 9 |
| double-match | 89 | 129 | 0 | 71 | 58 | 0 | 0 | 15 | 0 | 0 |
| neural-ned | 73 | 46 | 0 | 16 | 30 | 0 | 0 | 14 | 4 | 4 |
| zanti | 38 | 0 | 23 | 4 | 19 | 0 | 0 | 0 | 0 | 0 |
| kings-corners | 61 | 86 | 0 | 79 | 7 | 0 | 0 | 24 | 11 | 11 |
| icicle-solitaire | 27 | 6 | 12 | 12 | 6 | 0 | 0 | 6 | 3 | 3 |
| **合計** | **410** | **268** | **174** | **256** | **186** | **0** | **0** | **126** | **27** | **27** |

VB2 直呼叫全對程序描述子，Declare 全走間接（外部直呼叫 0 次）。
間接 126 次、相異（segment,slot）42 個：Four Seasons 67、
King's Corners 24、Double Match 15、Neural Ned 14、Icicle 6。
注意 Double Match 無 Declare 池、無外部記錄卻有間接 15 次，
證明間接不只 Declare（可能含跨模組 public 程序或 VBX/控制項方法，
未解）。

### VB3（直A=62DD、直B=62E0、間接=62A7）

| 樣本 | 程序 | 直A | 直B | 程序同 | 程序跨 | 外部 | 其他 | 間接 | ext記錄 | Declare函式 |
|---|---|---|---|---|---|---|---|---|---|---|
| cyberspace-crossword | 141 | 184 | 0 | 61 | 123 | 0 | 0 | 5 | 1 | 1 |
| bogle | 62 | 18 | 0 | 18 | 0 | 0 | 0 | 0 | 4 | 4 |
| noisy-video-poker | 63 | 121 | 0 | 29 | 10 | 82 | 0 | 69 | 17 | 17 |
| game-of-the-amazons | 32 | 33 | 0 | 33 | 0 | 0 | 0 | 0 | 1 | 1 |
| accordion-solitaire | 29 | 31 | 0 | 5 | 21 | 5 | 0 | 29 | 11 | 11 |
| swatm | 68 | 76 | 5 | 5 | 0 | 76 | 0 | 26 | 3 | 3 |
| wintriv | 27 | 9 | 0 | 9 | 0 | 0 | 0 | 0 | 0 | 0 |
| bcryp | 242 | 0 | 605 | 604 | 1 | 0 | 0 | 0 | 0 | 0 |
| **合計** | **664** | **472** | **610** | **764** | **155** | **163** | **0** | **129** | **37** | **37** |

VB3 直呼叫 1,082 = 程序 919（84.9%）+ 外部 163（15.1%）+ 其他 0。
外部直呼叫集中三支：Noisy 82（目標描述子 256×1、312×3、368×2、
424×34、480×32、816×10）、SWATM 76（全目標 200）、Accordion 5
（目標 320）。間接 129 次、相異 slot 31 個。
Crossword 先前「其他 1」目標 8416 經查為 seg11 第 5 筆程序記錄
（w12=1066、w18=1266），第六輪表掃描漏收，修正後其他=0。

兩版合計真呼叫 1,779（直 1,524 全對描述子、間接 255 未對應）。

## 5. Declare 記錄格式

### 5.1 RCDATA id2 字串池（已定案）

記錄格式 `[len u8][name bytes][link u16][00]` 串列；DLL 名以 `.`
結尾（如 `GDI.`、`Kernel.`、`MMSYSTEM.`）或含 `.DLL`
（如 `VBCards.DLL`、`qcard.dll`、`NEDCALC.DLL`），其後函式名歸屬
該 DLL 直到下一個 DLL。池尾最後一筆 link=0x48（哨兵，觀測值；
第六輪字串掃描把 0x48='H' 誤併入名尾，如 `FillRectH`，實為
`FillRect` + link 0x0048）。

例 Icicle id2 池起點 283：`GDI.`/`CreateSolidBrush`/`DeleteObject`/
`User.`/`FillRect`(link 0x48)。Four Seasons 池起點 1243：
`User.`/`WinHelp`、`Kernel.`(link 172)/`GetPrivateProfileInt`(189)/
`GetPrivateProfileString`/`GetProfileInt`/`GetProfileString`(231)/
`GetSystemDirectory`/`GetWindowsDirectory`(283)/
`WritePrivateProfileString`/`WriteProfileString`(0x48)。
Accordion 池起點 415、Noisy 355、King 573、Crossword 911、
Bogle 715、Amazons 571、SWATM 1025、Neural Ned 2983。
無池樣本（Hangem、Ball Climber、Double Match、Zanti、WinTriv、BCRYP）
外部記錄亦為 0，逐支一致。

### 5.2 seg3 外部描述子（已定案判準）

掃描判準：w7 低 byte=0x0C、w27=0x0100、w11=w10、
w6 ∈ {1, 0x102, 0x202, 0x402, 0x602, 0x702, 0x801}。
數量與池函式數逐支相等（16/16，VB2 27、VB3 37）。
記錄間距多 56 bytes；w2 符號 id 遞增；w10=w11 為宣告模組基底；
w12 遞增偏移語意未解；w20 多 0x005A、少數其他值（如 Noisy
0x011F/0x013C/0x0157、Accordion 0x0090/0x00FD），語意未解。

w6 編碼（handler 證據 + 觀測）：低 byte 1 = 直接 far call 不備
回傳槽（Sub 或回傳忽略）；低 byte 2 = 依高 byte 回傳型別碼備槽。
型別碼**推定** 1=Integer、2=Long：King 唯一 w6=0x202 記錄對應
GetVersion（Long 回傳）一類、Noisy 兩筆 0x202 對 GetFreeSpace/
GetVersion（皆 Long）；其餘多 0x102。VB2 外部記錄 w6 幾乎全
0x102（27 筆中 26 筆），VB3 有 w6=1 者 8 筆（Noisy 6、Accordion 1、
SWATM 1），且 VB3 外部直呼叫目標多為 w6=1 記錄（Noisy 424/480/816、
SWATM 200、Accordion 320 皆 w6=1）——直/間接選擇與 w6 低 byte
相關，機制**推定**未證實。

### 5.3 池 link ↔ 外部描述子 w23

池 link 非零（排除 0 與哨兵 0x48）共 17 筆（VB2 7、VB3 10），
全數等於同樣本某外部描述子的 w23（17/17）。例 Four Seasons
Kernel. link172、GetPrivateProfileInt link189、GetProfileString
link231、GetWindowsDirectory link283，分別等於外部記錄
2056/2112/2392/2168 的 w23。link/w23 的確切語意（符號表偏移/
雜湊鏈）未解，但已證兩處是同一識別值，可作池記錄↔描述子對應鍵
（僅覆蓋 link 非零的 17/64 筆；其餘 link=0 需靠順序/w2 對應，
未驗證）。

### 5.4 呼叫 Declare 的 token 如何對應記錄

- **直呼叫**（僅 VB3 觀測到，163 次）：operand1 即外部描述子位址，
  對應到記錄本身 100%；但描述子→DLL/函式名對應尚未逐筆驗證
  （候選鍵：w23=link、w2 順序、w12）。
- **間接呼叫**（VB2 126 + VB3 129）：operand1 為模組資料區 slot，
  執行期由載入器填入描述子位址。slot 是模組相對偏移：Four Seasons
  seg4 slot8（operand0=1，本地函式）與 seg5 slot8（operand0=6，
  GetPrivateProfileString）同號不同目標。檔案內 slot 初始 word
  （id2/seg3 對應偏移）不是最終描述子位址，靜態對應表尚未找到。
  上下文可推定部分目標（引數數+字串），但不計入對應分子。
- 部分 Declare 無任何觀測呼叫（Bogle 4 筆、Amazons sndPlaySound
  1 筆，間接與外部直呼叫皆 0），可能未使用或走其他機制，未解。

### 5.5 參數型別與別名（未定案）

- 逐參數型別：池與外部記錄欄位中未找到逐參數型別表。已知僅
  回傳型別碼（w6 高 byte）、呼叫點引數個數（operand0，推定）、
  外部記錄 w7 高 byte 恆 0（無引數框大小）。呼叫前引數框設置
  token（VB2 1983/5AEA、VB3 199D/67EA 等）可能編碼參數型別，
  未解析。
- 別名（Alias）：池中無第二字串欄位。池名是匯出名還是 VB 名、
  Alias 時另一名存於何處，未解（樣本中未確認有 Alias 案例）。

## 6. 未解事項

1. 間接 slot→描述子對應表位置與格式（255 次呼叫、73 個相異
   segment:slot）。需找模組資料模板/import 表；Double Match
   無 Declare 的間接 15 次目標種類亦未明。
2. 描述子→DLL/函式名逐筆對應驗證（w23/link 只覆蓋 17/64；
   其餘靠順序推定未驗證）。
3. Declare 逐參數型別編碼位置（疑呼叫前引數框 token）；Alias 欄位。
4. 直A/直B 差別（執行路徑相同）；直/間接選擇規則與 w6 低 byte 關係。
5. 陣列家族 0481/050F 確切元素型別；helper 0x0B57 細節未全反組譯。
6. 描述子 w3/w5/w9/w12（外部）/w20（外部非 0x5A 值）/w25 語意。
7. 同/跨模組判定為推定（模組記錄集合重建法）；Crossword 共用
   w10 群組的模組歸屬未完全釐清。
8. 方法呼叫類 token 未納入：VB2 49B5（operand 10 bytes）、
   VB3 4B61（175 次，operand 10 bytes）、4FFC/67EA 框操作——
   是否計入呼叫元件待裁決，本報告分母不含。

## 7. 交付與重現

- `proto.py`：16 支量化（舊口徑重現、真呼叫分類、Declare 池解析、
  外部記錄掃描、link↔w23 對照、operand0↔w7 高 byte 對照）。
- `output.txt`：摘要表；`output.json`：逐樣本完整明細
  （slot 分佈、外部直呼叫目標、池記錄 offset/link 等）。
- 重現：`python3 proto.py`（唯讀樣本/runtime，不執行原版）。
