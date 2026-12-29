# VB 解碼器第二十五輪 B 路報告（Declare／屬性／VBX）

## 結論先行

- **Declare 逐引數型別**：VB2/VB3 全語料 99 支、池函式分母 **1,494**。核心簽名證實維持 **719/1,494 = 48.1%**（口徑不變）；新增逐引數型別完整（推定含入）**524/1,494 = 35.1%**，佔核心簽名 **524/719 = 72.9%**；嚴格口徑（僅證實／強推定位置）**308/1,494 = 20.6%**。呼叫點 **3,507** 處，寬度唯一解 **2,972 = 84.7%**、多解 94、無解 441。
- **屬性匯出**：同 8 支樣本，解析 props 分母 **5,310**（v24 為 5,294，VBX 串流走完使 +16），具名匯出 **4,924 = 92.73%**（v24 92.65%），定案率 **(4,924+385)/5,310 = 99.98%**（v24 99.40%），未解殘餘 **32 → 1**，遺失 **0**。
- **VBX Enabled/Visible**：同口徑 GUI 子集分母 **1,902** 個 VBX 控制項，未解 **79 → 43**（-36）；串流層 1,901 條未解 76 → 41。
- 未改主程式；只改 `work_v25/b_declare/vb1_decoder.py` 副本，另同步 GUI 副本的 `_fp_*` 段供整合（`vb1_gui.py` + `b_declare_gui_v25.patch`）。樣本／runtime／VBX 只靜態分析，未執行、未打包、未上傳。

## 1. Declare 逐引數型別／Alias

### 證據鏈（證實）

呼叫序列經 Spades27（VB3）、FS.EXE（VB2）、SWATM（VB3）逐位元組判讀定案：

```text
BOS
PUSH_0                    ; 回傳槽
... 引數依序 push ...
CALL_FRAME_PUSH/CALL_DESC [frame_bytes]
ARRAY/FRAME_OP 或 ARRAY_BOUNDS [offset] × n   ; 字串 fixup
CALL_PROC [nargs, slot]
```

- `frame_bytes` = 引數寬度和（證實：BitBlt frame=20、9 引數；GetPrivateProfileString frame=22、6 引數；sndPlaySound frame=6、2 引數）。
- fixup operand 為**反向 frame 佈局**偏移（末引數起點 0、首引數起點 `frame-width`），恰標字串實參起點（證實：GetPrivateProfileString 寬度 (4,4,4,4,2,4)，fixup [18,14,10,6,0]，Integer 引數在偏移 4 無 fixup；WinHelp (2,4,2,4)，fixup [6]）。
- push 指令類別限制寬度：int=2、long/string/addr/single=4、double=8、variant/far/unknown 依 frame 定案。VB2 對映：`CALL_DESC`=frame、`ARRAY_BOUNDS`=fixup、`DECLARE_FARCALL`/`DECLARE_ARG_FRAME`=字串轉換標記、`LOAD_LOCAL_VARIANT_ADDR` 為 temp 非引數。
- 求解器：寬度組須同時滿足總和=frame、字串 kind 必有 fixup、fixup 恰落在寬度 4 引數起點；**唯一解才採**。回傳槽落入 popped 列（缺一引數，669 處）試插所有位置，寬度＋字串位置仍唯一才採；缺引數的 variant temp 機制本身未完全證實，明標未解、不影響唯一解判讀。
- 已知 WinAPI 簽名（BitBlt=Integer×8+Long、CreatePen=(2,2,4)、MoveTo=(2,2,2) 等）僅作交叉驗證，來源層級為外部常識，**不作主要證據、不計入證實數**。

### 型別分級（證實／推定分開）

| 位置型別 | 分級 | 位置數 | 判準 |
|---|---|---:|---|
| Long | 證實 | 72 | Long push＋寬度 4 |
| Integer | 強推定 | 903 | 寬度 2＋值 push（Boolean 同寬未排除） |
| String | 推定 | 437 | 恆字串實參＋fixup（Any 傳字串未排除） |
| Any（混合實參） | 推定 | 33 | 同位置字串／非字串並存（ByVal String 傳 0& 未排除） |
| Any（ByRef） | 推定 | 57 | 恆位址／位址混合 push，ByRef 證實、UDT 型別名未解 |
| Long | 推定 | 29 | 寬度 4 非字串／位址（Single 未完全排除） |
| 未解 | 未解 | 4 | 寬度跨呼叫點衝突（QDialer WinHelp、WallpaperManager SetWindowPos 各 2 位置） |

逐引數位置分母：有唯一解呼叫點的 Declare 引數位置 **1,535**，具名型別 **1,474 = 96.0%**、ByRef Any 57、未解 4。Single/Double/Currency 位置在語料唯一解中為 **0**（程式已支援，不宣稱覆蓋）；`currency` kind 有 DWORD 載入誤標，寬度由 frame 定案（4=Long）。

### 量化（99 支 VB2/VB3，patched decoder 全量 analyze）

| 口徑 | VB2 | VB3 | 合計 |
|---|---|---|---|
| 樣本 | 48 | 51 | 99 |
| 池函式分母 | 430 | 1,064 | 1,494 |
| ext 描述子 | 461 | 1,076 | 1,537 |
| 核心簽名證實 | 303 (70.5%) | 416 (39.1%) | 719 (48.1%) |
| 型別完整（含推定） | 218 (50.7%) | 306 (28.8%) | 524 (35.1%) |
| 型別完整（嚴格） | 126 | 182 | 308 (20.6%) |
| 部分具型別 | 9 | 14 | 23 |
| 呼叫點／唯一解 | 1,512／1,128 | 1,995／1,844 | 3,507／2,972 (84.7%) |
| 呼叫點多解／無解 | 65／319 | 29／122 | 94／441 |

註：Zipit 首跑因 MhFileList variant 幾何槽改型別觸發 `_fp_anchored_geometry` 崩潰，已修（variant 幾何錨定＋四元組過濾）並重跑併入；99 支錯誤 0。

未實作跨樣本同名同 DLL 型別轉移：潛在可補 **169** 支（同名同 DLL 已有唯一型別簽名），衝突 54 支；屬推定層，建議整合輪決定是否入表並分開計數，本輪不灌入 524。

### Alias

- 池內每函式只有一個名稱，且 runtime 必須以此名解析匯出，故**池名為匯出名（強推定）**；`_lclose`/`_hread`/`_hwrite`/`lstrcpy` 等匯出式拼法為佐證（外部 VB/WinAPI 慣例，來源層級明標）。
- 若原碼用了 `Alias`，VB 端名未存於池／ext 描述子（Spades27 位元組搜尋無第二名稱字串），屬**未解**；簽名不捏造 `Alias "..."` 子句，證據欄明標。w12 區塊差偶有「含函式名長」吻合（23 例，Measures11 7 例連續）僅列未解異常，未證實名稱存於區塊，不作 Alias 證據。

## 2. 屬性真名殘餘定案

根因：v24 殘餘 32 主要為 Menu Shortcut 重複計數＋空白槽。

- **Menu prop8 = Shortcut 代碼**（證實：rodent uNew prop8=28=F2、uPause=29=F3、uIndex=27=F1，與 menu dict `shortcut_code` 逐一吻合）。menu 段已匯出 Shortcut 行者 prop8 計定案 `menu_shortcut_encoded`（26 例）；Shortcut 數值即 FRM 正規表示，改計具名匯出（原計註解）。
- **runtime propmap 空白槽**計定案推定 `internal_blank_slot`（2 例：CodeBreaker Form prop44/45=2，真名未解不捏造，原始值保留）。Menu prop7/8 已證空白槽可為設計屬性，為此分類依據。
- 唯一殘餘 1：WordsearchMania SSPanel prop40=1，MODEL 屬性表長 39、prop40 超出表外，真名未解（型別 u8 由整鏈走完定案，見 VBX 節）。

| 口徑（8 支同樣本） | v24 | v25 |
|---|---|---|
| 解析 props 分母 | 5,294 | 5,310 |
| 具名匯出 | 4,905 (92.65%) | 4,924 (92.73%) |
| 定案 props | 357 | 385 |
| 定案率 | 99.40% | 99.98% |
| 未解殘餘 | 32 | 1 |
| 遺失 | 0 | 0 |

分母 +16 為 VBX 型別表補齊後多解析出的 props（WordsearchMania 等），非口徑變更。

## 3. VBX Enabled/Visible 未解再攻

方法：38 支子集原始串流逐類試型別，**整鏈走完＋值域合理＋多例一致**才入表；主表走不完才試 variant（整鏈走完才採）。不以 pid 順序推定 EV 缺席（串流順序非遞增，已證）。

入表定案：

- 主表：SSRibbon16=u8（GroupAllowAllUp，4/4）、SSPanel40=u8（1/1）、ctCHECK8=u8（Visible 槽，1/1）、HMeter12/13=u16（PartsInControl/Complete=100/0）、MhState 2=geom8/9,11=u8/10=u16/12=bool/13=i32（2/2）、MDIChild13=i32/14-16=u8（2/2）、StatusBar2=color/3=geom8/10,18=u8/11=font（3/3）、TxtWnd13=u16（僅寬度，EV 對映仍無 MODEL）。
- Variant 更正：**Mh3dButn32-39=i16 偏移**（Picture/Caption Top/Left/Right/Bottom，值 -270..1350 twips；v24 pic 猜測錯誤）、40/41/42/50=pic、43-46/48/49=color（LabStats 9/10 走完）；Grid5/7=u8、48=u16（+4 例走完）；CGroupBox5=color（ForeColor，Register 3/3）；MhCommand3=color/4=geom8/20=u16/23,24=pic/25,28=bool（2/2）；MhFileList 全鏈型別（主表 27=geom8 為誤型，Zipit 3/3）。
- `_fp_anchored_geometry` 同步支援 variant 幾何槽並過濾非四元組值（修 Zipit 崩潰）。

量化：GUI 同口徑子集 38 支、分母 **1,902** 個 VBX 控制項、錯誤 0，EV 未解 **79 → 43**（`ev_after_v25.log`）；串流層分母 1,901 條、未解 76 → 41、parse 未走完 110 → 73（差 1 控制項為 GUI 合併計數，PicBtn 2 例不在串流集）。

仍未解 43（GUI 子集；串流層 41）主因：尾段資料陣列非屬性列（MListBox5、GRAPH3 Data、csPicture3、Grid5 餘例 prop0 尾）、無 MODEL（AniPushButton3、TxtWnd1、vsViewPort1 歧義）、稀疏類別型別表缺（vsPrinter2、MhTool2 pic payload 格式、Editor2、單例 11 類）。EV 槽位本身多已由 MODEL 定案，卡點是串流未走完不可判預設，不硬判。

## 整合注意

- `b_declare_v25.patch` 對 `work_v25/backup_v24_decoder.py`；`b_declare_gui_v25.patch` 為 GUI 副本 `_fp_*` 同步（型別表／variant／幾何錨定），整合時 GUI 須同步，否則 EV 量化與 decoder 不一致。
- Declare 新欄位：`arg_types`（逐引數 type/byval/width/grade/kinds/evidence）、`arg_types_evidence`、`signature_typed_complete(_strict)`、`alias_evidence`；totals 新增 `declare_typed_complete(_strict)`、`declare_partially_typed`、`declare_arg_positions(_typed/_byref_any)`、`declare_call_sites_tracked/solved_unique/multi/none`。核心簽名口徑與完成度權重未動。
- 驗證：Spades27 全量 analyze（BitBlt/GPPS/WPPS/GPPI/sndPlaySound/WinHelp/GetOpenFileName 簽名逐一核對）、99 支 census、8 支匯出量化、38 支 EV 子集串流層量化；既有 test suite 未跑（副本驗證範圍），整合輪建議跑 `test_decoder.py`/`test_samples.py`/`test_gui.py`。
