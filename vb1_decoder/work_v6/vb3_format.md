# VB3（VBRUN300）容器／描述子／p-code 格式規格（任務 D）

- 日期：2026-12-28。只靜態分析，未執行任何樣本或 runtime。
- 原型：`proto_vb3.py`（唯讀重用 `vb1_decoder.NEFile`、`HandlerTable._simulate`；
  未修改 `vb1_decoder.py`／`vb1_gui.py`）。輸出彙總：`vb3_proto.json`。
- 樣本：`samples/vb3/` 8 支（NE import 實測 VBRUN300）；runtime
  `runtime/VBRUN300.DLL`（398,416 B，101 段，interpreter seg25 長 35,428，
  NEXT 樣式 `26 AD FF E0` 共 339 處）。
- 信心分級：**已證實**＝8 支樣本／handler 反組譯交叉驗證；**推定**＝證據支持但未定案；
  **未解**＝尚無足夠證據。推定不得當證實引用。

## 結論先行

1. VB3 容器骨架與 VB2 同構（seg1 stub／seg2 data／seg3 描述子／seg4 起每模組一
   code segment），差異在 RCDATA id 配置、魔數與 token 編號空間（interpreter
   handler 位址全移位）。VB1 的語意表不可沿用，必須分版（與 architecture.md 結論一致）。
2. 程序切分已完全定案：ENDPROC 對 `0E5E 0E5B` 為界，664/664 程序 token 串流
   精確對齊到程序尾，失步 0。對齊口徑 token 總數 128,527，相異 token 637。
3. 語意對照表（原型 `SEMANTICS`，127 個 token）覆蓋出現量 **95.18%**
   （122,331/128,527），超過 90% 目標；相異 token 口徑 127/637＝19.9%。
   其中部分為類別級推定（已逐項標明），精確助記符定案者約佔出現量八成（推定）。
4. 程序名本體不在 exe 內（全檔無 `_Click`／`_Load` 等事件名字串，seg3 無字串），
   直接還原率 **0%**；只能靠控制項名＋事件索引推定重建（未定案，見未解事項）。

## 1. Segment 佈局（8 支一致，已證實）

| 段 | 用途 | flags | 說明 |
|---|---|---|---|
| seg1 | stub | `0x1D50` | 25 B，entry CS:IP=1:16，尾 `9A FF FF 00 00 01 00 FF FF`（far call 佔位），重定位 2 筆 |
| seg2 | data | `0x0C11` | autodata=2，length 0、minalloc 2；NE heap `0x1000`、stack `0x5000`、SS=2 |
| seg3 | 描述子段 | `0x1D10` | 頭恆 `00 00 19 00 00 00 00 00 16 00 00 00 01 00 00 00`；含 NE 重定位表（flags & `0x100`，表緊跟段資料後，每筆 8 B：type、flags、off、target_seg、ord） |
| seg4+ | code | `0x1C10` | 每模組一段，內容即 p-code token 串流（自 offset 0 起無表頭），尾恆為 ENDPROC 對 |

- 模組數 ＝ seg3 重定位筆數 ＝ code segment 數（8 支全合）。
- 模組數 ≥ 表單數，多出者推定為 BAS 模組（Accordion 6 模組／4 表單、BCRYP 5／4、
  3DXWD 8／3、Noisy 6／5；其餘相等）。模組↔表單逐一對應未定案（順序不保證相同）。
- 空模組 code 長 16 B、1 程序（僅 init＋ENDPROC）。

## 2. RCDATA（已證實結構，未解欄位標明）

- 資源表含 id=0／len=0 幻影項（8 支全有，VB2 無）；id 跳過 3。
- **id1 專案資訊**：頭 `03 20 81 80`，含 .FRM／.BAS／.VBX／.DLL 檔案清單
  （NUL 結尾字串，記錄間有型別／旗標欄位，如 `46 0A 06 80 49 00 FF 01 50 C0 04`
  ＋檔名）；尾段為 `58 <idx> 00 00 <a> 00 <b> 00 7F/F7 00 00 00 00` 型記錄串
  （推定表單／控制項索引表，未解）。
- **id2 全域表**：表頭 word 欄位定案兩項——`+12`（word 6）＝ seg3 長度（8 支全合）；
  `+4` 與 `+14` 同值 X（約 `0x19DF`–`0x2FEF`，推定 runtime 全域描述子／資料區大小）。
  `+16`、+56 等未定案（+56 約為模組數+1～2）。本體含全域變數描述子、常數資料、
  Declare 記錄（DLL／函數名字串內嵌，如 MMSYSTEM.DLL／sndPlaySound、
  Kernel／GetPrivateProfileInt）；部分樣本中段有完全相同的循序整數陣列與表頭值，
  推定為標準範本區。完整記錄格式未解。
- **id4 起成對**：偶數 id 表單定義（`FF CC 2C 00` 開頭），奇數 id 名稱清單。
  - 表單定義：16 B 表頭（`+8` word 與控制項規模相關，推定描述子 offset；
    `+4` 推定雜湊／校驗，未解）＋屬性串流：`[prop_id byte][typed value]`，
    字串屬性樣式 `FF 00 <len><text>`（如 caption），可見 prop id
    `0x22/0x26/0x27/0x28` 等；其後控制項記錄（可見 `01 37 00 00 00 01 00 04
    FF 00 04 "Okay"` 類，`0x37` 推定 CommandButton 型別碼）與圖片資料。
    完整 prop 表與控制項記錄格式未解。
  - 名稱清單：Pascal 字串串列，首名為表單名、其餘為控制項名，偶有 `00` 分隔
    （推定控制項陣列索引標記）。原型已可解析；控制項數＝名稱數−1。

## 3. seg3 描述子段

佈局：表頭 112 B，其後描述子堆積區，含 64 B 全域記錄（offset 112、176 起，
`FFFD` 在 +2、`0FFE` 在 +4）、60 B 模組描述子、56 B 程序描述子，及模組間
其他描述子（控制項／全域變數，格式未解，間隔大小不一）。

### 模組定位（已證實）

seg3 每筆重定位指向某模組程序描述子表第一筆的 +2 欄位（code segment 參照，
type=2）；`table_start = reloc_off − 2`，模組描述子在 `table_start − 60`，
target_seg 即該模組 code segment。

### 程序描述子（56 B／筆）

筆數＝該模組程序數（含結尾哨兵、不含模組 init 程序 0；哨兵 `code_off`＝code
segment 長度）。程序 0 推定為模組 init／宣告程序，不在表內。

| offset | 意義 | 信心 |
|---|---|---|
| +0 | 下一程序（i+1）起點 code_off；+44 同值重複 | 已證實（與 ENDPROC 切分全合） |
| +2 | code segment word；首筆由 NE 重定位填入，後續筆初值遞增 56，推定 runtime 逐筆修正 | 已證實／推定 |
| +4 | 恆 `0x0FFE` | 已證實 |
| +6..+12 | 多為 `FFFF` | 已證實（觀察） |
| +14 | frame_or_locals 小整數（眾數 7、3、4、6），推定區域變數／frame 大小 | 推定 |
| +16 | 本程序起點 prev_code_off | 已證實 |
| +20 | 多為 22（506/657 筆），偶 24/26/28/30，推定參數區大小 | 推定 |
| +24 | symbol_off 逐筆遞增，差值眾數 15–18（與程序名長度相關，推定）；符號本體不在 exe 內 | 已證實／推定 |
| +28 | 多為 0，87 筆為 8（推定 Function 旗標） | 推定 |
| +30 | 多為 0，少數 1–7（推定參數個數） | 推定 |
| +32 | 多為 1 | 觀察 |
| +34 | 多為 `0x34`（540 筆），另 `0x234`、`0x634`，推定型別／旗標 | 推定 |
| +38 | 遞增的描述子堆積 offset | 觀察 |
| +40 | 常見 200、`0xB58`、`0x170` 等，未解 | 未解 |
| +42 | desc_off+21 類自參照（奇數） | 觀察 |
| +46 | 下一描述子相關值 | 推定 |
| +48 | 下一程序起點 −6（ENDPROC 位置 −2） | 已證實 |
| +50..+54 | 多為 `FFFF` | 觀察 |

### 模組描述子（60 B）

`+2=FFFD`、`+4=0FFE`、`+28` symbol_off、`+38` 多為 `0x34`、
`+42/+44/+46/+50` 為遞增描述子堆積 offset（`+46=+44+0x41`、`+50=+46+0x37`
常見）、`+52`＝模組 init 程序結束位置 −6。空模組 `+52=10`。

## 4. p-code token 串流（已證實）

- Token 為 2 B little-endian，值＝VBRUN300 interpreter seg25 內 handler offset；
  NEXT `26 AD FF E0`（`lodsw es:[si]; jmp ax`），SI 指向 operand 串流，
  ES 為 code segment。Token 有效範圍 < 35,428（`0x8A64`）。
- 程序切分：ENDPROC 對 `0E5E 0E5B`（bytes `5E 0E 5B 0E`）為界，下一程序緊接
  其後；每 code segment 恰以 ENDPROC 結尾。Handler：`0E5B: mov ax,9`；
  `0E5E: mov si,0xFFFF; jmp 8541`。對照 VB1 ENDPROC `135E 135B`，低位元組相同。
- **BOS（敘述邊界）**：描述字表區約 `0x48FD–0x494B`，入口為 `mov ax,imm`
  （imm 為 `0x400` 倍數、0 至 `0x3800`）鏈或其後 dec-timeslice 尾端
  `36 FF 0E 78 02; js 4911; NEXT`（VB1 dec 位址 `ss:0086`，VB3 為 `ss:0278`）。
  原型 `build_bos_set` 掃描：`48FD:3800, 4900:3400, 4903:3000, 4906:3000,
  4916:2800, 4919:2400, 491C:2000, 491F:2000, 492C:1800, 492F:1400,
  4932:1000, 4935:1000, 4942:0800, 4945:0400, 4948:0000, 494B:0000`。
  實測高頻 BOS：`4945、494B、4942、4935、492F、491F、4906、492C、491C`，
  operand 長度 0。另 `4965`（`add si,4; dec timeslice; NEXT`，operand 4 B，
  推定帶行號／錯誤處理資訊的敘述邊界）。
- **字串 token `389A`**（inline 記錄）：`[total u16][selfoff u16][len u16]
  [text][00][pad]`，`selfoff`＝token 在 segment 內 offset + 6（指向 len 欄位，
  多例證實），`total = 4 + ((len+2) & ~1)`，串流推進＝`4 + total`（自 token 起）。
  8 支共提取字串 1,762 個。
- **Operand 長度**：VB1 `_simulate`（lodsw +2、inc/dec si、add/sub si,imm、
  mov imm 描述字鏈跳過等）直接套用可處理大多數；模擬器看不到者以
  `OPLEN_OVERRIDE` 修正（每條附 handler 證據，見原型註解），主要類型：
  - 分支類（`mov si,es:[si]`，operand 為 code segment 內絕對標籤 offset）：
    `35FE:2`、`3500:2`、`34B7:2`、`1F3E:2`、`1F4A:2`、`0CF8:2`、`0D09:2`、
    描述字鏈入口 `3503/34FD/3518/34F7/34B4/35F5:2`。
  - 雙標籤／[slot][label] 類：`0D4D:4`、`0D39:4`、`1B37/1B3E:4`（FOR）、
    `1A7E:4`、`1C8A:4`（NEXT）、`1E08:4`、`1E0B:4`（Select Case 分派）。
  - 呼叫描述子類：`4B61:10`（5 words）、`4EC7/4EDD/4EB0:4`
    （call 49E0＋call 4EEA，lodsw＋add si,2）。
  - helper 內 lodsw 類：`6A72:4`、`6845:4`、`699D:4`、`7210:4`、`62A7:4`、
    `26C1:2`（模擬器在 call 處停，看不到其後 lodsw）。
  - 注意：大型資料程序（BCRYP 字典、3DXWD 題庫）早期曾被誤讀為 token 串流
    產生假高頻 token；修正後消失。頻率引用只用對齊程序口徑。
  - 低位址 token（< `0x0200`）除 `00CC/006A/007E` 等真呼叫 handler 外，
    多為 operand 誤讀（如 `0000/0001`）；上列 helper 類修正即為此。
    修正後殘餘 `0000` 13 次、`0001` 3 次，未解（量小，不影響對齊）。
- 對齊結果：**664/664 程序對齊，失步 0**（逐支見量化表）。
  （背景貪婪搜尋 operand 修正逾時無輸出；最終修正表全由 handler 反組譯定案，
  不依賴對齊率猜測。）

## 5. 語意對照（高頻 token，handler 反組譯）

完整表在原型 `SEMANTICS`（127 token，覆蓋出現量 95.18%）。要點：

- PUSH：`3834` push imm16（8,585）；小整數家族 `37E5`=0、`37ED`=1、`37F8`=2、
  `37FE`=3、`3804`=4、`380A`=5、`3810`=6、`3816`=7、`381C`=8、`3822`=9、
  `3828`=10、`383D`=−1、`37E2` push 0（描述字 E4h 入口）；`3791` fld1。
- 型別標記：`0EB0` push `0x8002`（4,384）、`11C3` push `0x8008`、`0F1C` push `0x8003`。
- LOAD：`4A6E` 描述子載入（5,393，push [desc+2],[desc]）、`4AA7` 全域版
  （經 `ss:1CFA`）、`2CA2/2CA5` Integer 區域載入、`2D21` 型別分派載入、
  `2BF3` 遠指標、`2B50/2B6C` 描述子 word/dword、`2A86` 全域 word、
  `2CED` Single 區域載入（flds）、`31FD` push 區域位址、`328B/32A1/32DE` 遠參照。
- STORE：`4C72` 賦值收尾（4,046，call 49EE 型別轉換後存入）、`4C09` 變體、
  `4A63` 僅轉換、`2ECC` 描述子 word、`2F38` 區域 Integer、`2D55` 全域 word。
- CALL：`00CC/006A/0609/050F/0481/024A/0425/007E` operand 4 B `[desc][desc]`
  呼叫／方法家族（合計約 9,700）；`4B61` 方法描述子（operand 10 B）；
  `3D47/74C9/75BC/760A` runtime thunk（推定）；`6A63/6A72` 字串運算（推定）；
  `1972/199D/2137/22E9/2314` frame／陣列運算（推定）。
- 分支／迴圈：`3500` IF_FALSE、`35FE` BRANCH、`34B7` 型別分派分支、
  `1B37` FOR、`0D4D` 雙標籤、`1F4A` 清錯誤後分支（Exit/End 類，推定）。
- 運算：`39CC` 比較 <、`396D/396A` 比較 =、`39E7` AND、`39F2` OR、
  `390B` 取負、`38D3` 加、`38E1` 減、`3958` Abs、`3B6E` faddp。
- 轉換：`1050/10A3` 型別分派、`4468` 布林化、`40DF/416A` Variant 運算表（推定）、
  `42FD` Variant 比較（推定）、`0E7B` Integer→Long（cwd）、`0E8B` Integer→Single（fild）。
- 標記：`35EC` 空敘述／標籤標記（推定，2,338 次，多在 BOS 之間）、
  `49CE` NOP（handler 即 NEXT）、`62E0/62DD/62A7` 敘述標記描述子（推定）、
  `65D9` 程序收尾清理（664 次，恆在 ENDPROC 前）。
- 未知 token 量化：相異 637 個中 510 個未入語意表，合計出現量 6,196
  （4.82%）；多為低頻 runtime 函數／型別變體。逐一反組譯可續補，
  但出現量覆蓋已達 95.18%，邊際效益低。

## 6. 量化表（8 支，原型實跑 2026-12-28）

| 樣本 | 大小 B | 模組 | 表單 | 控制項 | 程序對齊 | token | 相異 | 字串 | BOS 敘述 | 語意覆蓋% |
|---|---|---|---|---|---|---|---|---|---|---|
| ACCORD.EXE | 85,786 | 6 | 4 | 22 | 29/29 | 1,678 | 152 | 25 | 260 | 79.7 |
| BCRYP.EXE | 145,990 | 5 | 4 | 80 | 242/242 | 30,483 | 118 | 459 | 6,519 | 99.1 |
| BOGLE.EXE | 70,699 | 13 | 13 | 96 | 62/62 | 12,688 | 234 | 68 | 1,159 | 94.0 |
| 3DXWD.EXE | 233,027 | 8 | 3 | 89 | 141/141 | 60,071 | 429 | 527 | 9,498 | 95.3 |
| AMAZONS.EXE | 35,184 | 1 | 1 | 46 | 32/32 | 4,338 | 172 | 56 | 618 | 81.4 |
| NOISY.EXE | 146,799 | 6 | 5 | 92 | 63/63 | 7,675 | 198 | 259 | 1,156 | 91.8 |
| SWATM.EXE | 87,337 | 7 | 7 | 143 | 68/68 | 10,408 | 118 | 353 | 1,556 | 95.2 |
| WINTRIV.EXE | 26,415 | 7 | 7 | 68 | 27/27 | 1,186 | 74 | 15 | 272 | 95.2 |
| **合計** | | **53** | **44** | **636** | **664/664** | **128,527** | **637** | **1,762** | **21,038** | **95.18** |

- 常數範例（`3834` operand）：ACCORD 192,69,70,70,94；BOGLE 26,1000,64,1200；
  WINTRIV 5145,8145,100,350；SWATM 1000,30,30,30。
- 字串範例：ACCORD "Errors","Won","Lost"；BOGLE "linelist.txt","dicout3r.dic"；
  AMAZONS "amazonlm.dat"," The Game of The Amazons "；SWATM "&End Game","SWATM.INI"；
  WINTRIV "BIBLET.DAT"," Correct"," Wrong"。
- 程序名直接還原率：0/664（名稱本體不在 exe 內，見結論 4）。
- 表單名範例：WinTriv／WrongForm／CorrectForm／AboutBox；XView／Buffer／Message；
  Form1（Amazons，46 控制項）。

## 7. 與 VB1／VB2 異同

| 項目 | VB1 | VB2 | VB3 |
|---|---|---|---|
| 表單 RCDATA 魔數 | `23 CC 24 00` | `FF CC 2B 00` | `FF CC 2C 00` |
| 專案 RCDATA id1 頭 | `02 10 8B 4B` | `03 20 D9 6F` | `03 20 81 80` |
| RCDATA 配置 | （見 VB1 解碼器） | id3 起表單、id4 名稱 | id 跳過 3，id4 起表單、奇數 id 名稱；另有 id0 幻影項 |
| segment 佈局 | 不同（容器不相容） | seg1 stub／seg2 data／seg3 描述子／seg4+ code | 同 VB2 |
| seg3 頭 | — | `00 00 19 00…16 00` | 同 VB2 |
| 程序描述子 | — | 56 B／筆，`code_off/prev_code_off` 與 ENDPROC 切分全合（4 支實測 185/185） | 同 VB2 |
| ENDPROC | `135E 135B` | `0E5E 0E5B` | `0E5E 0E5B` |
| interpreter | vbrun100 seg 內 offset | VBRUN200 seg23，長 31,112，NEXT 332 | VBRUN300 seg25，長 35,428，NEXT 339 |
| BOS dec 入口 | dec `ss:0086` | `475C/4775/478B/47A1` | `4906/491F/4935/494B`（另 mov 鏈入口） |
| token 編號空間 | 與 VB2/VB3 皆不同 | 與 VB1/VB3 皆不同 | 與 VB1/VB2 皆不同 |

- VB2 快速對照（同原型邏輯）：ball-climber／double-match／four-seasons／hangem
  描述子對應 8/8、81/81、72/72、24/24 全合，證實 seg3 描述子格式 VB2/VB3 同構；
  差異僅 token 位址平移、魔數、RCDATA id 配置。VB2 語意表需另建（handler 位址不同）。
- alt 版 VBRUN300（394,384 B，37 段，interpreter seg10，段長同 35,428）：
  與主版 seg25 逐位元組比對僅 34 B 不同，全為 far call offset／段分組差異，
  token handler 位址相同——同一 token 空間，可共用語意表（已證實）。

## 8. 整合建議（VersionProfile 形狀，推定設計）

```python
VB3_PROFILE = {
  "runtime": "VBRUN300", "interp_seg_len": 35428,
  "form_magic": b"\xff\xcc\x2c\x00", "project_magic": b"\x03\x20\x81\x80",
  "rcdata": {"project": 1, "global": 2, "form_start": 4, "names": "form_id+1"},
  "segments": {"stub": 1, "data": 2, "descriptor": 3, "code_from": 4},
  "proc_desc_size": 56, "module_desc_size": 60,
  "endproc": (0x0E5E, 0x0E5B), "string_token": 0x389A,
  "bos_set": "build_bos_set(interp_code)",   # 描述字掃描產生，勿硬編
  "oplen_override": OPLEN_OVERRIDE,          # 見原型，每條附證據
  "semantics": SEMANTICS,                    # 127 token，出現量覆蓋 95.18%
}
```

- 可重用層：NE 解析、x86-16 指令長度、SI 推進模擬、seg3 重定位定錨、
  ENDPROC 切分、字串記錄解析、名稱清單解析。
- 必須分版：token 語意表、operand 修正表、BOS 集合、LOAD/STORE/CALL 家族位址。
- VB2 可共用容器／描述子解析，僅換 profile（魔數、RCDATA 起始 id、
  interpreter 段、BOS 掃描、語意表重建）。

## 9. 未解事項

1. 程序名還原：名稱本體不在 exe 內；控制項描述子→事件程序索引的對應未解，
   事件名（`_Click` 等）只能推定重建，一般程序名無從還原。
2. 模組↔表單逐一對應未定案（BAS 模組辨識、順序保證）。
3. 表單 RCDATA：prop id 表、控制項記錄完整格式、`+4/+8` 欄位未解。
4. RCDATA id2 本體記錄格式（全域變數／Declare／型別記錄）未解；
   id1 尾段索引表未解。
5. 程序描述子 +14/+20/+28/+30/+34/+40 欄位語意僅推定；
   參數／區域變數描述子本體（堆積區其他描述子）格式未解。
6. 語意表外 510 個相異 token（出現量 4.82%）未逐一定案；
   表內推定項（Variant 運算、runtime thunk、字串運算等）精確助記符未定案。
7. 殘餘低位址 token `0000`×13、`0001`×3 來源未解。
8. VB2 語意表未建（僅證實容器／描述子同構）。
