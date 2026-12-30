# VB 解碼器第三十二輪 B 路報告（完整簽名／Declare）

日期：2026-12-30。基底：v31 主程式唯讀複製至本目錄修改，
主程式／README／GUI 未動；樣本只靜態分析，未執行任何
exe/dll/runtime/VBX；未打包、未上傳。
基底 SHA-256 `f2ee38424d45b1fc3ea4cb673632d358c016276c04086df34d9906978ed5e30d`
（主程式、`work_v32/backup_v31_decoder.py`、開工副本三者一致）。
修後副本 SHA-256 `f0742be364e825bd6fac2994ec92a7171936e4e36895ce7a56a5788a9553bf7a`；
`patch_decoder.diff` SHA-256 `e5aaa46ffb5af101933175637835276e0c5a5025eef97e128ccf98974fba06fb`
（383 行，a/vb1_decoder.py→b/vb1_decoder.py，已驗證套用到
backup 副本與修後副本 byte-for-byte 一致）。

## 數字前後（同口徑）

簽名 sig34（main31+v22blind21 的 VB2/VB3，34 支；
`quant_b.py`，quant_before.json／quant_after.json）：

| 項目 | 修前 | 修後 |
|---|---|---|
| statements／restored／desyncs | 76,975／76,342／0 | 不變 |
| sig_procs | 4,228 | 不變 |
| 完整簽名證實 | 3,846（90.96%） | 3,846（90.96%，不變） |
| 未完整 | 382 | 382（證實口徑不變） |
| 推定 v27／v29 呼叫端／v30 事件形狀 | 26／29／31 | 不變 |
| 推定 v32 合併證據（新層） | — | 114 |
| 任一推定層去重 | 71 | 120（+49） |
| 證實＋任一推定 | 92.65% | 93.80%（3,966/4,228） |

Declare declare99（plan147 VB2/VB3，99 支，pool 1,494）：

| 項目 | 修前 | 修後 |
|---|---|---|
| 型別證實 | 692（46.32%；strict 417、zeroarg 77） | 不變 |
| 轉移推定 | 788（A125/B67/C81/D487/E28） | 789（E 28→29） |
| 證實或轉移 | 1,480（99.06%） | 1,481（99.13%） |
| 剩餘未完整 | 14 | 13 |
| nargs 推定 | 80 | 80 |
| Alias 推定 | 44 | 43（衝突誠實降級，見下） |
| 引數名推定 | 382 | 442（+60） |
| 呼叫點 unique/multi/none | 3,687／26／13 | 不變 |

註：任務背景稱 Declare 型別證實 43.51%，實測基線已是
46.32%（v31 其他路整合所致），本輪前後皆以實測 46.32% 為準。

全語料 plan332（`work_v31/quant_v31.py` 改路徑為
`quant332_b.py`）：修前用 `work_v31/quant_v31.json`
（meta sha256 與基底一致，複製為 quant332_before.json）；
修後 quant332_after.json。結果：332 支 errors []，all332 restored
531,358/562,889=94.40%、desync 0，前後 agg 完全相等；
逐支比對 statements/restored/partial/desyncs/procs/forms/
controls/parse_error 332 支零差異，逐支 restored 無退步。

test_decoder：複製根目錄 test_decoder.py 為
test_decoder_b.py（改路徑指向本目錄副本）執行。
結果：254 PASS、0 FAIL、ALL PASS
（test_decoder_b.log）。

## 本輪做法與證據

### 1. 未完整 382 支普查（census_v32.py／.json）

分類：無參數存取 239、tile_partial 56、min_frame_10 40、
slot_mismatch_or_gap 38、min_frame_14 4、18 3、22 2。
tile partial 未分類槽 77：LOAD_LOCAL_LONG 73、
LOAD_LOCAL_FAR_DWORD 4。集中於 GroceryManager202 125、
CardsMore25 81、Measures11 44、GradeBook302 41、
Spades27 31、FootBall10 26。
Ground truth（事件綁定＋tile 證實，5,005 次存取）型別分佈
無 Long/Currency 參數例；LOAD_LOCAL_LONG GT 284 次
（String ByVal 125、Integer ByRef 94、Integer ByVal 59、
Single 6），後繼字串運算全 String；LOAD_LOCAL_FAR_DWORD
GT 0 次、sig34 僅 4 支程序，上下文皆 Long 運算或呼叫端
INT_TO_LONG——只作 Long 推定，不計證實。

### 2. 呼叫端標記擴充（GT 驗證後才採）

分段呼叫點（標記數==nargs）驗證新地址標記：
LOAD_DESC_C 73/73、PUSH_LOCAL_ADDR 186/186、LOAD_ADDR
10/10、LOAD_DESC_ADDR 4/4、LOAD_LOCAL_ADDR 40/40 作
Integer 推定；LOAD_GLOBAL_ADDR 20/20、LOAD_GLOBAL_VALUE
8/8 作 String 推定。歧義標記僅佔位（LOAD_GLOBAL_ADDR_C
String10/Integer6、LOAD_ARRAY_ELEM_ADDR_B、
LOAD_LOCAL_ADDR_C/B 混合）。地址標記一律作 Integer 誤判
71/497（85.7%）不採，列負結果。
無 GT 分段例、依 runtime handler 語意＋被呼叫端一致性採
推定：DOUBLE_ARG_FRAME_B→Double、SINGLE_TO_STACK→Single、
STRING_OP→String。ARG_FRAME_STORE_B 僅前置
PUSH_TYPE_8004/LOAD_LOCAL_TYPED→Variant ByVal、前置
INT_TO_LONG→Long ByVal 時分類，否則佔位。

### 3. 合併證據推定層（新，推定分開計）

逐位置合併 tile 證實槽／partial slot 存取形（frame==4*n
時槽位 fr=6+4*(n-1-i)）／v32 呼叫端標記（逐位置唯一
typed、忽略佔位、衝突即拒）／事件形狀／v27 推定；
kind_proven、call_nargs 相符、非 types_proven、未綁定
事件才啟用，全填滿才計完整推定。欄位
types_combined_inferred／complete_combined_inferred／
per-param type_combined_inferred，totals 新增
sig_full_combined_inferred。先以 sim_combined.py 模擬：
新增 49 支、GT 程序套用 631 支全對 0 誤判（tile/事件型別
本身參與 slot 來源，呼叫端位置為獨立驗證；衝突拒絕有
3DXWD seg6_Proc8 實例佐證必要性）。實作後量化與模擬
一致：合併層 114 支、去重新增 49 支
（明細 combined_new49.txt：GroceryManager202 22、
Measures11 14、GradeBook302 4、ViaPrint 2、其餘 7 支各 1）。
證實數不變——本輪無新證實來源，新增全屬推定，明標。

### 4. Declare：PrinterPort 公開原型（E 層推定 +1）

Microsoft VBPRINT.C 原始碼原型
`BOOL FAR PASCAL PrinterPort(LPSTR szPortName)`，與既有
B 層 PrinterName(LPSTR) 同檔同形。來源：
http://cd.textfiles.com/cica/cica9308/UNZIPPED/PROGRAMR/VBASIC/VBPRINT/VBPRINT.C
新增 E 層 `vbprint|printerport|1: ('S4',0,'E')`＋引數名
szPortName。剩餘 14→13，轉移推定 +1。

### 5. Donor 擴池（census_donors_v32.py／.json）

plan332 中 plan269 外 63 支（v29/v30/v31 blind）提取
Declare 1,082 支（VB1 170、VB2/VB3 912），errors []。
收穫與誠實降級：

- 引數名：VB1 新鍵 86，3 鍵 donor 內衝突不採
  （writeprivateprofilestring、getwindowsdirectory、
  stretchblt），3 鍵含 *_Click 垃圾名不採，新增 80 條
  （argnames_v32.txt）。既有 16 鍵與新 donor 衝突
  （getmodulefilename、opencomm、closecomm、writecomm、
  getmenuitemid、deletemenu、getmodulehandle、winhelp、
  getprivateprofileint、setwindowpos、dwsethwndcursor、
  dwsetcursor、setrect、setcapture、waitsoundstate、
  setvoicesound）移除。淨效果引數名推定 382→442。
- Alias：新 donor SSBATLS 出現 LoadCursorBynum，與既有
  LoadCursorByname 衝突、非唯一，移除 user|loadcursor
  條目，Alias 推定 44→43。Alias 格式未存結論不變。
- 剩餘 14 支名稱在擴池 donor 無命中（SortT2 近似見下）。
- VB2/VB3 typed-complete 新鍵 13（winplay/calladdr/
  apiguide 等）未入轉移表：分母 pool 無對應未完整項，
  入表無量化收益且證據多為推定級，不灌表。

## 負結果

- 地址標記一律 Integer：誤判 71/497，不採（見上）。
- SortT2 近失：AREACODE（VB1）QPRO.DLL Declare
  SortT2(ByRef Any, ByVal Integer×5) 證明家族形
  1 Any＋5 Integer；但 QDialer QPRO200 樣本自身寬度
  [2,2,4,2,2,2]（Any 在第 3 位）與 donor 形
  [4,2,2,2,2,2] 衝突，守衛拒絕；以樣本自身形入表屬
  循環計分（沿 v31 結論）不採。SortT（無呼叫）同理不猜。
- 其餘 12 支剩餘 Declare 網路查證無足夠原型證據，不以
  名稱猜測：PrinterDialog（PrintEnv.DLL 僅匯出名）、
  EnumWins/Find（QPRO200 僅匯出名；QuickPak 公開宣告
  清單僅含已用 DeleteT/ParseString 等）、
  Jlongtoqwk/JQWKToLong、Test/TestString、
  MhPeekByte/MhPokeByte、Stab_NED/Train_NED
  （NEDCALC.DLL 僅匯出名）。EnumWins frame6 寬 [2,4]
  與公開原型衝突風險未解，不入表。
- XView_Proc19（n20、frame256，Variant ByVal×15＋
  Integer×2＋Variant ByRef×3 形狀明顯）frame≠4*n 且
  PUSH_IMM16 非標記，通用 partial tiling 複雜，僅 1 支，
  未納入合併層。
- 空處理器 239 支（no_access）仍依賴表單事件綁定；
  歷輪負結果（heap 模板無型別編碼、空處理器放寬誤判
  過高、描述子 word 無事件編碼）未重蹈。
- ParseString donor 變體：VB1 AREACODE 宣告首引數
  Integer ByRef，與 v31 E 層 l4（公開原型 Long）不一致，
  屬作者宣告變體，未改表（pool 守衛以寬度把關）。

## 未解

- 完整簽名證實仍 90.96%；382 支未完整中 262 支無任一
  推定層（239 支無參數存取為主），需表單事件綁定或
  新證據來源，本輪無新證實。
- Declare 剩 13 支第三方 DLL（PrintEnvelope PrinterDialog；
  QDialer EnumWins/SortT/SortT2；WindowsMailManager
  Jlongtoqwk/JQWKToLong；MultiLabel Find；NetChess
  Test/TestString；ViaPrint MhPeekByte/MhPokeByte；
  NEDWORLD Stab_NED/Train_NED），皆缺公開原型或 donor。
- Alias VB 端名格式未存（證實未存），僅推定表，
  本輪還因衝突降級 1 支。
- 未做 Windows/IDE 真機驗證，不宣稱；競品未實測，
  不宣稱超越。

## 附件（本目錄）

patch_decoder.diff、vb1_decoder.py（修後副本）、
quant_b.py、quant_before/after.json/.log、
quant332_b.py、quant332_before/after.json、
census_v32.py/.json/.log、sim_combined.py、
census_donors_v32.py/.json/.log、argnames_v32.txt、
combined_new49.txt、test_decoder_b.py/.log。
