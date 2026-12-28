# VB2（VBRUN200）容器／描述子／p-code 格式規格

任務 C 研究報告，2026-12-28。原型：`proto_vb2.py`（同目錄）。
方法：只靜態分析，**未執行**任何原版 exe/dll/runtime；handler 反組譯以
objdump 對 VBRUN200 seg23 靜態擷取檔逐 token 入口對齊進行。
標示慣例：**已證實**＝多樣本量化或 handler 反組譯直接支持；
**推定**＝證據間接、尚未定案；**未解**＝目前無足夠證據。

## 1. 量化總表（8 支 VB2 樣本，`proto_vb2.py` 實測）

| 樣本 | code 段 | 表單 | 程序 | token | 相異 token | 失步 | 標籤覆蓋 | 家族覆蓋 | 控制項名 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Hangem | 4 | 4 | 28 | 5,947 | 110 | 0 | 95.3% | 99.6% | 47 |
| Ball Climber | 1 | 1 | 10 | 1,532 | 137 | 0 | 85.5% | 97.1% | 9 |
| Four Seasons | 11 | 8 | 84 | 7,334 | 241 | 0 | 91.2% | 98.5% | 114 |
| Double Match | 8 | 9 | 89 | 5,451 | 242 | 0 | 87.7% | 99.2% | 77 |
| Neural Ned | 8 | 7 | 73 | 9,503 | 198 | 0 | 96.0% | 99.8% | 103 |
| Zanti! | 10 | 9 | 38 | 3,822 | 164 | 0 | 92.5% | 99.7% | 58 |
| King's Corners | 3 | 2 | 61 | 5,297 | 191 | 0 | 93.2% | 99.7% | 42 |
| Icicle Solitaire | 5 | 4 | 27 | 1,815 | 142 | 0 | 88.1% | 99.8% | 23 |
| **合計** | **50** | **44** | **410** | **40,701** | **467** | **0** | **92.5%** | **99.3%** | **473** |

- 「標籤覆蓋」＝已逐一 handler 反組譯定案名稱的 139 個 token 佔出現量比例；
  「家族覆蓋」＝再加依 handler 區段／descriptor kind 分類者。
  未知家族僅 37 個相異 token、275 次出現（0.68%）。
- 程序名還原率 **0/410（0.0%）**：seg3 與 RCDATA id2 均無明文程序名
  （見 §6）。可還原名稱為表單名 44 個＋控制項名 473 個（非空名）。
- 50/50 code segment 全部精確解碼至段尾，失步 0。精確到段尾不排除
  個別 compensating error；BOS／ENDPROC／字串記錄／分支目標對齊為額外驗證。

## 2. NE segment 佈局（已證實）

8 支樣本一致：`align_shift=8`，只匯入 `VBRUN200`。

| Segment | 用途 | 證據 |
|---|---|---|
| seg1 | 25-byte stub，entry CS=1、IP=16 | 8/8 相同 |
| seg2 | data segment，檔案長度 0、`minalloc=2` | 8/8 相同 |
| seg3 | 描述子段：module descriptor＋程序描述子記錄（§4） | 程序群組與 code 段程序數 8/8 對齊 |
| seg4 起 | p-code segment，每段一組程序，通常對應一個模組 | 每段皆以 `0E5B` 結尾 |

code segment 數（50）與表單數（44）不必然相等：多出的段為全域／邏輯
模組（.BAS 或全域宣告），部分表單（如 Double Match 的 SoundFX、Bitmaps、
PlsWait）可能無獨立 code 段或模組順序與專案表單順序不同（推定，§7）。

NE 資源長度以 shift 單位儲存，資源 data 含尾端填充至 256 bytes 倍數；
實際內容長度須靠內部長度欄位或非零尾端判斷。

## 3. RCDATA 佈局

### 3.1 id1 專案資訊（已證實大綱）

頭 `03 20 D9 6F`，含 exe 名、標題、`.FRM`／`.VBX` 檔案清單與 VBX
控制項類別名。8 支樣本專案清單皆無 `.BAS`，但 code 段多於表單，
顯示全域模組不以 .BAS 形式列出（推定）。

### 3.2 id2 全域描述子／Declare（部分證實）

開頭 words（X、S、Y 依樣本而異）：

```
0000 0000 XXXX 0000 0000 0000 SSSS XXXX YYYY 0000
FFFF 0000 0000 FFFF 0000 0000 FFFF 0000 ZZZZ 0008 ...
```

- `SSSS`（word6）**已證實**等於 seg3 長度，8/8 相符
  （Ball `0338`=824、FS `17A0`=6048、Double Match `16C0`=5824 等）。
- `XXXX`（word2、word7）在 seg3 描述子中以 `XXXX+8/+16/+24/+32`
  反覆出現，推定為全域描述子區 base／load-time relocation base，未定案。
  例：Ball X=`272F`，seg3 含 `2737/273F/2747/274F`。
- `YYYY`（word8）：74–390，推定全域描述子／變數區大小或計數，未定案。
- 後段含 Declare 資訊與字串（已證實存在，記錄格式未解）：
  Icicle `CreateSolidBrush`／`DeleteObject`／`FillRect`、
  King `Bitblt`／`GetActiveWindow`／`Kernel.`、
  FS `WinHelp`／`GetPrivateProfileInt`／`GetPrivateProfileString`、
  Ned `NEDCALC.DLL`／`Get_Version`／`Init_NED`／`Stab_NED`／`Train_NED`。
- id2 內另有大量二進位描述子、型別表與常數表，完整欄位未解析（未解）。
  Ball id2 offset `0x50` 附近出現 `0108`、`0038`，分別對應 seg3
  程序記錄起始 offset 與記錄大小 56，推定 id2 含 module table 指向 seg3。

### 3.3 表單定義 RCDATA（奇數 id 自 3 起）

```
FF CC 2B 00 [count u8] [total_len-5 u32] [field9 u16] [0000 u16] [0D] ...
```

- `count`（byte4）**已證實**為控制項／物件數：與緊隨其後的名稱清單
  總數恆為 `count+1`（含表單名），44/44 表單相符。先前「count 與
  名稱數不一致」的觀察，根因是名稱清單含空名（見 §3.4），非格式不一致。
  例：Hangem 主表單 count=207、名稱清單 208 筆（非空 48，餘為控制項
  陣列元素）；King Form1 count=75、清單 76 筆（非空 34）。
- offset+5 u32 = 表單定義實際長度−5，多樣本驗證一致（已證實）。
  含圖片的表單此值可達 244,695（Double Match Bitmaps），圖片資料
  就在表單定義內。
- offset+9 u16（field9）：多為 `0x0360–0x037F` 或小值
  （`0x0037–0x0081`），推定 module/class/descriptor link，未定案；
  Neural Ned 有 `D097`、`1506` 兩個異常值，口徑待查。
- offset+15 常為 `0x0D`，其後為屬性／控制項定義串流，含 caption、
  字型名、控制項類別、圖片資料（例 Ball：`PS Soft: Ball Climber`、
  `MS Sans Serif`）。**完整屬性記錄格式未解**，是本輪主要缺口之一。

### 3.4 表單名稱清單 RCDATA（緊跟表單定義之後）

Pascal 字串串列：第一個為表單名，後續為控制項名；空名為單一 `00`
（控制項陣列元素／未命名物件），以填充零或資源尾端結束。
例 Ball Climber：`Form1, Picture1, Command1, Timer1, Command2,
Picture2, Command3, Label1, Label2, List1`（count=9，清單 10 筆）。

## 4. seg3 描述子段

整體：前 8 bytes header（典型 `0000 0019 0000 0000`），其後一連串
module block，順序與 code segment（seg4、seg5、…）一致（已證實：
每 block 程序記錄筆數與對應 code 段程序數逐一吻合，8/8 樣本）。
每 block ＝ 64-byte module descriptor（可多筆 header 記錄）＋可變長
變數／控制描述子區＋程序描述子記錄群（每筆 56 bytes）。

### 4.1 Module descriptor（64 bytes，初步欄位，多為推定）

| Word | 意義 |
|---|---|
| w0 | 常為 `0016`，推定 descriptor type/size 相關 |
| w2 | 模組相關 ID／全域描述子區 offset，第一模組常為 `0001` |
| w5 | 模組資料大小或描述子區大小（推定） |
| w6/w9/w18/w20 | 指向全域描述子區的 pointer-like 值（與 id2 的 X 有關） |
| w11 | flags：第一模組常 `1080`，其他 `5080/50C0/D0C0/7080/F080/7180`，推定區分 global/form/BAS 或控制項類型 |
| w12 | `0000/0020/0040/0060`，推定 form index/flags |
| w13 | 多數等於該模組程序數（例 King seg6 w13=52）；少數 block 為 0，須以程序記錄群組為準 |
| w15 | 多數為下一 module descriptor 在 seg3 的 offset；最後模組常 `FFFF` |
| w20/w21 | 常 `FFFD 0FFD` 或 pointer-like 值 |

### 4.2 程序描述子記錄（56 bytes = 28 words）

| Word | 意義／證據 |
|---|---|
| w0 | local frame size 或相關大小，最小常見 `0016`=22（推定） |
| w1 | 多為 0，偶見 `0010`，flags／參數 bytes（推定） |
| w2 | 遞增 symbol/descriptor ID；記錄順序依 w2 而非 code offset（已證實順序現象） |
| w4 | `0008` 或 `0000`，可能表示有參數／事件／描述子（推定） |
| w5 | 小整數 0–7，可能為參數數／控制項 index／事件值（未定案） |
| w7 | 低 byte 恆 `34`，高 byte 為偶數（`00/02/06/08/0A/0E`），推定程序種類／回傳型別／事件 flags |
| w9 | pointer-like offset，推定指向區域變數／參數描述子區 |
| w10 | 模組常數，多數等於 module descriptor 在 seg3 的 offset |
| w11 | 記錄自身在 seg3 的 offset+1（self-pointer/flags） |
| w12 | **程序 code 起始 offset**（相對所屬 code segment，已證實） |
| w14 | 程序 code 結尾 offset−6（推定） |
| w18 | 下一程序 code 起始 offset，即本程序結尾（已證實鏈狀關係） |
| w20 | 固定 `0FFD`，程序描述子特徵（已證實，掃描鍵） |
| w25 | 與敘述數相關：Ball 程序 BOS 數 19→w25=20、53→54、2→3，推定 statement/line 計數，須再驗證 |
| w26 | 再次儲存程序 code 起始 offset |
| w27 | 0（header 記錄此處為 `0100`，可區分） |

記錄順序不依 code offset：Icicle seg5 的 w12 順序為
`0000, 12F8, 063A, 0F88, 050E, 051A, 0AD0, 071E, 073E, 0988,
0F28, 0F52, 0F7C, 12CE`，但 w2 遞增。原型分組法：以 w20=`0FFD`
且 w27=0 掃描記錄，邊界為間隔 >56 或 w12=0 形成原子群組，再依
code 段程序數合併，8/8 樣本對齊。

seg3 內無 ASCII 字串；程序名、區域變數名未以明文儲存（已證實）。

## 5. p-code token 串流

### 5.1 Token→handler 對應（已證實）

VB2 仍為 direct-threaded：每 token 為 2-byte little-endian 值，其值即
VBRUN200 **seg23**（interpreter，31,112 bytes）內 handler offset。
NEXT 序列 `26 AD FF E0`（`lodsw es:[si]; jmp ax`）在 seg23 出現 332 處，
進入 handler 時 AX 初始值等於 token 本身。

描述子型 token 常在 handler 前有 2-byte descriptor word，token 指向其後
入口；descriptor 低 byte 為 kind，且 **kind 編碼與 VB1 相同**
（例 `0x35` End mark、`0x43` branch、`0x4E` For/Next、`0xEE`
EXPR_MARK、`0xA3` runtime call、`0x0B` load、`0x0C` store、
`0x11/0x12` property、`0x6A/6B/6C` 宣告／呼叫類），是跨版本對照的
重要線索（已證實多例）。

### 5.2 Operand 長度模擬（已證實有效）

自 handler offset 走 x86-16 指令累計 SI 推進（同 VB1 做法）：
`lodsw/lodsb es:[si]` +2/+1、`inc/dec si` ±1、`add/sub si,imm` 依 imm、
`26 8B 34`（`mov si,es:[si]`）為絕對分支 operand+2；跟隨 near
jmp/jmp8；jcc/loop 走 fall-through；near call 只掃 callee 開頭
SI 推進前綴（≤8 指令，如 `4840` 開頭 lodsw 消費 1 word、
`4D13` 開頭 `add si,4`）；runtime dispatch helper
`6C07/6C1B/6BEE/6BF3` 被呼叫後保存 SI 並 far jump，不再回到 NEXT，
模擬在此停止。停止條件另含 NEXT、far call/jmp、jmp/call r/m、ret。

結束狀態分布（出現次數）：next 32,649、dispatch 1,697、jmp_rm 1,693、
inline_string 1,218、farcall 1,111、mov_si（ENDPROC）820、
override 808、loop 411、ret 175、farjmp 110、unknown 9。

8 個 override（handler 模擬無法直接得完整 operand 長度，串流型態與
handler 證據一致）：

| Token | Operand | 型態 |
|---|---:|---|
| `1B1D/1DEE/1DF1/1C70` | 4 | 後接 `[FFxx][target][BOS]`，For/Next 類分支 |
| `0D2F/0D4D` | 4 | 兩個 segment 內目標 offset，雙目標條件分支 |
| `332E/3331` | 2 | 型別 dispatch 後跳至 operand 目標，If/Case 類 |

### 5.3 BOS／ENDPROC（已證實）

BOS 家族位於 `0x4751–0x4827`，由 `mov ax,imm16` 鏈與
`dec word ss:[01E6]; js ...; NEXT` 組成；imm 高 byte 為 frame 大小
（推定語意，數值對應已證實）：`47A1` frame0、`479B` frame4、
`4798` frame8、`478B/4788` frame16、`4785` frame20、`4782` frame24、
`4775` frame32、`476F` frame36、`476C` frame40、`475C` frame48、
`4746` frame64、`472D` frame80；另有 `47AE/47BB`（`47BB` add si,4，
label 類）等變體。segment 首 token 以 `478B` 最多（37/50）。

程序結尾序列（410 程序全數）：`47A1 58F2 0E5E 0E5B` 388 次、
`58F2 47A1 0E5E 0E5B` 21 次、`58F2 478B 0E5E 0E5B` 1 次。
`58F2` 為 epilogue（檢查 frame 欄位），`0E5E/0E5B` 為 ENDPROC 對
（`mov si,FFFF; jmp 746D`，`0E5B` 先 `mov ax,9`）。

### 5.4 Inline string（已證實格式）

Token `3714` 後接 inline record，字串常數不另設集中字串池：

```
[3714][a u16][b u16][len u16][string bytes][NUL][pad to even]
a = 4 + round_up(len+1, 2)；自 token 起總推進 4+a bytes
```

`b` 常見 `0x20–0x22`，亦有 `0x08/0x18/0x0166`，推定字串描述子／
旗標／slot 欄位，未定案。例：King `3714 0012 0018 000C
"Registration\0" 00`；Double Match `3714 0010 0166 000B "HPARES.SXT"`。

### 5.5 其他重要 record 型態

- `49B5`：operand 10 bytes（5 words），record 內含 continuation
  handler 位址 `49AC`（非獨立 token）。典型：
  `49B5 007C 0000 49AC 0010 0000`，後接 `4DDF 0001 35E4`。
  確切語意未定案（Declare/API call、陣列 Dim、UDT 皆有可能），
  不宣稱已定案。
- `4DDF` operand 1 word，依 count 迴圈釋放區域變數／描述子，
  推定 local cleanup。`5B19` operand 1 word，`lodsw; add sp,ax`
  （例 `5B19 FFFE` = add sp,−2 保留區域空間）。
- Property/method：`4A5D/4AC6/48B5/48A9` 經 `4840`（lodsw 消費
  descriptor operand）進 runtime dispatch；`4CD2/4CD9/4CF0/4D06`
  經 `4836`（不消費）＋`4D13`（add si,4），operand 4 bytes，
  典型 `4CD9 0001 8001`。
- `68xx` 多為描述子入口 `inc si; inc si; call 6C1B`，operand 2 bytes
  （runtime dispatch 類）。
- 分支：`1F24`（mov ax,0043 後絕對分支）、`1F27`、`1F30`（frame
  處理後分支）、`0D09`、`3478` operand 皆為 segment 內目標 offset；
  `3466`（mov ax,0035）無 operand，推定 Exit/End 類標記。

## 6. 符號／字串池與名稱還原

- 字串常數：inline 於 code segment（§5.4），1,218 處，已可全數抽取。
  範例：Hangem `Please wait, loading pictures and words...`、
  Ball `Are you sure you want to reset the high scores?`、
  Ned `NED'S WORLD - `、Icicle `You won!. Deal Again?`。
- 數值常數：`36AE` PUSH_IMM16（1,625 處）＋小整數 token
  `365F–36A2`（push 0–10）、`36B7/36BE` push −1。範例：Ball
  1100/15/29/31、King 144/80/16、FS 52/51/13。
- 表單名 44、控制項名 473（非空）可由名稱清單還原（已證實）。
- **程序名、區域變數名、模組層變數名：無明文符號池**（seg3 無
  ASCII、id2 字串僅 Declare／copyright／專案文字），推定編譯後已去除，
  僅保留 descriptor ID、slot offset、控制項名稱與事件對應資訊。
  程序名還原率 0/410；以控制項＋事件推定名稱（如 `Command1_Click`）
  需先定案事件 index 欄位（程序記錄 w4/w5/w7 嫌疑），目前證據不足，
  不灌水宣稱。

## 7. 模組／表單對應

已證實：seg3 module block 順序＝code segment 順序，程序群組筆數逐一
吻合。以下表單對應為**依順序＋字串推定**，信心不一：

- Hangem（直接對應較可信）：seg4 Intro、seg5 Hangem1、seg6 regform、
  seg7 Instructions。
- Icicle：seg4 global/startup（2 程序）、seg5 Icicle（14）、seg6 Rules、
  seg7 DeckPick、seg8 aboutfrm。
- King：seg4 global/startup（4，含 `MMSYSTEM.DLL`）、seg5 Form2（5）、
  seg6 Form1（52）。
- Four Seasons：seg4–6 邏輯模組（29/1/1 程序）、seg7 frmMain（26）、
  seg8 frmTopTen、seg9 frmAbout、seg10 frmPrefs、seg11 frmEnterName、
  seg12 frmSW、seg13 frmReg、seg14 frmSession。
- Neural Ned：seg4 邏輯模組（30 程序、25,152 bytes）、seg5 NEDMAIN
  （31）、seg6–11 依序 HelpWin/AboutWin/ScoreWin/DeadWin/FastWin/DoneWin。
- Zanti：seg4 global，之後依序 Form6/Form1/Form2/Form3/Form4/Form5/
  Form7/Form8/Form9（seg7 與 seg9 皆有 `... Bye for Now!!`，待核對）。
- Double Match（最不確定）：seg9 幾乎確定為 Double_Match 主表單
  （37 程序，含 `click1/click2`）、seg10 推定 High_Scores、
  seg11 推定 Players、seg4 含滑鼠指標名推定 global/const 模組；
  SoundFX/Bitmaps/PlsWait 可能無獨立 code 段。
- Ball Climber：單一 code 段（10 程序）對單一表單。

待解對應鍵：id2 module table、表單 field9、module descriptor
w2/w11/w12 尚未串起；定案前模組↔表單只能推定。

## 8. 語意對照（高頻 token 定案，覆蓋出現量 92.5%）

139 個 token 已逐一 handler 反組譯定案（`proto_vb2.py` 的 `LABELS`），
覆蓋 40,701 次出現中的 92.5%，超過 90% 目標；加家族分類達 99.3%。
高頻前段（次數）：

| Token | 名稱 | 次數 | handler 證據摘要 |
|---|---|---:|---|
| `478B` | BOS16 | 2,514 | dec timeslice; NEXT，desc imm `1000` |
| `0EB0` | TAG_INT | 1,889 | push `8002`（Variant Integer 型別標記） |
| `36AE` | PUSH_IMM16 | 1,625 | lodsw; push ax |
| `3714` | PUSH_STRING_LIT | 1,218 | inline string record（§5.4） |
| `3667` | PUSH_1 | 1,104 | mov al,1; push ax |
| `4AC6` | PROP_DISPATCH_C | 1,012 | call 4840 後 jmp 4A73（ax=0C 分派） |
| `47A1` | BOS0 | 944 | frame 0 |
| `48FB` | LOAD_GLOBAL_STRING | 938 | lodsw; mov bx,[bx]; push cx:[bx] far |
| `365F` | PUSH_0B | 881 | push 0 |
| `4775` | BOS32 | 861 | frame 32 |
| `2B34` | LOAD_GLOBAL_INT | 720 | lodsw; push [bx] |
| `475C` | BOS48 | 613 | frame 48 |
| `2A6A` | LOAD_GLOBAL_INT_DEREF | 608 | 經全域 ds 解參照 push [bx] |
| `00CC` | LOAD_ARRAY_ELEM | 608 | operand 4，低位址 accessor |
| `4785` | BOS20 | 573 | mov ax,1400 鏈 |
| `1F24` | BRANCH | 563 | mov ax,0043; mov si,es:[si] |
| `48C0` | LOAD_LOCAL_STRING | 560 | push [bx+2]:[bx] |
| `4782` | BOS24 | 543 | mov ax,1800 鏈 |
| `2C86` | LOAD_LOCAL_INT_B | 482 | mov ax,000B 鏈; push [bp+di] |
| `479B` | BOS4 | 473 | frame 4 |
| `3466` | END_MARK | 435 | mov ax,0035; NEXT |
| `2DDC` | LOAD_GLOBAL_STRING_VAR | 418 | push far 後 call dispatch |
| `58F2` | PROC_EPILOGUE | 410 | frame 欄位檢查 |
| `0E5E/0E5B` | END_PROC/2 | 各 410 | mov si,FFFF; jmp 746D |
| `2C89` | LOAD_LOCAL_INT | 436 | push [bp+di] |
| `2D39` | STORE_GLOBAL_INT | 406 | pop [bx]（全域 ds） |
| `4273` | CMP_VARIANT_TEST | 369 | Variant 比較表 3A94，後接 IF_BRANCH2 |
| `0D2F` | IF_BRANCH2 | 369 | pop cx; jcxz; 雙目標 |
| `4824` | EXPR_MARK | 365 | handler 即 NEXT，desc `00EE` |

其餘定案含：`11D5` TAG_STRING（push `8008`）、`4A5D` PROP_DISPATCH_8、
`48B5/48A9` GET_PROP_DESC、`4AD1` GET_PROP_IDX、`4CD9` SET_PROP_IDX、
`2F1F/2F1C` STORE_LOCAL_INT、`2FB8` STORE_LOCAL_VARIANT、
`2F7E` STORE_GLOBAL_VARIANT、`00E0` STORE_ARRAY_ELEM、
`337A/337D` IF_FALSE、`3331/332E` CASE_BRANCH、
`35E1/35E4/35E7` TYPE_DESC（imm `0078/0069/0086`，確切型別對應未定案）、
`374D` ADD_INT、`375B` SUB_INT、`3769` MUL_INT、`3785` NEG_INT、
`37E7` CMP_EQ_INT、`37FA` CMP_NE_INT、`3833` CMP_LE_INT、
`3846` CMP_GE_INT、`3861` AND_INT、`386C` OR_INT、`39FA` FMUL、
`40A7` FDIV、`0E7B` INT_TO_LONG（cwd）、`0E8B` INT_TO_SINGLE（fild）、
`0F79` SINGLE_TO_INT（fistp）、`3BC1/678D` RUNTIME_CALL、
`55F6/55F9/55C0` CALL_PROC、`49B5` CALL_RECORD10、`4DDF` LOCAL_CLEANUP、
`4DA6` DIM_LOCAL、`1C70/1C6D` FOR_NEXT_INT、`1B1D` FOR_VARIANT、
`66F2` END_STMT、`1062` VARIANT_DISPATCH 等（全表見原型 `LABELS`）。

家族分類規則（推定，依 handler 區段）：`4700–4827` BOS、
`3500–36FF` CONST/TYPE_DESC、`3700–3AFF` ARITH/CMP、
`3B00–42FF` VARIANT/STRING_RUNTIME、`4800–4DFF` PROP/CTL、
`0000–0FFF` ARRAY、`0D00–1FFF` BRANCH/FOR、`2A00–32FF` LOAD/STORE、
`3300–34FF` BRANCH/END、`5000–5FFF` CALL/LOCAL、
`6600–68FF` RUNTIME_DISPATCH。未知 37 token／275 次（0.68%），
最高頻 `2108`（35）、`692D`（25）、`4320/6E0E/6A1C`（各 18）。

### 8.1 與 VB1 語意表對照（同功能新編號）

| 功能 | VB1 | VB2 | 備註 |
|---|---|---|---|
| BOS frame0/16/32/48 | `3651/363B/3625/360F` | `47A1/478B/4775/475C` | 同 mov ax,imm 鏈，imm 高 byte=frame |
| PUSH_STRING_LIT | `2C92` | `3714` | 皆 inline record |
| PUSH_IMM16 | `2C4A` | `36AE` | lodsw; push ax |
| PUSH_0 / PUSH_1 | `2BFB / 2C03` | `365F / 3667` | 小整數家族整體上移 |
| PUSH_-1 | （VB1 表內變體） | `36B7` | mov ax,FFFF |
| TAG_INT | `142B`（推標記 1） | `0EB0`（push `8002`） | VB2 標記含型別碼 2=Integer |
| TAG_STRING | （VB1 無對應定案） | `11D5`（push `8008`） | 型別碼 8=String |
| LOAD_GLOBAL_INT | `23AB` | `2B34` | operand=descriptor offset |
| STORE_GLOBAL_INT | `25DE` | `2D39` | |
| LOAD_LOCAL_INT | `2498` | `2C89` | push [bp+di] |
| STORE_LOCAL_INT | `264D` | `2F1F` | pop [bp+di] |
| LOAD_GLOBAL_STRING | `234B` | `48FB` | push far ptr |
| LOAD_ARRAY_ELEM | `0118` | `00CC` | operand=[維度,描述子] 類 |
| STORE_ARRAY_ELEM | `015F` | `00E0` | |
| BRANCH | `18ED` | `1F24/1F27` | kind `43` 相同 |
| END_MARK | `2A5F`（kind35） | `3466`（mov ax,0035） | kind 相同 |
| EXPR_MARK | `3753`（desc `00EE`） | `4824`（desc `00EE`） | desc 完全相同 |
| ADD/SUB/MUL_INT | `2CB5/2CC3/2CD1` | `374D/375B/3769` | |
| CMP_EQ_INT | `2D37` | `37E7` | jne 後 dec bx |
| AND/OR_INT | `2DB1/2DBC` | `3861/386C` | |
| INT_TO_LONG | `13FE` | `0E7B` | cwd |
| GET_PROP_DESC | `3834` | `48B5` | desc kind `11` |
| SET_PROP_IDX | `393C` | `4CD9` | desc kind `13` |
| CALL_PROC | `3D76` | `55F6` | operand=[nargs,desc] 類 |
| DECLARE | `3721` inline 記錄 | 移至 id2（記錄格式未解） | VB2 不再 inline 於 p-code |
| END_PROC 對 | `135E/135B` | `0E5E/0E5B` | 低 byte 相同 |
| FLD1 | `2BAA` | `360B` | fld1 |
| RUNTIME_CALL | `0BA3/0CD5` 類 | `3BC1`（desc `00A3`） | kind `A3` 相同 |

結論：VB2 token 編號空間整體重排，但 descriptor kind 編碼與
handler 寫法（BOS 鏈、NEXT、SI 推進）與 VB1 同源；VB1 的
operand 模擬器概念可重用，語意表與 BOS/LOAD/STORE 集合須以
VB2 handler 位址重建，不能直接套用。

## 9. 原型與整合建議

`proto_vb2.py`：唯讀 import `vb1_decoder.py` 的 `NEFile`/`insn_len`/
`_modrm_len`（未修改該檔與 `vb1_gui.py`），自帶 interpreter 載入、
SI 模擬、override、inline string、seg3 分組、表單名稱清單與語意表。
`python3 proto_vb2.py` 對 8 支樣本輸出 §1 量化表、每段程序數、
seg3 群組對齊、字串／常數範例、表單名與高頻 token。
整合進主解碼器時建議：NE 解析與 insn_len 共用；VB2 新增
segment 佈局分支（seg3 描述子＋seg4 起 code）、本報告語意表與
家族規則；偽 Basic 渲染需以 VB2 標籤重寫，不可套 VB1 集合。

## 10. 未解／推定清單

未解：
- 表單定義 offset+15 後屬性／控制項記錄完整格式（caption、字型、
  類別、圖片的欄位切分）。
- id2 完整欄位：X/Y/Z 語意、Declare 記錄格式、module table 結構。
- 程序名／變數名還原（無明文符號池）；事件 index 欄位未定案，
  控制項＋事件推定名稱尚不可靠。
- `49B5` CALL_RECORD10 確切語意；`35E1/35E4/35E7` 型別描述字
  確切型別對應；inline string `b` 欄位語意。
- 未知家族 37 token（275 次，0.68%）；unknown 結束狀態 9 次。
- 模組↔表單對應鍵（field9、module descriptor w2/w11/w12）未串起，
  §7 對應為推定，Double Match 最不確定。

推定（已標示於各節）：BOS frame 語意、module descriptor 多數欄位、
程序記錄 w0/w4/w5/w7/w25、id2 X/Y、家族分類、部分 token 名稱
（PROP_DISPATCH_8/C 的 get/set/method 區分、DIM_LOCAL、END_STMT 等）。
