# VB 解碼器第二十二輪整合報告（量化＋競品對照素材）

日期：2026-12-29。彙整來源：`a_desync_tierb/report.md`、`b_form/report.md`、
`c_blind/report.md`、`d_semantic/report.md`、`e_export/report.md`、
`quant_v22.json`／`quant_v22.log`（整合後主程式，SHA-256 `838b3a44…4074`，
147 支、errors 0），基線 `work_v21/integrate_report.md`＋`quant_v21.json`
（126 支）。樣本/runtime/VBX 只靜態分析、未執行；競品只學公開宣稱功能面，
未拆核心、未找破解，不宣稱超越未實測競品。數字皆引用上述檔案；
標「推導」者為同檔數字相減。

## 0. 結論先行：表面下降的誠實拆分（不可灌水）

主 31 支 restored **92.79% → 90.39%** 不是解碼退步，是口徑變嚴：

| 主31 | v21 | v22（quant_v22） | 分子Δ | 分母Δ |
|---|---|---|---:|---:|
| VB1（11 支） | 16,892/19,773＝85.43% | 15,686/19,773＝**79.33%** | **−1,206** | 0 |
| VB2（9 支） | 6,651/6,878＝96.70% | 6,711/6,883＝97.50% | +60 | +5 |
| VB3（11 支） | 19,632/19,881＝98.75% | 19,671/19,882＝98.94% | +39 | +1 |
| 合計 | 43,175/46,532＝92.79% | 42,068/46,538＝**90.39%** | −1,107 | +6 |

- **VB1 −1,206 全為 epilogue 重分類**（A 路 §3）：token 0x3FD6 經 handler
  證實是程序尾清理、非來源 Return/Exit，改 comment-only 渲染；分母不變、
  分子移出 restored。把 1,206 加回即逐位回到 v21 的 16,892，VB1 真實
  解碼能力零退步；strict exec 分母原已排除此類、不受影響。
- **VB2/VB3 是真增益**：合計分子 +99、分母僅 +6（FOR_LONG 等 operand
  修正露出敘述），VB2 96.70→97.50%、VB3 98.75→98.94%。
- 若維持 v21 舊口徑（epilogue 計 restored），主31 為
  (42,068+1,206)/46,538＝92.99%，高於 v21 的 92.79%（推導）。新口徑
  90.39% 較誠實，兩口徑並列揭露，不擇高宣稱。

全 126 支同理：212,090/235,488＝90.06%（desync 4）→
212,157/237,519＝**89.32%（desync 0）**。分子實際 **+67**，百分比下降
來自兩項非退步因素：(1) VB1 epilogue 移出 −4,272（A 路全126 口徑）；
(2) desync/FOR_LONG 恢復使分母露出 **+2,031**（WMM +1,675 等，
新露出的敘述本就較難）。舊口徑換算 (212,157+4,272)/237,519＝91.12%
（推導）。逐版（all126 VB 數由 quant_v22 all147−blind21 推導）：

| 全126 | v21 | v22 | 分子Δ | 分母Δ | desync |
|---|---|---|---:|---:|---|
| VB1（41 支） | 61,391/71,618＝85.72% | 57,119/71,618＝79.76% | −4,272 | 0 | 0→0 |
| VB2（41 支） | 69,648/75,790＝91.90% | 72,672/77,564＝93.69% | +3,024 | +1,774 | 1→0 |
| VB3（44 支） | 81,051/88,080＝92.02% | 82,366/88,337＝93.24% | +1,315 | +257 | 3→0 |

即 VB2/VB3 分子合計 +4,339（A 路副本 +4,037，整合其餘路再 +302），
被 VB1 口徑收緊 −4,272 幾乎抵銷，淨 +67。**真退步：無**（各組分子
下降者皆可歸因 epilogue，見 §1 逐組表註）。

## 1. 全功能對照表

### 1.1 偽 Basic restored 逐組 v21→v22（同口徑，quant_v21→quant_v22）

| 組 | v21 | v22 | desync v21→v22 | 判讀 |
|---|---|---|---|---|
| main31（31） | 43,175/46,532＝92.79% | 42,068/46,538＝90.39% | 0→0 | epilogue −1,206；VB23 +99 |
| blind_new（4） | 12,797/13,377＝95.66% | 12,976/13,460＝96.40% | 1→0 | 真增益 +179 |
| blind_old（4） | 2,243/2,347＝95.57% | 2,251/2,347＝95.91% | 0→0 | +8 |
| v15new9（9） | 32,871/37,207＝88.35% | 32,807/37,229＝88.12% | 0→0 | 分子 −64，epilogue 抵銷 VB23 增益 |
| v16fresh（35） | 65,946/73,176＝90.12% | 67,225/75,072＝89.55% | 3→0 | 分子 +1,279、分母露出 +1,896，% 降屬分母效應 |
| v16nonfresh（9） | 7,390/8,130＝90.90% | 7,415/8,144＝91.05% | 0→0 | +25 |
| v20blind34（34） | 47,668/54,719＝87.11% | 47,415/54,729＝86.64% | 0→0 | 分子 −253，epilogue 主因（A 路副本 47,316，整合 +99） |
| all92（92） | 164,422/180,769＝90.96% | 164,742/182,790＝90.13% | 4→0 | 分子 +320、分母 +2,021 |
| all126（126） | 212,090/235,488＝90.06% | 212,157/237,519＝89.32% | 4→0 | 見 §0 |
| v22blind21（21，新） | 47,641/54,403＝87.57%（v21 本體盲測） | 51,747/57,236＝90.41% | 5→0 | 見 §1.5 |
| all147（147） | —（v21 無此組） | 263,904/294,755＝89.53% | —→0 | 126＋新盲測 21 |

### 1.2 Desync（A 路＋C 路）

- 既有 126 支：**4 → 0**，逐支根因定案：WindowsMailManager VB2 0x6231
  operand 5→4（LOCAL_CLEANUP_B）；FontMonster VB3 FOR_LONG 0x1A8F
  operand 2→4（VB2 同族 0x1A75/0x1A8C 6→4）；Infothek VB3 0x1F6D
  可變長跳表（On expr GoTo，新增 jumptable operand 種類）；FontMonster
  seg4 非 code 段（flags 0x1D10，862 段僅此 1 例）排除假程序。
  程序切分 16,239/16,243＝99.98% → 16,385/16,385＝100%。
- 新盲測 21 支：v21 本體 desync **5/3,342 程序 → 整合後 0**
  （0x1A8F、0x6881、0x6934、VB2 0x0CBD operand override；
  0x6934/0x0CBD 語意未定案明標 GUESS、不計 restored）。
- 147 支整合量化 desync 全 0。

### 1.3 Tier B 定案升級（A 路，全126）

GUESS token occ **8,828（221 distinct）→ 4,674（160 distinct）**；
unknown 932→887。定案類別（handler 本體／dispatch thunk／跨版本同 id
證據，step 渲染同步補齊）：Print Tab 484、Print 空字串分號 504、
Print 字串分號 425、Print # 設定 541、On Error GoTo（VB3）380、
field 字串 load/store 761*/377（*含 FOR_LONG 假 token 93 例修正後消失）、
Input # 變數 146、Date$/Time$ 60、DateSerial/TimeSerial 44、
MkDir/RmDir 32、Loc/FileDateTime/VarType 35、Atn/Cos/Exp/Log/Sin/Tan 137、
Currency Abs/Neg/Sub/Mul 13、Kill/EOF/Now 254（occ 為 v21 census）。
另 SGN_FN 誤名更正為 Single 比較 FCMP_EQ_B/NE_B，
expr_operand_lost 1,045→990、restored +47。
維持推定（證據不足）：GET_PROP_FIELD 492、FORMAT_VARIANT 434、
TABLE_DISPATCH 362、STR_REGISTER 353、OBJECT_ASSIGN 210 等（A 路 §2）。
MMControl/CommonDialog 版本變體 fallback：MissileMaster MMControl
0/11→11/11 parse_ok、SoundStage CommonDialog variant parse_ok，
props 明標 VARIANT；表單 controls parse_ok 20,746→20,762/21,023＝98.76%。

A 路全功能盤點（全126，metrics126 同口徑 v21→v22a 副本；整合後
restored 再 +302，見 §0）：token 語意命名 known 99.94%（precise
1,498,817→1,513,155）；型別/BOS 分類 396,361/396,382＝99.99%；
描述子 slot_named 99.55%、真名 slot_true_named 0.67%→0.78%
（真名本體多不在 exe）；呼叫對應 18,198/18,545＝98.13% →
18,446/18,762＝98.32%（間接已解 4,417/4,722、未解 316）；
Declare 池函式/名稱/link 1,190/1,190/438 不變；事件名
3,347/5,557＝60.2% → 3,348/5,569＝60.1%（event_ff 未命名 2,221）；
結構化 If 78.9%→79.3%、Select chains 1,641→1,677、For/Do/While
配對 3,518/415/273 → 3,557/424/303；常數/字串提取
form_strings 47,068→47,072、scalar 25,077→25,081（截斷上限明標）。

### 1.4 表單九維度／重疊／溢出（B 路副本，同口徑）

| 指標 | v21 | v22 | 判讀 |
|---|---|---|---|
| 九維度等權證實/覆蓋（92 支） | 48.61/99.91 | 48.61/99.91 | 不退步（measure_preview 重跑） |
| 重疊對（92 支） | 2,090 | **2,062**（排除祖孫 881→853） | 主體為口徑假象/設計疊放（祖孫 1,209、容器 330、裝飾 261、透明標籤 101、Line/Shape 86、疊頁 13、互動候選 60 設計）；真 bug＝runtime 不可見控制項照繪，修後移出（92 支 −17、126 支 −68） |
| 重疊對（126 支） | 2,938 | **2,903**（排除祖孫 1,449→1,418） | 同上 |
| 文字溢出（92 支，換行感知） | 223/6,271＝3.56% | **220/6,264＝3.51%** | 降幅來自 vsInForm 假幾何移出，不調模型灌水；主體為設計裁切（BioBase 窄勾選框等） |
| 文字溢出（126 支） | 312/9,547＝3.27% | **309/9,540＝3.24%** | 同上；另修窄框 caption 繪製溢出 92 例→0 |
| VBX EV 未解實例（126 支 2,639 個） | 274 | **112** | 補槽 7 類＋證實無 EV 7 類；剩多為串流未走完 |
| clean drawn（92 支） | 9,948 | 9,931 | −17 非視覺控制項 |

對齊證實並實作：SSPanel 九宮格（327 例位置修正）、SSFrame 置中
（50 例）、ctCHECK/SSCheck/SSOption 右置方框、BL3DPush；
VBX 外觀分支補 21 類＋SSRibbon 按下態（85 個）。截圖 6 張逐張
（biobase/qdialer/hebrew v21 vs v22）。

### 1.5 新盲測 21 支（C 路；VB1/VB2/VB3 各 7，遊戲10/應用5/工具6）

全部 NE import 驗版本、exe SHA-256 不在既有 369 個 hash 盤點內。

| 群組 | v21 本體盲測 | C 路副本修後 | 整合後（quant_v22） |
|---|---|---|---|
| VB1（7） | 5,843/6,770＝86.31%，desync 0 | 同左 | 5,507/6,770＝81.34%（epilogue −336，推導） |
| VB2（7） | 18,179/20,291＝89.59%，desync 1 | 18,885/20,755＝90.99% | 19,268/20,775＝92.75% |
| VB3（7） | 23,619/27,342＝86.38%，desync 4 | 26,418/29,691＝88.98% | 26,972/29,691＝90.84% |
| 合計 | 47,641/54,403＝87.57%，desync 5 | 51,146/57,216＝89.39%，desync 0 | **51,747/57,236＝90.41%，desync 0** |

表單九維度（C 路副本，metric v4）：等權 proven 47.90%→48.73%、
coverage 99.62%→99.90%；座標 proven 96.92%→99.73%；
parse_error 92→7（皆單例）。通用修法：ComboBox 空 Text 序列化
一般化（36 串流，試解析守衛）、新 VBX 文法登錄
（Mh3dLabel/MhTimer/ToolButton MODEL 證實；FXLabel/FXImage 整鏈
判讀推定明標）、標準類別屬性補登。回歸：主31 code 層 C 路單獨
43,175/46,532 → 43,176/46,533（92.79% 不變），表單層全相同；
完整 126 支回歸由整合 quant_v22 覆蓋（desync 0、errors 0）。

### 1.6 語意抽查（D 路，seed 20270112，同 v21 口徑）

口徑：restored 子集內身分名可接受率，**不是語意正確率**；
抽的是 v21 輸出（pools 與 v21 逐項相同）。

| 組 | n | 加權可接受 | 未加權 | Wilson 95% CI | v21 對照 |
|---|---:|---:|---|---|---|
| VB2 | 108 | 99.34% | 107/108 | 94.9–99.8% | VB2 100% |
| VB3 | 102 | 100% | 102/102 | 96.4–100% | VB3 99.55% |
| VB2+VB3 | 210 | **99.85%** | 209/210 | 97.4–99.9% | 99.66%，CI 重疊，不宣稱進步/退步 |
| VB1 舊母體 | 36 | 74.73% | 30/36 | 68.1–92.1% | 逐位相同 |
| VB1 新母體（註解移出） | 34 | 87.48% | 30/34 | 73.4–95.3% | 逐位相同 |

錯誤：VB2 唯一新形狀 E_BARE_FRAGMENT_END_STMT（Icicle End 誤呈
堆疊殘留；全池裸片段 restored 僅 2 句）；VB3 0 錯（v21 resid=1
Sgn 形狀抽樣未命中、全池 11 句仍在）；VB1 return_exit 4/4 再現。
D 路 patch 副本（20 支）：26,283→26,299/26,759（+16）＝End 建模
+17、Select Case 頭建模 +10、Sgn resid1 誠實降級 −11、裸片段
守衛 0（兜底），建模增與守衛降分開揭露。整合後主31 VB2+VB3
26,382/26,765＝98.57%（quant_v22 推導；含 A 路 Tier B 增益）。

### 1.7 專案匯出／格式掃描（E 路，新增功能面）

- 專案匯出 CLI `--export-project`：VB2/VB3 `.MAK`＋文字 `.FRM`
  （VERSION 2.00）＋`.FRX`＋`.BAS`；VB1 VB6 格式 `.vbp`＋`.frm`
  （VERSION 5.00）＋`.frx`＋`.bas`。生成名/推定/未解以 ASCII 註解
  明標（`[generated-name]`/`[inferred]`/`[unresolved]` 等）。
- 量化（8 支：主31 各版 1＋盲測 5）：65 表單、892 控制項、
  解析屬性 5,242，真名匯出 4,376＝83.5%（嚴格 propmap 真名
  4,036＝77.0%，含 VBX 推定名 340）、註解保留 866＝16.5%、
  **遺失 0**、程序寫入 608/608、圖片 177 張/641,946 B；
  FRM 回讀控制項數全吻合、未閉合區塊 0、FRX offset 全在範圍。
  口徑：分母＝已解析屬性，匯出 100% 只證明不遺失已解析值，
  不證明解析涵蓋全部設計屬性，**不可與競品 99.9% 直接比**。
- 散裝二進位 .FRM 轉文字：魔數 VB1 `23cc`/VB2 `ffcc2b00`/
  VB3 `ffcc2c00` 偵測＋自動轉換；以 exe 表單段切出驗證
  （VB1 30 控制項、VB3 4 控制項，遺失 0、回讀吻合）；
  真散裝檔（IDE 存檔）未實測明標。
- 格式掃描器 CLI `--scan`：NE/PE/ELF/MZ/文字與二進位 FRM、
  VB 版本（VBRUN100/200/300、MSVBVM50/60、VB40016/32）、
  p-code、非 VB、UPX 特徵、DLL/VBX/OCX、runtime 本體；
  準確率 **138/138**（語料 126 版本+p-code 全對＋非 VB 6/6＋
  VBX 3/3＋runtime 3/3；合成 UPX 表頭偵測正確，明標合成）。
- 復原報告：每次匯出附 `復原報告.md`＋`export_stats.json`
  （真名/生成/註解/遺失逐項計數）。
- UPX：僅偵測、**解包未實作**（UPX 不封裝 NE，VB1-3 不會是 UPX；
  競品解包應針對 VB5/6 PE；技術路徑 NRV2B＋import 重建已評估）。

## 2. 競品 VB Source Code Recovery 宣稱逐項對照

競品數字為公開宣稱、未實測；我方為本輪實測。判定：做到／部分／差距。

| # | 競品宣稱 | 我方 v22 實測 | 判定 |
|---|---|---|---|
| 1 | VB2/VB3 匯出 .MAK＋文字.FRM＋.FRX＋.BAS，VB3 可開 | 同組合已匯出（8 支驗證、回讀吻合）；IDE 可開未實測（FRX 原始 payload 非 StdPicture 序列化、MAK 無 VBX Reference 行） | **部分**（匯出做到，IDE 可開差距） |
| 2 | VB1 匯出 VB6 .vbp/.frm/.frx/.bas | 同組合已匯出；IDE 可開同上未實測 | **部分** |
| 3 | 屬性值 99.9% | 已解析屬性匯出 100%（真名 83.5%/嚴格 77.0%、註解保留 16.5%、遺失 0）；分母不同不可比 | **部分**（不可直接比，不宣稱達 99.9%） |
| 4 | 敘述發出 98.1% | 程序寫入 608/608（8 支）；敘述 restored 全126 89.32%（新口徑）/舊口徑 91.12%、主31 VB2 97.50%/VB3 98.94%/VB1 79.33% | **差距**（全語料口徑低於宣稱；主31 VB23 接近） |
| 5 | 散裝二進位 .FRM 轉文字 | 有（exe 表單段切出驗證，遺失 0）；真 IDE 散裝檔未實測 | **部分** |
| 6 | 格式掃描器 | 有，138/138（126 語料＋非VB/VBX/runtime） | **做到**（我方語料口徑） |
| 7 | UPX 自動解包 | 僅偵測；解包未實作（VB1-3 NE 不適用，VB5/6 未支援） | **差距** |
| 8 | DLL/OCX 輸入 | 掃描辨識 DLL/VBX/OCX；解碼輸入仍限 VB1-3 exe（VBX 本體不解碼） | **部分** |
| 9 | 復原報告 | 有（逐項真值/生成/註解/遺失計數＋export_stats.json） | **做到** |
| 10 | VB1 真名 99.5% | 本輪未重測此口徑；VB1 restored 新口徑主31 79.33%/全126 79.76%，描述子真名率全126 0.78%（VB23 真名本體多不在 exe，口徑不同） | **差距／不可比**（不宣稱） |
| 11 | VB3 事件真名＋簽名 | 事件名全126 60.1%（event_ff 未命名 2,221）；程序名除事件處理器外生成名、簽名/參數未還原（匯出明標） | **差距** |
| 12 | Declare 56/58 | Declare 名稱池 1,190/1,190、描述子 link 對應 438（其餘未驗證）；VB2/VB3 Declare 簽名多為註解保留（E 路 8 支全註解） | **部分** |

## 3. 仍未解（彙整五路）

- Tier B 維持推定：GET_PROP_FIELD 492、FORMAT_VARIANT 434、
  TABLE_DISPATCH 362、STR_REGISTER 353、VARIANT_UNARY 183、
  CURRENCY_OP 177、FILE_FINALIZE 174、DISPATCH_94（LOF/FileLen
  未分）148、OBJECT_ASSIGN 210、ON_ERROR 錯誤框退出形 73 等。
- resid=1：全126 census 8,935 例多為合法延續，不加 blanket 守衛；
  D 路 20 支 rendered+restored resid=1 738 句未逐句查證；
  SGN_FN 真語意未定案（P4 僅降級 11 句，Bogle 7 句未處理）；
  END_STMT=End 為 handler 推測（23 句，證據推翻需回退）。
- VB1 Return/Exit 種類推定未做（抽查 4/4 再現）；VB1 抽查下輪
  建議改抽新母體。
- 表單：TxtWnd EV 槽（語料無 VBX）、AniPushButton MODEL 不可
  定位、vsViewPort Visible 雙 pid 歧義；互動重疊 60 與疊頁
  預設頁不猜、z-order 推定；溢出主體設計裁切 3.51% 不壓低；
  MListBox/Editor/PicBtn 串流未走完實例 EV 未解；顏色/字型/
  邊框/選單呈現 inferred 層未動（九維度證實 48.61% 上限在此）。
- 盲測單例未入表：CommonDialog/Rotext/Mh3dMenu/MhIntInput/
  ImageMan/Grid48/PictureBox96 等，parse_error 剩 7 例；
  FXLabel/FXImage 寬度整鏈判讀推定；FoxFire13 Caption proven
  52.76% 未查新槽。
- 匯出：FRX StdPicture 序列化與 VB3/VB6 IDE 實開、MAK/VBP
  VBX/OCX Reference 行、真散裝 .FRM 差異、VBX 屬性名全表、
  GUI 匯出鈕（整合點已備未做）。
- UPX 靜態解包與 VB5/6 支援未實作；DLL/OCX 本體不解碼。
- 事件名 ff 索引對照表未全、Declare 描述子對應（link=0 者）、
  描述子真名（本體不在 exe）、間接呼叫未解 316。
- Windows 真機 GUI 未測；FontMonster seg4 段分類規則語料僅 1 例。

## 4. 測試狀態（各路副本，整合前）

A 路：test_decoder 251 PASS/1 FAIL、test_samples 204 PASS/11 FAIL，
FAIL 全為 epilogue 口徑收緊的完成度斷言（整合時需更新斷言）。
B 路：decoder 251+1 FAIL（PictureClip visible 意圖性變更斷言）、
samples ALL PASS、gui 86 PASS。C 路：主31 回歸無退步。
E 路：test_decoder 252 PASS。整合後 quant_v22 147 支 errors 0、
desync 0；整合版完整測試套件結果不在本彙整輸入內，不宣稱。
