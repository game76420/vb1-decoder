# VB 解碼器第九輪子任務 A：method／間接呼叫／frame／dispatch／Variant／family 長尾

研究＋可套用修補建議。未修改 `vb1_decoder.py` 主檔。樣本與
VBRUN200/300 只靜態分析（objdump 反組譯、位元組掃描），絕不執行。
推定不計 restored（Tier B 原則維持）。

## 結論先行

1. **method 引數模型已證實可修**：`ops[1]/2`＝引數區 word 數、
   `ops[3]`＝method id（VB3 部分 `0xC000+id`）、`ops[4]`＝實際供給
   引數數、`method_id = ops[0]//4 - 15`。現行渲染用 vtable offset
   當 id、把引數當物件，是錯的；VB3 後續 `CALL_FRAME[1]` 還會把
   method 表達式 pop 掉。修好不增 restored（多已計 restored），
   但修正確性。標準 method 名（AddItem/Show/Hide/Move…）只有強推定，
   runtime 無 method 名表，渲染應保留 `method_<id>`，推定名只作註解。
2. **間接呼叫有突破**：RCDATA id2 內有模組資料模板記錄
   `[30][module_desc_off][size][data]`（及 `[30][x][md][size]` 型），
   slot 為 data 內 offset、初值即描述子位址。以此解出
   **39/255 次**間接呼叫目標（KINGCORN seg6 全 7 slot、NOISY seg7
   全 4 slot 等）。其餘多為 BAS／全域模組，模板不在此記錄型內，
   仍未解；身分渲染 `indirect_<seg>_<slot>(args)` 可先行。
3. **Declare frame（VB3）整族可建模**：`1972/199D/6A63/6A72/67EA`
   皆為原地轉換／登記／清理，偽堆疊 identity；`6819`＝ADJ_SP 證實。
   模擬增益 VB3 **+196** 敘述（上界）。圖形 frame
   `2137/22E9/2314/2328/26C1` 堆疊效果證實、語意（Line/PSet）推定，
   Tier B，上界 +282。
4. **dispatch id 身分定案**：id19＝**Left$**、id24＝**Right$**
   （與第八輪推定相反，thunk 核心證實）、id38＝**String$(n, string)**
   （非 Asc）、id50＝Format$（樣本無 token，occ 0）。
   連同 Space$/String$(n,code)/LTrim$/Len/Mid$ 整族 Tier A，
   模擬增益 VB2 +21、VB3 +41（上界）。
5. **Variant 殘餘定案**：VB3 `4312`＝Or、`447A`＝`<>`、`449E`＝`<`、
   `44C2`＝`>`；VB2 對應 `42D8/42FC/4320`。另發現現行
   `4468 BOOL_COERCE` 其實是 Variant `=` 比較（pop2 push bool），
   渲染 `CBool(...)` 是錯的，應改 binop。增益 VB2 +20、VB3 +57。
6. **VB2 family 長尾**：partial 內相異 268 種（全體未建模 317 種，
   含 unknown；任務稱 284 為舊口徑）。單 token 最大 37 次；
   累積曲線：攻下前 10 種 +191、前 50 種 +745、前 100 種 +1,119
   敘述（上界，VB2 partial 共 1,702）。應以 handler 型態分族
   （dispatch stub／lods operand／mov-ax-imm 入口表）批量建模，
   不要逐 token 硬命名。

基線（現版第八輪，20 支，本輪 `collect.py` 實測）：
VB2 restored **5,397/7,099（76.0%）**、partial 1,702；
VB3 restored **17,406/20,651（84.3%）**、partial 3,245。
增益模擬口徑：partial 敘述所有壞 token 都在攻下集合內才計轉
restored（`gain_sim.py`，用 `records.json.gz`）；underflow／
間接呼叫等其他根因可能使實際增益低於上界，逐類註明。

---

## 1) method 引數／vtable 方法名

### 證據（證實）

VB2 `49B5`、VB3 `4B61` handler 同構，operand 5 words：

- `ops[0]`：vtable byte offset（載入 AX 後 `add bx,ax`）。
- `ops[1]`：物件 far ptr 距 SP 的 byte offset
  （`mov bx,es:[si]; add bx,sp; les bx,ss:[bx]`）。
  故 `ops[1]/2`＝物件上方引數區 word 數。
- `ops[2]`：固定 continuation，VB2 恆 `0x49AC`（184/184）、
  VB3 恆 `0x4B58`（288/288），浮點堆疊恢復入口。
- `ops[3]`：method id，與 ops0 完全相關：
  **`method_id = ops[0]//4 - 15`**。VB3 id 8/9/13 編碼為
  `0xC000+id`，其餘 plain；VB2 全 plain。0xC000+ 與回傳值型
  method 相關為推測，未證實；渲染正規化為 id 並保留原始編碼。
- `ops[4]`：lcall 前 push，＝實際供給引數數。證據：mid15
  省略引數（ADJ_SP 槽）ops4=0、供給時 ops4=1（VB2 39/27、
  VB3 7/52）；mid9 省略 0（10 例）／PUSH_2 時 1（3 例）；
  mid21 供給 2 個 Single、ADJ_SP[-8] 補其餘 2 槽，ops4=2；
  mid2 string 引數 ops4=1；mid22 Integer 引數 ops4=1；
  mid4/12/16/17/19 無引數 ops4=0。

堆疊佈局（典型序列）：
`BOS; PUSH_0; LOAD obj; DIM_LOCAL(_C); TYPE_DESC_78; [args...];
CALL_METHOD; LOCAL_CLEANUP[1]/CALL_FRAME[1]; TYPE_DESC_69`

- PUSH_0 在物件下方（疑 return/status slot）；物件 far ptr 2 words；
  引數在物件上方。ops1=0 無引數區、2＝1 word、6＝3 words
  （string far ptr＋ADJ_SP）、16＝8 words（Move 四 Single）。
- `ADJ_SP[-2]`（VB2 `5B19`；VB3 `6819` operand 65534）配置
  省略引數槽，現渲染 `frame_space`，method 引數中應丟棄。

現行錯誤：`CALL_RECORD/CALL_METHOD/CALL_FRAME/CALL_DESC` 共用分支
先 `obj=pop`（堆疊頂常是引數不是物件）、渲染
`obj.method_<ops[0]>(...)`（vtable offset 非 id、引數未知）；
VB3 `CALL_FRAME[1]` 再把 method 表達式 pop 掉渲染
`' frame cleanup`，呼叫遺失。method placeholder 敘述
VB2 261（計 restored 191，接近任務稱 189，口徑差）、VB3 3（0）。

### method id 分布與名稱（名稱皆推定，不計身分還原）

合併 VB2 occ 184、VB3 occ 288：

| id | occ VB2/VB3 | 引數型態 | 推定名 | 信心 |
|---|---|---|---|---|
| 2 | 19/9 | 1 string | AddItem | 強推定 |
| 3 | 0/6 | 1 Integer | Arrange 或 RemoveItem | 未定 |
| 4 | 38/138 | 無 | Refresh 或 Cls | 未定 |
| 8 | 0/9 | 省略、回傳 string、0xC008 | 自訂控制項類 | 未定 |
| 9 | 0/13 | 回傳 Integer、0xC009 | — | 未定 |
| 10 | 0/9 | ops1=6、ops4=1 | — | 未定 |
| 11 | 0/8 | ops1=4、ops4=1 | — | 未定 |
| 12 | 2/2 | 無 | — | 未定 |
| 13 | 0/16 | Integer 引數、回傳進 If、0xC00D | — | 未定 |
| 15 | 66/59 | 可選 1 引數 | Show [modal] | 強推定 |
| 16 | 24/6 | 無 | Hide | 推定 |
| 17 | 1/2 | 無（FS cmdPrint_Click） | PrintForm | 推定 |
| 18 | 0/1 | 無 | — | 未定 |
| 19 | 18/7 | 無 | SetFocus 或 Refresh | 未定 |
| 20 | 2/0 | 可選省略 | Drag 或 ZOrder | 未定 |
| 21 | 10/1 | 四 Single 區、供給 2 | Move left, top[, w, h] | 強推定 |
| 22 | 4/2 | Integer 0/1 | ZOrder 或 Drag | 未定 |

VBRUN200/300 內有屬性名表（Caption/Visible/Left/Top/Width/Height
等設計期表），**無 AddItem/Refresh/SetFocus 等 method 名表**；
自訂 VBX method 名不在 exe/runtime 內。故名稱只能靠 VB 語言清單
＋上下文推定，維持 Tier B。

附帶：VB2 `4875`／VB3 `4A23`（family/unknown，37/49 次）handler
`mov ax,0x30; jmp` 共同尾 pop 物件 far ptr、call method vtable
核心（VB2 `49CA`），即 vtable offset 0x30 無引數 method 呼叫；
前 token 多 LOAD_GLOBAL_STRING、後多 BOS。建模為
`obj.method_vt30()` 敘述呼叫，名稱未定。模擬增益 VB2 +32、
VB3 +48（上界）。

### 修補規格（整合者可直接實作）

1. 偽堆疊每 entry 追蹤 word width（平行 widths list；string/
   Variant/Single entry width 依既有型別標記，Integer=1、
   far ptr=2、Single=2、Variant=3 或依 PUSH_TYPE 標記）。
2. method token（VB2 `49B5`、VB3 `4B61`）：
   - 依 `ops[1]/2` words 從堆疊頂取引數區 entries；
   - 再取物件 entry；其下 PUSH_0 return slot 一併移除；
   - 丟棄引數區內 `frame_space`（省略槽）；
   - 只保留 `ops[4]` 個實際引數表達式（順序照堆疊由下而上）；
   - `mid = ops[3] & 0x3FFF`（0xC000+ 正規化，原始編碼可註解）；
   - push `obj.method_<mid>(arg1, ...)`；推定名以註解形式附
     （如 `obj.method_15(...)  ' 推定 Show`），不取代身分名。
3. method 後的 `CALL_FRAME[1]`（VB3）／`LOCAL_CLEANUP[1]`（VB2）
   是物件 temp 清理：**不得 pop method 回傳表達式**。以
   「前一 token 為 method」或 frame 標記區分一般 CALL_FRAME。
4. 回傳值保留在堆疊：mid8 後 PUSH_TYPE_8008（string）、mid9 後
   PUSH_TYPE_8002（Integer）、mid13 結果進 If；敘述型呼叫由既有
   call 丟棄邏輯處理。
5. `4875/4A23`：pop 物件、push/渲染 `obj.method_vt30()`。

### 增益與未解

- restored 增益 ≈0（VB2 191 敘述已計 restored）；價值在正確性
  （引數、物件、id 全對）與 VB3 呼叫遺失修復。
- 未解：0xC000+ 編碼確切語意；mid3/4/8–13/18–20/22 名稱；
  width 追蹤與既有型別標記的對齊需整合者實測 underflow 變化。

---

## 2) 間接呼叫目標對應

### 證據（證實）

- Handler：VB2 `55C0`、VB3 `62A7`：跳過 ops0（nargs，handler
  不讀、引數框已在堆疊；nargs 為推定但與直呼叫 w7 高 byte
  ＝2×nargs 97–99% 吻合，第七輪）、`lodsw` 取 ops1（slot）、
  `mov ax,[bx]` 讀 DS:slot 描述子位址，跳入與直呼叫共用本體
  （`ax&6` 選 segment table、`ax&~7` 描述子 offset、查
  `+0x0E & 0x20` 分派 p-code 程序／外部 Declare）。
  堆疊效果與直呼叫相同。
- 目標性質：多為 Declare，亦有跨模組 proc（DBLMATCH 無 declares
  仍有間接呼叫；FS seg4 slots 6–14 nargs 1–3 為本地函式型）。
  身分鍵為 `(module segment, slot)`，同 slot 值不同模組不同目標。
- **新突破（本輪）**：RCDATA id2 含模組資料模板記錄
  `[30][module_desc_off][size][data...]` 與
  `[30][x][module_desc_off][size][data...]` 兩型，data[0]=0、
  data[2]=30 為特徵；slot 為 data 內 offset，**初值即描述子
  位址**。全 20 支驗證（`id2_records2.py`）：間接呼叫
  **39/255 次**可解（相異 slot 層面：KINGCORN seg6 7/7、
  NOISY seg7 4/4、DBLMATCH seg5、NEDWORLD seg9 等），
  目標 kind（ext/proc）與 nargs 吻合：KINGCORN slot336→ext544
  （nargs9，BitBlt 型）、slot554→ext656（nargs4，mciSendString 型）。

### 未解

- 其餘 216 次多屬 BAS／全域模組（FS seg4/5/7、SWATM seg4
  slot108、ACCORD seg4–6、NOISY seg6 等），模板不在 type-30
  記錄內；已排除 seg3／全部 segment／全部 RCDATA 的共同基底
  直接初值（`indirect_blob.py`、`indirect_base.py`）。疑 loader
  依 symbol link 記錄填入，記錄格式未解。
- ext 描述子欄位 w12/w20/w23 與 slot 的公式未找到；
  Declare 池 link=w23 只覆蓋 17/64（第七輪）。

### 修補規格

1. 解析 id2 type-30 模板記錄（兩型，data[0]=0、data[2]=30 驗證），
   建 `(seg, slot) -> desc_off` 表；命中者比照直呼叫渲染真名
   （proc 名／Declare 名依既有 desc 對應），計 restored。
2. 未命中者渲染穩定身分 `indirect_<seg>_<slot>(args)`，
   引數依 nargs 與 arg frame 收集（不要只收連續 arg_ref）。
   是否計 restored 依 Tier 原則裁決：身分穩定但目標名未知，
   建議**不計**（比照 prop_id 身分與 Tier B）；sole 上界
   VB2 47、VB3 24 敘述。
3. nargs＋引數型態＋Declare 池的推定對應（如 SWATM slot108
   nargs6＋"SWATM.INI" 上下文＝GetPrivateProfileString）只作
   註解、Tier B，不計 restored，不可強行全對名。

### 增益

模板命中 39 次呼叫所在敘述中，sole 根因者才轉 restored；
以 sole 比例估約 VB2 +10～20、VB3 +5～10（估計，非模擬值；
整合後以 records 重跑為準）。身分渲染本身不增 restored。

---

## 3) Declare／圖形 frame 整族建模

### Declare frame（VB3，證實堆疊效果）

| token | mnemonic | handler 證據 | 偽堆疊 |
|---|---|---|---|
| `1972` | RUNTIME_CALL_FRAME | push SS/pop DS、bx=sp、far call 轉換、cx=0 時寫 type 0x14 於堆疊頂 | identity（引數原地轉換） |
| `199D` | ARRAY/FRAME_OP | operand=stack offset，取 far ptr 首 word，≠0x12 則 +2 寫回 | identity |
| `6A63` | STRING_OP | dispatch id31（字串登記/交換核心 seg49:8B36） | identity |
| `6A72` | STRING_OP_B | operand=[count,desc]，loop far call 清理字串引數 | identity（清理已登記引數，不 pop 表達式） |
| `67EA` | CALL_FRAME_PUSH | 依 proc 描述子算 frame 大小、登記引數 frame 邊界 `ss:[bx+4]=sp+operand` | identity／frame 標記（現碼當 CALL_FRAME pop 物件是錯的） |
| `6819` | （unknown） | `lods; add sp,ax` | ADJ_SP（operand 65534/65528＝-2/-8，frame_space 模型） |

典型序列（SWATM GetPrivateProfileString）：每 string 引數
`PUSH_STRING; STRING_OP[n]; RUNTIME_CALL_FRAME`，尾段
`CALL_FRAME_PUSH[22]; ARRAY/FRAME_OP[18][14][10][6][0];
CALL_PROC_C[6,108]; STRING_OP_B[4,0]`。
基線 reasons：RUNTIME_CALL_FRAME 159、ARRAY/FRAME_OP 159、
STRING_OP 162、STRING_OP_B 180，唯一根因多為 0，必須整族建模。
整族模擬增益 **VB3 +196**（上界；含間接呼叫敘述實際較低）。

VB2 對應（`1958` Declare frame、`544B` Print、`211B` Scale 等）
多在 family/unknown 內，本輪未逐一 dump 驗證，列未解；
reasons RUNTIME_STMT 86、ARG_FRAME 84、RUNTIME_FARCALL 63、
RUNTIME_CALL_C 51。`501E` RUNTIME_CALL_C（51 次）為多入口
runtime thunk 表（入口間隔 10 bytes、浮點堆疊保存/恢復），
上下文疑 MsgBox／runtime 函數，未定，不可直接命名。

### 圖形 frame（VB3，堆疊證實、語意推定 Tier B）

| token | 證據 | 偽堆疊 |
|---|---|---|
| `2137` VARIANT_FRAME_OP（417） | pop 物件 far ptr、sub sp,0x4C 建 frame、call 4B76（ax=0x24） | pop 物件、開圖形 frame 標記 |
| `22E9` RUNTIME_OP_10（295） | di=0x10、call 2214 | pop 座標對 (x,y) 存 frame 槽 0x10 |
| `2314` RUNTIME_OP_32（269） | di=0x32、call 2214 | pop 座標對存槽 0x32 |
| `2328`（unknown，18） | di=0x32、call 21C2 | 同上（型別變體） |
| `26C1` RUNTIME_OP_DESC84（284） | operand byte flag、ax=0x84、far call 繪圖核心 | pop 顏色/參數、關 frame、渲染敘述 |

座標入口族 step 10：di=0x10（`22E9/22F6/2300/230A`）與
di=0x32（`2314/231E/2328/2332`），call 目標 2214/2289/21C2/2260
為座標型別變體。典型序列：
`LOAD obj; TYPE_DESC_78; 2137; x; y; 22E9; x2; PUSH_0; 2328;
color; 26C1[0]`（Line 型）或單點型。
語意推定 Line/PSet/Scale，**Tier B 不計 restored**；
渲染 `obj.Line (x,y)-(x2,y2), color  ' 推定` 或中性
`graphics_stmt(obj, (x,y), (x2,y2), color)`。上界 +282。

### 修補規格

1. VB3 Declare 六 token 改 identity/ADJ_SP，不計 explicit reason；
   `67EA` 不得 pop；`6A72` 不得 pop 表達式。
2. 圖形五 token 建 frame 狀態機：2137 開 frame 存物件、
   22E9/2314/2328 存座標對、26C1 關 frame 渲染敘述；
   語意名明標推定。
3. VB2 對應族先 dump handler 再套用，不可直接移植 VB3 結論。

---

## 4) runtime dispatch id 19/24/38/50 身分

thunk 反組譯（VB2 seg48／VB3 seg49，兩版同構）＋token 上下文：

| id | token VB2/VB3 | occ | thunk 證據 | 身分 |
|---|---|---|---|---|
| 19 | `6820`/`756A` | 9/73 | 子字串核心 888D：start ax=0、length dx=n、lret 8 | **Left$(s, n) 證實** |
| 24 | `68A5`/`75EF` | 9/5 | start ax=len-n、length dx=n | **Right$(s, n) 證實** |
| 38 | `694C`/`7696` | 1/1 | 取 string 首字元 cl、alloc cx=n、rep stos al、lret 8（string＋Long） | **String$(n, string) 證實** |
| 50 | 無 token | 0/0 | sub sp,0x236 緩衝、格式字串複製、Variant 值＋format、型別表清理 | Format$(value, format) 推定（無樣本驗證） |

第八輪推定 id19/24 為 Right$ 族、id38 為 Asc，皆被 thunk 推翻。
鄰近 id 一併定案（同核心/同族）：

- id36 Space$（VB3 `7604` 92 次，al=0x20、lret 4）、
  id37 String$(n, charcode)（`7690` 1 次）、
  id21 LTrim$（`75F5` 64 次，repz scas 空白）、
  id30 RTrim$（`75FE` 1 次）、id9 Len（`7594` 20 次）、
  id10 Mid$（`75BC` 233 次，已建模）、id25 Rnd（種子 mul
  0x1490，樣本無 token）、id18 內部字串配置 helper
  （VB3 `32A1` 614 次，非使用者函數）、id45 Str$/CStr 推定
  （VB3 `760A` 114 次，Tier B）。
- token→id 對照全表見 `dispatch_map.json`（入口 stub 第一筆，
  VB2 53 種、VB3 57 種 dispatch token）。

修補規格：dispatch token 表新增
`756A/6820→Left$`、`75EF/68A5→Right$`、`7604/68BA→Space$`、
`7690/6946→String$`、`7696/694C→String$`、`75F5/6864/68AB→LTrim$`、
`75FE/68B4→RTrim$`、`7594/684A→Len`；pop 順序：引數由下而上
（string 在下、n 在上，n 經 INT_TO_LONG）。id50 無樣本 token，
只登記身分不建模。增益模擬 Tier A 整族 VB2 +21、VB3 +41；
Str$（Tier B）另 +13/+57 上界不計。

---

## 5) Variant Or/Xor/Not/比較 placeholder 殘餘

現版 rendered `variant_op` placeholder 為 0；殘餘是 unknown 入口
未建模。handler 區 byte pattern 全掃（兩版）：

### 比較族（helper 4415 VB3／427B VB2，jcc 定案）

| 運算子 | VB3 | occ | VB2 | occ | jcc 證據 |
|---|---|---|---|---|---|
| `=` | `4468` | 1434 | `42C6` | 149 | jne 跳過 dec |
| `<>` | `447A` | 12 | `42D8` | 9 | je 跳過 dec |
| `<=` | `448C` | 209 | `42EA` | 2 | ja 跳過 dec |
| `<` | `449E` | 26 | `42FC` | 9 | jb 跳過 inc |
| `>=` | `44B0` | 212 | `430E` | 3 | jae 跳過 inc |
| `>` | `44C2` | 34 | `4320` | 18 | ja 跳過 inc |

**重要修正**：VB3 `4468` 現 mnemonic `BOOL_COERCE`、identity
渲染 `CBool(...)`，實際是 Variant `=` 比較（上下文
`prop; PUSH_0; PUSH_TYPE_8002; 4468; BRANCH_TYPED`），
pop2 push bool。改 binop 後堆疊深度改變，整合者須重跑
underflow 統計；restored 數可能變動（正確性優先）。

### 邏輯族

| 運算子 | VB3 入口 | VB2 入口 | 證據 | 樣本 occ |
|---|---|---|---|---|
| And | `42FD` | `415C` | and 入堆疊 | VB3 629（已建模） |
| Or | `4312` | `4171` | or 入堆疊 | VB3 26 |
| Xor | `4293` | `40F5` | xor 入堆疊 | 0 |
| Eqv | `42A6` | `4107`（推定對應） | not 後 xor | 0 |
| Imp | `42E7` | `4138`（推定對應） | (Not a) Or b | 0 |
| Not | `42D3` | — | not 堆疊值 | 0 |

`42B4` 為 far call 型變體（疑 Imp 型別變體），未定。
VB2 邏輯入口 offset 由核心 byte pattern 推定，樣本 occ 0，
建模時明標。Float 比較 `=`/`<>` 入口本輪未驗，列未解。

修補規格：`4312→Or`、`447A→<>`、`449E→<`、`44C2→>`（VB3）、
`42D8→<>`、`42FC→<`、`4320→>`（VB2）改 binop pop2；
`4468` 改 `=` binop 並移除 CBool 渲染；Xor/Eqv/Imp/Not
登記入口（occ 0，通用規則）。增益 VB2 +20、VB3 +57（上界，
不含 4468 正確性修正）。

---

## 6) VB2 family 長尾逐類清

口徑：partial 敘述內 family 相異 **268** 種、unknown 38 種；
全體未建模（family＋unknown）317 種、occ 2,425（`classify.py`）。
任務稱 284 為舊口徑（第八輪全體或含盲測差異），報告以本輪實測為準。
VB3 unknown 相異 499 種、occ 4,705。

handler 入口型態分族（VB2 317 種）：

| 型態 | 種數 | 建模策略 |
|---|---|---|
| call 入口（含 dispatch stub 53 種） | 67 | dispatch id 表批量命名（Tier A/B 依 id 身分） |
| lods-operand | 64 | operand 語意＋共同尾分族（LOAD/STORE、ARRAY、PROP） |
| mov-ax-imm | 66 | 入口表型（ax=描述子/型別碼，跳共同尾），依 ax 值分族 |
| pop-ax／byte-59 等堆疊型 | ~25 | 堆疊效果逐族驗證 |
| FPU（byte-9B） | 9 | Single/Double 運算族 |
| 其他 | ~86 | 長尾，收益低 |

前列 token（partial 次數）與已知身分：
`4875`37 vtable method（§1）、`3A44`37 dispatch id148 浮點一元
（Int 推定）、`19DB`36 Rnd 推定、`35D5`35 dispatch id79
Variant frame、`5EF1`33、`10B5`32、`4CF0`31 索引屬性推定、
`5DE2/5E1B`31、`68C0`30 Str$ 推定、`4CD2`29 索引屬性、
`0E35`26、`1DF1/1DEE`26/24 For/Next Variant 推定、
`2108`35（unknown）Variant frame 對、`692D`28（unknown）
coerce 表入口、`6E0E`19、`4320`18 Variant `>`（§5 定案）、
`6A1C`18、`5B23`20 Single 存堆疊（VB3 `6823` 已整合）。

累積增益曲線（上界，`gain_sim.py`）：VB2 攻下前 10 種壞 token
+191、前 20 種 +357、前 50 種 +745、前 100 種 +1,119、
前 200 種 +1,446（partial 1,702）；VB3 前 10 種 +489、
前 50 種 +1,637、前 100 種 +2,290（partial 3,245）。
結論：前 50 種覆蓋約四成 partial，應以分族批量建模攻前段，
200 種以後邊際收益趨近於零，不逐 token 硬清。

修補規格（分族，非逐 token）：
1. dispatch stub 族：用 `dispatch_map.json` id 表，id 身分
   證實者 Tier A、推定者 Tier B，統一 pop/push 依 thunk lret。
2. mov-ax-imm 入口表族：ax 值即描述子/型別碼，依共同尾
   （BOS/PROP/COERCE）分族 identity 或 binop。
3. lods-operand 族：依 operand 語意（desc/slot/offset）與
   共同尾分族，參照 VB3 已建模對應 token 的堆疊效果，
   但須逐族 dump 驗證，不可直接移植。
4. 每族建模後重跑 records 模擬，推定族不計 restored。

未解：`5EF1/10B5/0E35/692D/6A1C` 等前列 token 身分；
VB2 Declare/Print/Scale frame 對應；family 268 種中
200 種以後長尾逐一身分（收益低，建議不攻）。

---

## 增益彙總（模擬上界，敘述數）

| 類別 | Tier | VB2 | VB3 |
|---|---|---|---|
| dispatch 字串族（Left/Right/Space/String/LTrim/Len） | A | +21 | +41 |
| Variant Or/比較 | A | +20 | +57 |
| Declare frame 整族 | A | —（未驗） | +196 |
| method vtable30（4875/4A23） | A（身分中性） | +32 | +48 |
| ADJ_SP 6819（已含 Declare 族） | A | — | （+32 單獨） |
| 間接呼叫模板命中 | A | 約 +10～20（估） | 約 +5～10（估） |
| method 引數模型 | A（正確性） | 0 | 0 |
| Str$ id45 | B 不計 | +13 | +57 |
| 圖形 frame | B 不計 | — | +282 |
| 間接身分渲染 | B 不計 | sole 47 | sole 24 |

Tier A 合計上界約 VB2 +83～93（76.0%→約 77.2%）、
VB3 +347～352（84.3%→約 86.0%）。實際值受 underflow、
跨敘述堆疊、4468 堆疊深度修正影響，整合後重跑為準。

## 產出檔案（work_v9/methods/）

- `report.md` 本報告
- `collect.py`／`baseline.json`／`records.json.gz` 基線盤點
- `handler_dump.py` handler/thunk 靜態反組譯工具
- `contexts.py`／`cache.pkl` 指令流上下文
- `dispatch_map.py`／`dispatch_map.json` token→dispatch id 全表
- `id2_records2.py`／`id2_records2.json`／`.txt` id2 模板與間接對應
- `id2_probe.py`、`id2_templates.py`、`indirect.py`、`indirect_base.py`、
  `indirect_blob.py` 間接呼叫排除性搜尋
- `classify.py`／`classify.json`／`.txt` family/unknown 分族
- `gain_sim.py`／`gain_sim.json` 增益模擬與累積曲線
