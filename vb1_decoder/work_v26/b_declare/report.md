# VB 解碼器第二十六輪 B 路報告（Declare／屬性／VBX）

## 結論先行

- **Declare 呼叫點寬度唯一解**：99 支 VB2/VB3、分母 **3,507**，
  **2,983（85.1%）→ 3,451（98.4%）**；多解 94→36、無解 430→20。
  VB2 1,139/1,512→**1,510/1,512**，VB3 1,844/1,995→**1,941/1,995**。
- **Declare 逐引數型別完整（本樣本證據，含推定）**：池分母
  **1,494**，525（35.1%）→ **576（38.6%）**；嚴格口徑
  308（20.6%）→ **324（21.7%）**；核心簽名維持 719（48.1%）。
  引數位置分母 1,539→1,832（更多 Declare 有唯一解呼叫點），
  具名型別 1,479→**1,729**、ByRef Any 56→103、寬度衝突未解
  4→**0**。
- **跨樣本型別轉移（推定層，分開計數）**：98 條表（≥2 donor
  樣本、無衝突）套用 **108** 支；typed+transfer
  **684/1,494 = 45.8%**。`signature_typed_complete` 本身不變，
  另設 `signature_typed_complete_transfer`／totals
  `declare_typed_complete_transfer`／`_with_transfer`。
- **VBX Enabled/Visible 未解**：同口徑 38 支子集、分母
  **1,902**，**43 → 27**（-16）；串流層分母 1,901、parse
  未走完 73→**56**。
- **屬性匯出**：同 8 支樣本、分母 **5,289**，具名
  4,903 = **92.70%**、定案率 99.98%、未解殘餘 **1**、遺失 0，
  與 v25 主程式基線相同（本輪 VBX 定案類別不在此 8 支內，
  不灌分）。殘餘 1 為 WordsearchMania SSPanel prop40=1，
  MODEL 表長 39、真名未解不捏造。
- 未改主程式；patch 在 `work_v26/b_declare/`：
  `b_declare_v26.patch`（decoder）＋`b_declare_gui_v26.patch`
  （GUI `_fp_*` 同步）。樣本／runtime／VBX 只靜態分析，未執行、
  未打包、未上傳。

註：v25 B 路報告 typed 524／unique 2,972 為整合前副本口徑；
本輪基線以 v25 整合後主程式重算（typed 525／unique 2,983），
分母與口徑不變。

## 1. Declare tracker 堆疊效果修正（證實）

根因：v25 tracker 多處堆疊效果與 pseudo 段／handler 證據不一致，
造成引數錯位、回傳槽被誤彈。逐項以原始指令序列＋frame/fixup
對照定案：

| 修正 | 證據 |
|---|---|
| `STORE_LOCAL_ADDR` 頂轉 `addr` 不彈（ByRef temp） | pseudo 段 `arg_ref(val)`；WinHelp dwData=0、VmxGet 兩 temp frame28=7×4 |
| `GET_PROP_DESC_C` 不彈物件 push variant | pseudo push width3；FS.EXE WinHelp hWnd 前無物件 push |
| `LOAD_ARRAY_ELEM*` 彈維度索引、尾綴定 kind（`_D`=addr） | pseudo 同判準；NED Stab_NED frame16 |
| `LOAD_FIELD*` 彈 base（頂為回傳槽不彈） | handler pop far ptr push field；ExtractIcon 字串引數 |
| `FARREF` 為位址非字串（FARCALL 才轉字串） | VmxFlush 無 fixup、Stab_NED 有 FARCALL+fixup |
| `STORE_*_VARIANT` 頂為回傳槽時物化 temp | sndplaysound frame6 fixup2 |
| `LOAD_LOCAL_STRING_DEREF` 為 int 2B | 陣列索引／ADD_INT 語境；CascadeChildWindows frame2、WinExec frame6=4+2 |
| `LEN_FN` kind `len` 寬 {2,4} | GetModuleFileName frame8=2+4+2、GetProfileString frame18 |
| `ARG_FRAME_STORE/_B` 頂轉 long | SendMessage frame10=2+2+2+4、WinHelp dwData=0 |
| `LOAD_PROP_REF` 彈索引、`RESOLVE_PROP_DESC` 彈物件 | pseudo 同判準；IconWorks／PrintLabel |
| `INIT_LOCAL_DESC` push variant temp | BioBase WinHelp frame12=2+4+2+4 |
| `RUNTIME_CALL_FRAME` 轉換含 addr/long far ptr | GetProfileString 欄位 far ptr |
| BOS 清 `pending_temp` | Createfont／textout／WinHelp 跨敘述 temp 殘留 |
| `RGB_FN` pop3 push Long、`ASC_FN` pop push int | handler 證實；CreateSolidBrush frame4 |
| binop 前綴 `LONG_/INT_` 型別 | SetWindowLong LONG_OR frame8 |

solver 放寬一項（證據支持）：**string kind 不必有 fixup**。
VB2 字串引數可無 cleanup fixup（VmxGet PUSH_STRING_LIT+
LOAD_LOCAL_VARIANT_ADDR frame28、VmxDelete LOAD_DESC_STRING_FAR
無 fixup）；fixup 仍須落在寬 4 引數起點，字串位置改由
fixup ∪ string-kind 聯集判定。寬度解仍須唯一才採。

剩餘未解 56 處主因：GetNearestColor variant/far 寬度歧義 27
（LOAD_DESC_C 寬度未定案，不硬判）、CreateFont typed/unknown
歧義、temp 機制殘餘（GPPS/WritePrivateProfileString 數例）、
ARG_FRAME_CALL_C 尾段。型別分級不變：Integer 強推定 1,054、
String 推定 521、Any 推定 150、Long 證實 81、Long 推定 26。

### Alias

維持未解明標，不捏造。池名為匯出名強推定；語料 1,494 支中
底線開頭匯出式拼法 10 支（`_lclose`/`_hread` 等）為佐證。
原碼若用 `Alias`，VB 端名未存於池／ext，本輪無新證據推翻。

## 2. 跨樣本型別轉移（推定）

表由 99 支語料靜態證據彙整（`gen_transfer.py`，來源
`quant_t3.json`）：同 (DLL 正規化、函式名小寫、nargs) 在
≥2 支不同樣本以呼叫端證據解出唯一型別簽名且無衝突者
98 條入表（衝突鍵 7 條排除；單 donor 潛在再 +48 支未入表，
保守不採）。套用守衛：nargs 相符、frame 已知時寬度和相符、
本樣本部分型別／字串位置不衝突、有呼叫點但無 frame 且無
部分證據可核對者不套用（如 PostMessage dwData 歧義）。
受贈者本身未解、必非 donor（leave-one-out 性質）；但量化
仍為同語料內測，揭露於此。轉移型別渲染進簽名，evidence
明標 donor 數與推定，`arg_types` 本樣本證據欄不被覆蓋，
另存 `arg_types_transfer`。

## 3. VBX 型別定案（整鏈走完）

方法同 v25：逐位元組判讀、整鏈走完＋值域合理＋多例一致才
入表；variant 僅主表走不完時試、整鏈走完才採。

- **csPicture** 主表：21/30/37/49/56/58/59/63=u8、
  40-43/48/50=i32（50 為 f32 1.0 位元組僅定寬）、52=u16，
  MultiLabel 3/3 走完至 ff 尾段。
- **GRAPH** 主表：35/37/40/41=u8（MODEL DrawMode 等）、
  81=`u16arr`（新型別：u16 count+count×u16，GraphData
  陣列）、107-117=u16；variant 80=u16。3/3 走完。
- **Grid** variant 擴充：17=u8 空白槽（主表 u16 誤讀致
  錯位）、49=u16、54=i32、0=u8 尾槽。子集 26/26 走完。
- **MListBox** variant：50=u8（52=u16 值 300/1560）、
  72=`str16`（新型別 u16 長度字串，欄寬表 "04.56"；主表
  str 誤讀留假 pid54）、78/81/85/95/102/104/107/108=u8。
  HebrewCalendar 5/5 走完。
- GUI 副本 `_fp_*` 同步（型別解析＋主表＋variant）。

EV 未解 43→27，剩餘主因：無 MODEL（AniPushButton3、
TxtWnd1、vsViewPort1）、圖片 payload 尾段（MhTool2、
PicBtn2、Mh3dButn1）、稀疏類別型別表缺（vsPrinter2、
Editor2、單例 14 類）。不硬判預設。

## 驗證

- patch 套用到 v25 主程式副本（`verify/`）：`patch -p1`
  兩檔成功、與工作副本 `cmp` 一致。
- `test_decoder.py` 254 PASS、`test_samples.py` 216 PASS、
  `test_gui.py` Xvfb 86 PASS（測試路徑 harness 調整指向
  主目錄樣本，import 指向 verify 副本）。Windows 真機未測。
- 量化腳本：`census_v26.py`（呼叫點）、`quant_declare.py`＋
  `aggregate_quant.py`（99 支）、`collect_ev.py`（EV 子集）、
  `quant_export.py`（8 支匯出）、`vbx_collect.py`（串流層）。
  基線檔 `quant_base.json`／`census_base.json`／`ev_base.json`，
  修改後 `quant_t4.json`／`census_t3.json`／`ev_t1.json`。

## 整合注意

- GUI 須同步 `b_declare_gui_v26.patch`，否則 EV 量化與
  decoder 不一致。
- 新增欄位：`arg_types_transfer`、
  `signature_typed_complete_transfer`、`transfer_donors`；
  totals 新增 `declare_typed_complete_transfer`、
  `declare_typed_complete_with_transfer`。核心簽名與
  typed_complete 口徑未動。
- 新增屬性型別 `u16arr`／`str16`：匯出端 `_exp_fmt_value`
  對 list 值回 comment 保留原始值（不遺失）；若整合輪要
  具名匯出 GraphData／欄寬表需另加格式化。
