# VB2/VB3 描述子對應與表單屬性格式（第七輪 A 線研究報告）

日期：2026-12-28。只靜態分析，未執行任何樣本/runtime；未改解碼器本體。
原型：`proto.py`（唯讀重用 `../../vb1_decoder.py`），輸出 `proto_output.json`。
樣本：`work_v6/samples/` VB2 八支 + VB3 八支；runtime `work_v6/runtime/`。

標示慣例：**已證實**＝多樣本量化或 handler 反組譯/記錄鏈直接支持；
**推定**＝證據間接、未定案；**未解**＝證據不足。推定不得當證實引用。

## 結論先行

1. **seg3 佈局定案**：8B header + 64B 全域/模組描述子 + 每模組 56B
   程序描述子表。NE 重定位 offset 恆 = 程序表首筆 +38（w19，
   code segment selector 欄，16/16 樣本）。模組描述子在程序表前
   64B（多數模組；少數模組前有額外描述子插入，見 §1.3）。
   變數/控制項/屬性描述子**不在 seg3**：它們是 runtime 由
   id2 + 表單定義建立的 descriptor heap，operand 以 heap offset
   或 tagged index 參照（§2）。
2. **operand 分類定案**（分母同 README 第五元件，合計 35,093，
   與第六輪 VB2 10,529 + VB3 24,564 逐支吻合）：
   heap offset 27,367（78.0%）、屬性 ID `0xC000+n` 6,990（19.9%）、
   控制項索引 `0x8000+index` 543（1.5%，僅 VB2）、小整數方法 ID
   58、特殊 `0xFFxx` 135。身分對應（分類到穩定身分）
   34,958/35,093 = **99.62%**；真名對應（控制項索引對到控制項
   真名且模組↔表單經事件投票證實）163/35,093 = **0.46%**。
   兩者分開報，不以身分冒充原名：變數名/程序名本體仍不在 exe。
3. **事件處理器對應定案**：表單定義控制項記錄串流中
   `ff<event_index> <proc_desc_off+1 u16>` 即事件處理器參照；
   選單事件為 `ff01 <desc+1>`。16 支共找到 **382** 筆事件參照
   （相異程序 382），其中 209 筆可組出「控制項真名_事件推定名」，
   其餘多為選單（caption 已抽出、控制項名未對到）。
   由此**模組↔表單對應由推定升級為證實**（事件參照投票，
   88 表單中絕大多數表單模組有票；全域/BAS 模組無票）。
4. **表單屬性格式部分定案**：header 15B + 表單串流 + 控制項記錄鏈
   `[01|03][len][00 00 00][index][00][串流]`（總長 len+1）。
   88 表單：caption 85/88、幾何 78/88；控制項記錄解析
   854/1,522（count 含控制項陣列元素/選單/VBX，見 §4.3），
   其中 caption 367、幾何 618、font 385。

## 1. seg3 描述子段結構

### 1.1 整體佈局（已證實）

```
[8B header: 0000 0019 0000 0000]
[64B 全域/類別描述子 × N]          （第一模組前，N 依樣本）
[64B 模組描述子][56B 程序描述子 × 程序數]   × 每模組
[尾端哨兵/額外描述子，少數樣本]
```

證據：Ball Climber seg3=824 = 8 + 3×64 + 64 + 10×56，逐 byte 吻合；
WinTriv、Hangem、Zanti、Neural Ned、Bogle、SWATM 等多支尾差 0。
NE 重定位（seg3 flags & 0x100，表緊跟段資料後）每模組一筆，
`reloc_off - 38` = 程序表首筆 offset，target_seg = code segment，
16/16 樣本成立。此修正第六輪 VB3 原型「table_start = reloc-2」
的偏移視角：真記錄起點在 reloc-38，VB3 解碼器現行 w8/w0 讀法
是同一記錄 +36 的偏移視角，結果等價但欄位定義應以本報告為準。

### 1.2 程序描述子（56B = 28 words，VB2/VB3 同構）

| Word | Byte | 意義 | 信心 |
|---|---|---|---|
| w0 | +0 | frame/區域大小（最小常見 22） | 推定 |
| w2 | +4 | 符號 heap offset（逐筆遞增，差值與程序名長度相關；名本體不在 exe） | 已證實（遞增）/推定（語意） |
| w4 | +8 | 0 或 8（旗標，未定案） | 觀察 |
| w5 | +10 | 小整數 0–8（參數數推定） | 推定 |
| w6 | +12 | 多為 1 | 觀察 |
| w7 | +14 | 低 byte 恆 0x34，高 byte 0/2/6（型別/Function 旗標推定） | 觀察/推定 |
| w9 | +18 | 區域/參數描述子 heap offset（< 模組 w5） | 推定 |
| w10 | +20 | 模組描述子 seg3 offset（Ball 200、WinTriv 200 等） | 已證實（多例） |
| w11 | +22 | 自身 desc_off+1（事件參照即此值） | 已證實 |
| w12 | +24 | 程序 code 起始 offset | 已證實 |
| w13 | +26 | 下一程序描述子 offset，末筆 0xFFFF | 已證實 |
| w14 | +28 | code 結尾 −6 | 已證實（多例） |
| w18 | +36 | 下一程序 code 起始（本程序結尾） | 已證實 |
| w19 | +38 | code segment selector（NE 重定位填入；首筆由重定位定錨） | 已證實 |
| w20 | +40 | 標記：VB2 `0x0FFD`、VB3 `0x0FFE` | 已證實 |
| w25 | +50 | 敘述/行數相關計數 | 推定 |
| w26 | +52 | code 起始 offset（與 w12 同值） | 已證實 |
| w27 | +54 | 0 | 觀察 |

例（Ball Climber seg3）：模組描述子 @200，程序表 @264，
p0 記錄 words：`004a 0000 007e 0000 0008 0001 0001 0034 0000 0104
00c8 0109 0000 0140 0152 ffff ffff ffff 0158 0166 0ffd …`
w10=0xC8=200（模組）、w11=0x109=265（自身+1）、w12=0、w18=0x158。

### 1.3 模組/全域描述子（64B = 32 words）

| Word | 意義 | 信心 |
|---|---|---|
| w0 | 0x0016（描述子型別/大小相關） | 觀察 |
| w2 | 符號 heap offset（全域首筆常為 1，模組逐漸遞增） | 推定 |
| w5 | descriptor heap 大小（程序 w9、operand 多在此範圍內） | 推定（範圍驗證多例） |
| w7 | 0x000A/0x003A 等（類別相關） | 觀察 |
| w11 | flags：全域 0x1080、表單模組 0x5080/0x50C0/0x7080/0xD0C0 等 | 觀察（區分全域/表單推定） |
| w13 | 程序數（多數模組與 ENDPROC 切分吻合） | 已證實（多例） |
| w21/w22 | `FFFD` / `0FFD`（VB3 `0FFE`）標記（全域/模組記錄） | 觀察 |
| 尾 8B | `[0000/0004][0100][FFFF][FFFF]` 型式 | 觀察 |

異常（誠實列出）：Four Seasons seg5/seg6（各 1 程序，描述子表
相鄰/重疊）、Icicle seg4/seg6、King's Corners seg4、3DXWD
seg6/seg8/seg9、BCRYP seg5（實為 seg4 哨兵）、Accordion seg4、
Noisy seg4/seg9 等模組前有額外描述子（VBX 類別/UDT/Declare
推定），模組描述子不在表前 64B 或 w13 與程序數不合
（3DXWD seg5 w13=38 vs 程序 28、seg7 w13=89 vs 44；
BCRYP w13=239 vs 238 含哨兵）。原型以重定位定錨程序表、
不依賴模組描述子位置，故事件/operand 量化不受影響；
額外描述子格式未解。

## 2. LOAD/STORE/PROP operand 對應

### 2.1 handler 定址證據（已證實）

VB2 handler 反組譯（VBRUN200 interpreter seg23）：

- `2B34 LOAD_GLOBAL_INT`：`lodsw es:[si]; xchg ax,bx; push [bx]`
  —— operand 是 DS 內 byte offset，值直接存於該處。
- `2A6A LOAD_GLOBAL_INT_DEREF`：`mov bx,[bx]; mov ds,ss:1D1A;
  push [bx]; mov ds,ss:1D12` —— 描述子首 word 是全域 DS 內 offset。
- `2C89 LOAD_LOCAL_INT`：`mov di,[bx]; push [bp+di]` —— 描述子
  首 word 是 frame offset。
- `48C0`（模組 String/物件）：`mov cx,[bx+2]; push cx; push [bx]`
  —— 描述子存 far ptr。
- `4AC6 PROP_DISPATCH_C` / `4A5D PROP_DISPATCH_8`：operand 經
  helper `4840` 傳給 runtime thunk（`49CA`，vtable offset
  0=解析描述子、4/8=get、12=set），operand 本身是 tagged
  描述子參照，不是 DS offset。
- VB3 同型：`4A6E LOAD_DESC`、`2CA2 LOAD_LOCAL_INT`、
  `4C72 STORE_DESC` 經 `49EE`/`4B76` thunk，結論相同。

DS 在 p-code 執行期指向當前模組 descriptor heap（由 ss:1D12/
VB3 ss:1CF2 還原）；heap 由 runtime 依 id2 + 表單定義建立，
大小即模組描述子 w5（推定）。因此 heap offset 的穩定身分是
**(segment, offset)**，型別/種類由 token 語意給出
（Integer/String/Variant/陣列/物件 far ptr 等）；
原變數名不在 exe，無法真名還原（與第六輪結論一致）。

### 2.2 operand 分類（已證實分布，語意分級標明）

| 類別 | 編碼 | 合計 | 對應方式 | 信心 |
|---|---|---:|---|---|
| heap offset | `<0x8000` 偶數為主 | 27,367 | (seg, offset, token 型別) 身分 | 已證實 |
| 屬性/方法 ID | `0xC000+n`，n 主為 0–46 | 6,990 | prop_id n + get/set（token 區分）身分；ID→名未定案 | 分布已證實，名未解 |
| 控制項索引 | `0x8000+index`，僅 VB2 GET_PROP_DESC/SET_PROP_IDX | 543 | index 對名稱清單（1 起）真名；0=表單推定 | 已證實（範圍/投票） |
| 小方法 ID | PROP operand 1–6 | 58 | method_id 身分 | 推定 |
| 特殊 | `0xFFxx`（STORE_LOCAL_ADDR 0xFFFE 等） | 135 | 未對應 | 觀察 |

補充：VB3 無控制項索引類（0x8000 operand 在 VB3 是型別標記
0x8002/8003/8008，出現在非描述子 token）；VB3 控制項存取走
heap offset 物件描述子 + prop_id。分母外另有家族/未知 token
攜帶描述子 operand（如 VB2 PROP/CTL_FAMILY `[1,0xC009]` 31 處），
依 README 口徑不計入分母，整合時應一併處理。

屬性 ID 語意線索（推定，不定案）：n=0 多與字串值（Caption/Text
類）、n=3 多與 Long 型別標記 0x8003（顏色類）、n=2/4/5/8/10
多與布林/整數（Visible/Enabled 類）、n=11 字串類。
runtime DLL 內有字母序屬性名池（VBRUN200 file offset
0x42750 起）與事件名池（0x42428 起），但 ID 不是字母序索引，
逐一對照需 runtime 類別描述子表，未解。

### 2.3 量化（分母同 README 第五元件）

| 樣本 | 版 | 分母 | heap | prop_id | ctl_idx | 真名 | 身分 | 事件參照 | 事件真名 | 表單 | 控制項記錄 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| ball-climber | VB2 | 269 | 260 | 9 | 0 | 0 | 269 | 4 | 4 | 1 | 9/9 |
| double-match | VB2 | 1390 | 1203 | 122 | 21 | 14 | 1355 | 16 | 9 | 9 | 32/84 |
| four-seasons | VB2 | 2061 | 1721 | 205 | 51 | 0 | 1980 | 26 | 12 | 8 | 71/114 |
| hangem | VB2 | 884 | 751 | 133 | 0 | 0 | 884 | 21 | 3 | 4 | 21/207 |
| icicle-solitaire | VB2 | 406 | 332 | 65 | 0 | 0 | 406 | 9 | 4 | 4 | 9/24 |
| kings-corners | VB2 | 1386 | 1162 | 204 | 7 | 7 | 1377 | 15 | 7 | 2 | 24/85 |
| neural-ned | VB2 | 2959 | 2312 | 380 | 257 | 39 | 2949 | 36 | 24 | 7 | 77/103 |
| zanti | VB2 | 1174 | 755 | 212 | 207 | 103 | 1174 | 20 | 16 | 9 | 41/58 |
| accordion-solitaire | VB3 | 250 | 210 | 31 | 0 | 0 | 250 | 12 | 4 | 4 | 6/25 |
| bcryp | VB3 | 8193 | 5132 | 3061 | 0 | 0 | 8193 | 34 | 34 | 4 | 255/266 |
| bogle | VB3 | 2600 | 2409 | 191 | 0 | 0 | 2600 | 37 | 17 | 13 | 55/98 |
| cyberspace-crossword | VB3 | 8142 | 7523 | 595 | 0 | 0 | 8142 | 53 | 14 | 3 | 27/89 |
| game-of-the-amazons | VB3 | 809 | 664 | 145 | 0 | 0 | 809 | 16 | 16 | 1 | 27/47 |
| noisy-video-poker | VB3 | 1242 | 936 | 306 | 0 | 0 | 1242 | 23 | 23 | 5 | 73/92 |
| swatm | VB3 | 2930 | 1750 | 1180 | 0 | 0 | 2930 | 40 | 8 | 7 | 73/152 |
| wintriv | VB3 | 398 | 247 | 151 | 0 | 0 | 398 | 20 | 14 | 7 | 54/69 |
| **合計** | | **35,093** | **27,367** | **6,990** | **543** | **163** | **34,958** | **382** | **209** | **88** | **854/1,522** |

真名偏低原因：控制項索引多出現在全域/BAS 模組存取他表單控制項
（如 Four Seasons seg4 存取 frmMain、Neural Ned seg4 存取
NEDMAIN），該模組本身無事件投票，目標表單未證實，故不計真名
（身分仍計）。整合時可用「索引範圍 + 物件 heap offset 上下文」
推定目標表單並明標推定。

## 3. 控制項/屬性/事件對應到程序

### 3.1 事件參照格式（已證實）

控制項記錄串流尾段：`ff<event_index> <proc_desc_off+1 u16>
00 00 …`。event_index 是該控制項類別描述子表中的事件序號：
CommandButton Click = VB2 `ff08` / VB3 `ff0b`；OptionButton
Click = VB3 `ff0c`；Timer = `ff01`；Grid（VBX）= `ff0e`；
選單 Click = `ff01`（選單記錄格式不同，見 §4.2）。
事件名本身（Click/Timer）為推定（caption/類別/行為證據），
參照到哪個程序是已證實。

實例（Ball Climber，表單 Form1，程序表 @264）：
- Command1「New Game」`ff08 0901` → desc 264 = seg4 p0
  ⇒ `Command1_Click`（推定名）
- Command2「Reset High Scores」`ff08 4101` → desc 320 = p1
  （含 "Are you sure you want to reset…" 字串，行為吻合）
- Command3「End」`ff08 7901` → desc 376 = p2（6 token 小程序）
- Timer1 `ff01 0103` → desc 768 = p8 ⇒ `Timer1_Timer`（推定名）

實例（WinTriv）：Option1–4 `ff0c` → seg4 p8–p11（四支同型
程序，字串 "1"–"4" / " Correct" / " Wrong"）；
CorrectForm OkayCorrect `ff0b b105` → desc 1456 = seg6 p0，
同時證實 seg6 ↔ CorrectForm。
Amazons：Option1–12 `ff0c`、Command2/9/10 `ff0b`、Grid1 `ff0e`，
共 16 筆控制項事件 + 7 筆選單事件（menuNG/menuPlay 等，
caption 已抽出）。

### 3.2 模組↔表單（已證實，取代順序推定）

以事件參照投票：每筆參照的 desc 屬於哪個模組程序表，
該表單即屬該模組。結果與第六輪順序推定大體一致，但可證實
全域/BAS 模組在前（如 Four Seasons seg4–6 無票、seg7=frmMain；
Neural Ned seg4 無票、seg5=NEDMAIN；Bogle seg4 無票、
seg5=FontChange 起逐一對應）。例外：3DXWD XView 參照分散
seg7/8/9（該樣本 seg3 描述子表異常，見 §1.3），投票取 seg7，
信心較低，明標。

### 3.3 程序命名命中

- 事件參照 382 筆、相異程序 382 支（占全部程序 1,074 的
  35.6%）可定位為事件處理器。
- 其中 209 筆有控制項真名，可組「控制項_事件（推定）」名；
  173 筆為選單/未對到控制項名者（caption 多已抽出，
  選單控制項名對應未解）。
- 其餘程序（一般 Sub/Function、Form_Load 等表單事件）無參照
  記錄找到：表單本體事件不在表單串流頭段（88 表單掃描僅
  少數疑似假陽性），推定在 id2 或模組描述子相關表，未解。

## 4. 表單屬性格式

### 4.1 表單定義（已證實大綱）

```
FF CC 2B/2C 00 [count u8] [actual_len-5 u32] [field9 u16] [0000] [0D]
[表單屬性串流] [控制項記錄鏈] [選單/VBX/圖片區塊]
```

- count = 控制項/物件數，名稱清單總數 = count+1（88/88，第六輪）。
- 表單串流例（WinTriv CorrectForm）：
  `22 03 26 00 27 00 28 00 ff00 07"Correct" 05 <4×u32 幾何>
  19 01 00 42 00 23 ffffffff 24 05"Form2" 25 01 35..38 <幾何>`
  caption 為第一個 `ff00 len text`；`05` 後 4×u32 為
  Left/Top/Width/Height twips（推定，值域驗證）；
  `24 len text` 為內部名（Form2，與表單名 CorrectForm 不同）。
- field9 語意未解（第六輪觀察值域，本輪未定案）。

### 4.2 控制項記錄（已證實鏈結，串流 token 部分推定）

```
[01|03] [len u8] [00 00 00] [index u8] [00] [屬性串流 len-6 B]
記錄總長 = len+1，下一筆緊接；index 對名稱清單（1 起）
```

串流 token 型式（類別相關，推定）：

| 型式 | 意義 | 例 |
|---|---|---|
| `04 ff00 len text` | CommandButton caption | `04 ff00 03"End"` |
| `06 ff00 len text` | OptionButton caption | `06 ff00 07"Option1"` |
| `01 ff00 len text` | Label caption | `01 ff00 06"Great!"` |
| `04/05 <4×u16>` | 幾何 Left/Top/Width/Height twips | `04 7800 5802 c70b ef01` |
| `11 <u16>` / `12 <u16>` | TabIndex（Command/Option） | `11 0700` |
| `0c len text 00` | FontName | `0c 0d"MS Sans Serif"00` |
| `0b ff07 <u32>` | Timer Interval | `0b ff07 80070000` |
| `00 ff05 …` | PictureBox 圖片/幾何 | Ball Picture1/2 |
| `08 ff04 <4×u16>` | ListBox 幾何 | Ball List1 |
| `ff04 len text` / `ff09 len text` | VBX 類別名 | `ff04"Grid"`、`ff09"MMControl"` |
| `ff<event> <desc+1 u16>` | 事件處理器參照 | §3.1 |
| `13 ff03 len text … ff01 <desc+1>` | 選單 caption + Click 參照 | 3DXWD XView 選單 |

### 4.3 量化（88 表單）

- 表單 caption 85/88（96.6%）、表單幾何 78/88（88.6%）。
- 控制項記錄 854/1,522（56.1%）：分母 count 含控制項陣列元素
  （Hangem count 207、具名 47、記錄 21）、選單項
  （3DXWD XView count 80、標準記錄 20 + 選單記錄）、VBX 陣列
  （Double Match SoundFX MMControl 陣列）、圖片控制項等
  非標準記錄型式；以具名控制項為分母（VB2 473 + VB3 817 =
  1,290）記錄覆蓋 66.2%。未解析記錄型式列未解，不灌水。
- 已解析記錄中 caption 367、幾何 618、font 385。

## 5. 未解 / 推定清單

未解：
- heap 描述子定義來源：id2 串流如何定義每個 heap offset 的
  型別/初值/控制項對應（id2 後段 tagged 記錄格式未解析）；
  heap 物件 offset → 控制項真名（VB3 主要存取路徑）未對應。
- 屬性 ID（0xC000+n）→ 屬性名對照表；小方法 ID → 方法名。
- 表單本體事件（Load/Unload/Resize 等）參照位置；
  選單 caption → 選單控制項名對應。
- 控制項陣列/VBX/圖片記錄完整格式；field9、模組描述子
  w2/w7、程序描述子 w4/w5/w7 確切語意；seg3 額外描述子格式
  （§1.3 異常模組）。
- id2 全域表/Declare 記錄格式（承第六輪）。

推定（已標示）：事件名 Click/Timer、控制項類別分類、
幾何欄位序、模組 w5 = heap 大小、程序 w5 = 參數數、
w2 = 符號 heap offset、3DXWD XView 模組歸屬。

## 6. 整合建議（給第七輪整合線）

1. seg3 解析改用重定位定錨（reloc-38），模組描述子取表前 64B
   並驗證 w0/w13；異常模組明標。
2. operand 顯示改三層：真名（控制項索引且表單已證實）>
   身分名（`var_seg4_00a0`、`prop_08`、`ctl_3`）> 特殊標記；
   完成度第五元件建議分開報「真名率」與「身分對應率」，
   不混算。
3. 程序命名：事件參照命中的 382 支用「控制項_事件（推定）」，
   選單用 caption 推定；模組↔表單改事件投票，無票模組標
   全域/BAS 推定。
4. 表單解析：header/caption/幾何/控制項記錄鏈/事件參照
   可直接整合；串流 token 逐類別補齊前，屬性值只報已抽出者。
