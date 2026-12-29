# VB 解碼器第二十三輪 D 路報告：Declare 簽名完整還原＋DLL/OCX/VBX 解碼

日期：2026-12-29。工作範圍：只改 `work_v23/d_declare/vb1_decoder_v23d.py`（v22 本體副本），根目錄本體未動。樣本/VBX/OCX/DLL 只靜態分析、絕不執行；不拆競品核心。

交付：`vb_decoder_v23_d.patch`（1,073 行，diff 對 v22 副本）、本報告、普查 `census_before.json`/`census_after.json`（147 支全語料修前/修後）。

## 結論摘要

| 項目 | 修前（v22） | 修後（v23 D） |
|---|---|---|
| 全語料 Declare 總數 | 1,973（VB1 489／VB2 417／VB3 1,067） | 同 1,973 |
| 完整簽名（證實級） | 0（無分級欄位；VB2/3 全註解保留） | **449**（全 VB1，489 的 91.8%） |
| 簽名行呈現（對應未驗證，不計完整） | VB2/3 0 | VB2 110＋VB3 134＝244 |
| VB1 Alias 復原 | 0（36 支 dll 解析失敗） | **36/36**，dll 缺失 36→0 |
| VB1 Function 判定 | 124（flags==0x02A1 單一判準） | 402（flags 低 nibble 回傳碼） |
| ext 描述子 nargs 已知 | 0/1,531 | 745/1,531（VB2 326/461、VB3 419/1,070） |
| 間接呼叫未解 | 324（VB2 161＋VB3 163） | **165**（VB2 56＋VB3 109） |
| VBX 解碼輸入 | 僅格式辨識 | CLI 直餵 `.vbx`，101 支去重語料 95 支解出 259 個 MODEL |
| OCX/DLL 解碼輸入 | 僅格式辨識 | CLI 直餵 `.ocx`/`.dll`，17 支 OCX type library 名稱表全解 |

誠實邊界先講：VB2/VB3 的「名稱↔ext 描述子」對應（既有 link=w23）本輪查到誤配反例（見下），所以 VB2/3 簽名行只呈現、不計完整、不進匯出真 Declare 行。競品宣稱 Declare 56/58 未實測，不宣稱超越；DLL/OCX 輸入由「僅辨識」進到「可解碼出報告」，但 VB5/6 本體與 type library 成員歸屬未解，明標。

## 1. Declare 簽名

### VB1（證實為主）

記錄格式（既有）：`3721|total|desc|flags|nargs|arg×8B|dll len-prefixed|pad`，arg=`[symoff][00][flag][typecode][extra]`。本輪新增解碼：

- **回傳型別＝flags 低 nibble**（同 ARG_TYPES 編碼：0=Sub、1=Integer、2=Long、3=Single、4=Double、5=Currency、6=String）。全語料分布：1→330、0→87、2→44、6→20、3→4、4→3、5→1。舊判準 `flags==0x02A1` 漏掉 0x2e1（148 支）、0x2a6、0x2e2 等，Function 由 124 更正為 402。證據等級：推定（強證據，rodent/VBDIAL/WINWIS 已知 API 逐一吻合，如 GetPrivateProfileInt 0x2e1=Integer、CheckSum 0x2a6=String、SendMessage 0x2e2=Long）；flags 高位 bits 語意未定，未硬猜。
- **ByVal＝arg flag bit4（0x10），清除＝ByRef**。全語料 arg flag 分布：144（0x90）427、18（0x12）420、16（0x10）108、128（0x80）98、2（0x02）68、0 1。已知 API 對照：GetWindowRect 的 lpRect（UDT）flag 0x80=ByRef、hWnd 0x90=ByVal，吻合。證據等級：推定（強證據）；0x12 與 0x90 兩種 ByVal 值的差異（疑 Public/Private 或模組別）未定，不宣稱。
- **Alias 格式破解**：Alias 形式為「入口名（無長度前綴可印字串）在前、dll len-prefixed 在後」。修前 36 支 dll 解析失敗全屬此型，修後 36/36 復原，例：`Declare Function PutFocus Lib "user" Alias "SetFocus" (...)`（VBDIAL）、`lclose Alias "_lclose" Lib "kernel"`（Rockford）、CodeBase 系列 `c4autoOpen Alias "v4auto_open" Lib "m4dll.dll"`（JREHomeInventory）。無 Alias 者記錄尾僅 1 byte pad/checksum（全語料尾分布驗證，Alias 候選誤判 0）。
- UDT 引數（typecode>8，全語料 21 例，如 type206/1328）型別名本體不在記錄內，呈現 `UDT_N（型別名未解）`，不計完整。
- 完整簽名定義（VB1）：名稱非 `Declare_desc*`、dll 已解、全部引數型別碼≤8 且引數名已解。449/489＝91.8%。未完整 40 支主因：引數名未解（全語料 93/1,122 引數名缺）與 UDT 型別。
- 偽 Basic（`render_pseudo`）每模組開頭新增 Declare 簽名行＋證據註解；專案匯出以 `signature_complete` 為閘門，完整者輸出真 Declare 行＋`[declare evidence]` 註解，未完整者維持註解保留。

範例（rodent，修後）：

```
Declare Function FldGet Lib "field100" (ByRef ctl, ByVal x As Integer, ByVal y As Integer) As Integer
Declare Function GetPrivateProfileInt Lib "kernel" (ByVal szApp As String, ByVal szKey As String, ByVal v As Integer, ByVal szFile As String) As Integer
Declare Sub WinHelp Lib "user" (ByVal hwnd As Integer, ByVal szApp As String, ByVal cmd As Integer, ByVal ulData As Any)
```

### VB2/VB3（部分，未驗證對應）

- ext 描述子 w6：低 byte 1=Sub、2=Function 且高 byte＝回傳型別碼（全語料 VB2：0x102→346、0x1→74、0x202→40、0x602→1；VB3：0x102→767、0x202→158、0x1→139、0x602→3、0x702→2、0x402→1；0x801 本輪語料未出現）。
- nargs 來自呼叫點 operand（直呼叫＋間接已解呼叫），frame bytes 來自呼叫前 `CALL_FRAME_PUSH`（6 token 內）。ext nargs 已知 0→745/1,531。nargs 本身可信：Spades27 真 BitBlt ext（無名）nargs=9、frame=20B、64 個呼叫點，與 WinAPI 9 引數吻合。
- **link=w23 名稱對應誤配反例**：Spades27 池函式 BitBlt（link=298）對到 w23=298 的 ext816，但該 ext 只有 1 引數、1 個呼叫點；真 BitBlt 是另一支無名 ext（9 引數）。CreatePen、GetPrivateProfileInt（對到 0 引數 ext）、GetPrivateProfileString（對到 2 引數 ext）同樣不吻合；w23 亦非唯一（Spades27 兩支 ext w23 同為 333）。結論：link=w23 不是可靠的名稱↔描述子鍵（語意未明，疑共用鍵空間巧合），既有 v22 對應（VB2 153、VB3 668）維持原樣不擴大，但本輪簽名不以此計完整。
- 因此 VB2/3 簽名行（244 支：名稱/Lib 池記錄＋Function/Sub/回傳 w6＋nargs 呼叫點＋引數名生成 argN/型別 Any）證據欄明標「名稱↔描述子 link=w23 對應未驗證（有誤配反例）」，`signature_complete=False`，匯出維持註解保留。逐引數型別/ByVal/Alias 未解（池無別名欄證據；frame bytes 只給總寬度）。
- w12 區塊差公式（22+8×nargs，NOISY 單模組實測）全語料驗證 ok49/bad34（41% 錯誤），**不採用**，僅以 `w12_nargs_guess` 欄位保留供對照，不入簽名。

## 2. VBX 解碼輸入

CLI：`vb1_decoder.py <file.vbx>` 直接出控制項類別報告（NE 匯出表、說明字串、imports、每控制項屬性/事件清單）。

格式（靜態逆向，證據鏈）：

- NE 匯出表（resident＋nonresident 名稱、entry table movable/fixed bundles）取 `VBGETMODELINFO`/`VBINITCC`/`VBTERMCC`/`*CTLPROC`，ordinal 0 為說明字串。
- `VBGetModelInfo` 機器碼型式：`cmp [bp+6]/bx,imm16`＋jae/jb＋`mov ax,imm16`（可鏈 cmp 0x200/0x300），逐版本值（0x100/0x200/0x300）模擬分支取資料段 offset；單一型式 `mov ax,imm; mov dx,ds`（首個 `b8 ffff` 為 DS 載入佔位，不取）。回傳指向 autodata segment 內 MODEL（34B，單控制項舊 CDK）或 MODELINFO（`{usVersion, far ptr to MODEL far-ptr array, NULL}`）。
- MODEL 34B/17 words：usVersion、fl、pctlproc、fsClassStyle、flWndStyle、cbCtlExtra、idBmpPalette、cpszDefClsName、cpszDefCtlName、cpszDefParentName、pproplist、peventlist、tail（ver300 w15=0，語意未定）。
- pproplist：near ptr 陣列 0 結尾；負值＝標準屬性 id；正值＝PROPINFO 16B（pszName、type_code/flags、field4、ib_data、default dword、enum_ptr、enum_max，enum 字串表一併解出）。屬性 type_code：1=String、2=Integer、3=Long、4=Boolean、5=Color、6=Enum、7=Single（推定）、12=Picture。
- peventlist：負值＝標準事件 id（-1 Click … -12 MouseUp，字母序證據，推定）；正值＝EVENTINFO 14B（pszName、cParams、cbParams、paramTypesPtr、paramNamesPtr），參數名/型別一併解出（如 `Click(Value As Integer)`）。
- 標準屬性 id 名稱分級：證實 -1 Name、-2 Index、-5 ForeColor、-6 Left、-10 Enabled、-11 Visible、-13 Caption、-20 TabIndex、-29 BorderStyle；推定 -3 Tag、-4 BackColor、-7 Top、-8 Width、-9 Height、-14..-19 字型群、-32 HelpContextID；未解 -12/-21/-22/-23/-25/-26/-39/-41/-42/-43（只報 std id）。
- 無 `VBGetModelInfo` 匯出者（VB1 世代僅 VBInitCC）以資料段 MODEL 掃描 fallback，明標推定。
- VBX 無獨立方法表：方法以屬性呈現（如 MMControl.Command），報告明標此邊界，不另造方法清單。

量化（全樹 `work_v*/**/*.VBX` 去重 101 支）：95 支解出 MODEL（94.1%），共 259 個控制項（v0x100→132、v0x200→70、v0x300→57；VBGetModelInfo 路徑 145、掃描 fallback 114），屬性合計 10,256、事件合計 2,297。未解 6 支：MUSCLE.VBX、NMHEN25.VBX（函式庫型 VBX，無控制項 MODEL，屬合理無）、CTTIPS.VBX、ANIBUTON.VBX、VBPLAY.VBX（原因未查）、BaseballStats 的 CMDIALOG.VBX（18,407 B 奇數大小，疑樣本損壞；其餘 CMDIALOG 副本皆可解）。

NE DLL 同路徑：`field100.dll` 解出 ClfFld100 控制項（掃描，推定）＋匯出表；`QCARD.DLL` 出匯出表（44 個匯出）並明標無 MODEL。

## 3. OCX/DLL（PE ActiveX）

CLI：`vb1_decoder.py <file.ocx|.dll>`（PE 優先，NE 走 VBX 路徑）。

- PE 解析（新增）：表頭/區段、import 表、export 表（名稱＋ordinal）、資源目錄樹。
- ActiveX 辨識：`DllRegisterServer`/`DllUnregisterServer`/`DllGetClassObject`/`DllCanUnloadNow` 匯出；VB 版本由 runtime import 判定（MSVBVM50=VB5、MSVBVM60=VB6、VB40032=VB4）。
- MSFT type library（資源 `TYPELIB` 或魔數掃描）：header（lcid、typeinfo 數、名稱表計數）、15 段 segment directory、seg7 名稱表（`[len][flags][hash][name pad4][dword][dword]`，flags=0x38 推定型別名）、seg8 字串表（help strings）、seg2 匯入 TLB 名（STDOLE2.TLB 等）。
- 量化：`~/workspace/vb6_decompiler/samples/` 17 支 OCX（唯讀）全數解出，名稱表筆數與表頭計數逐支相等（合計名稱 7,772、typeinfo 1,136），每支 4 個 ActiveX 匯出，VB5 5 支／VB6 12 支。
- 未解明標：VB5/6 OCX/DLL 本體（p-code/native）解碼不在本解碼器範圍；type library 成員（func/var）記錄與類別歸屬深層解析未實作（名稱表全列、歸屬未解）。

## 4. 間接呼叫未解 316 再攻

既有 `_vb23_id2_indirect_map` 只接受「模組恰有 1 個 id2 模板」。本輪改多模板投票：同一 (seg,slot) 在所有候選模板中指向同一已知描述子（proc 目標另驗 w7 高 byte＝nargs 或 2×nargs）才定案，模板間不一致維持未解。

全語料（147 支）：間接呼叫總數 6,333（VB2 2,717＋VB3 3,616），已解 6,009→6,168，未解 **324→165**（VB2 161→56、VB3 163→109），減少 159（49.1%）。註：v22 報告的「未解 316」為 126 支口徑，本輪 147 支口徑修前為 324，同口徑比較如上。投票定案屬推定（模板一致性證據），偽 Basic 註解維持「間接呼叫 id2 模板命中」標示。

連帶收益：間接已解呼叫點成為 ext nargs/frame 證據來源（見第 1 節，ext nargs 已知 745 支多數來自此路）。

## 回歸測試

- `test_decoder.py`（以副本模組注入執行）：253 PASS、1 FAIL。唯一 FAIL 為「FldDraw 簽名」精確字串比對，預期舊格式 `(ctl, x As Integer, ...)`，新格式含 ByVal/ByRef 屬本輪刻意變更，整合時需更新該測試期望值。
- 全語料普查修前/修後各 147 支、0 error；Declare 總數不變（1,973），無樣本退步為錯誤。
- CLI 煙霧測試：THREED.VBX（SSCheck 等控制項屬性/事件）、vbalSbar6.ocx（type library 76 名）、field100.dll、QCARD.DLL、rodent.exe 偽 Basic Declare 段皆正常輸出。

## 未解清單

1. VB2/VB3 名稱↔ext 描述子可靠對應鍵未找到（link=w23 有誤配反例）；逐引數型別/ByVal/Alias 未解。攻堅方向：ext w2/w12/w23 指向的 arg 資訊區定位、池記錄 link 真語意。
2. VB1 flags 高位 bits、arg flag 0x12 vs 0x90 差異、UDT 型別名、93 個引數名未解。
3. VBX 標準屬性 id -12/-21/-22/-23/-25/-26/-39/-41/-42/-43 名稱；PROPINFO field4/flags 位元語意；CTTIPS/ANIBUTON/VBPLAY 無 MODEL 原因。
4. OCX type library 成員記錄與類別歸屬；VB5/6 本體解碼（範圍外）。
5. 間接呼叫仍未解 165（無模板或模板不一致模組）。

## 競品對照更新（誠實判定）

- Declare：競品宣稱 56/58（未實測）。我方 VB1 完整簽名 449/489（91.8%，含 ByVal/回傳/Alias）；VB2/3 簽名行呈現 244/1,484 但對應未驗證，不計完整。此項由「部分」進步但 VB2/3 對應未解前不宣稱達競品宣稱水準。
- DLL/OCX/VBX 輸入：由「僅辨識」進到「CLI 直餵出解碼報告」（VBX 控制項屬性/事件、OCX type library 名稱層、NE/PE 匯出表）。VB5/6 本體與 typelib 成員歸屬未解，明標。
