# 第三十五輪 B 路報告：完整簽名 / Declare / Alias

工作目錄 `~/workspace/rodents_revenge_html/tools/vb1_decoder/`，產出在 `work_v35/b_sig/`。
樣本/runtime/VBX 只靜態分析，絕不執行；未打包、未上傳；主 `vb1_decoder.py`、GUI、README 未動，整合由主線負責。

## 結論（同口徑量化 sig34 + declare99，quant_b.py）

| 指標 | 修前（v34 整合版） | 修後（本路副本） |
|---|---|---|
| 完整簽名證實 | 4,005 / 4,228 = 94.73% | **4,074 / 4,228 = 96.36%（+69）** |
| 未完整 | 223 | **154**（新增未完整 0，逐樣本回歸 0） |
| nparam 未證實 | 40 | **30（+10 證實）** |
| 證實＋任一推定層 | 4,135 = 97.80% | 4,140 = 97.92%（推定層仍分開計） |
| 還原敘述 / desync / 錯誤 | 76,760 / 0 / 無 | 76,760 / 0 / 無（不變） |
| Declare 型別證實（typed） | 692 / 1,494 = 46.32% | 692 / 1,494 = 46.32%（不變，天花板再確認） |
| Declare strict / 零參數 | 417 / 77 | 417 / 77 |
| Declare 含 transfer 推定 | 1,494 = 100% | 1,493 = 99.93%（見下，非證實退步） |
| Declare 已分類位置 | 1,862 / 3,737 | 1,864 / 3,737 |
| 呼叫點 solver unique/multi/none | 3,687 / 26 / 13 | **3,696 / 26 / 4** |

未完整 154 支分布：Measures11 30、Spades27 28、GradeBook302 25、GroceryManager202 22、CardsMore25 16、FootBall10 16、ViaPrint 4、WinBond31a 4、PrintSwitch13 2、其餘 7 支各 1。其中 kind+nparam 證實僅型別未證實 124 支，nparam 未證實 30 支；66 支有推定層完整、88 支連推定都不完整。

## 本輪三個實質修正

### 1. 參數描述子掃描 v2（tag / placeholder / 槽 16）

新證據（sig34 普查 `census_v35.py`）：heap 模板參數描述子並非恆 1 word——

- Variant 描述子 `[frame, 0]`，槽 4 = ByRef、槽 16 = ByVal，存取 `LOAD_LOCAL_VARIANT_C`/`LOAD_LOCAL_TYPED` 錨定（如 GroceryManager202 `seg4_Proc21` 四個 Variant ByRef、3DXWD `XView_Proc19` 2 Integer ByVal + 15 Variant ByVal + 3 Variant ByRef，引數框 256）。
- 陣列描述子 `[frame, 維度, 0xC5xx]`，槽 4，陣列存取 operand 指向描述子；元素型別只在 typed 陣列 mnemonic 出現時證實，參數以 `array_dims` 明標、簽名文字 `argN() As 型別`，不冒充純量（如 GradeBook302 `seg4_Proc42` Single() + 5 Single + 2 Integer ByRef）。
- 未存取參數描述子 frame word 為 0（placeholder，含 `[0,0]` Variant、`[0,維度,tag]` 陣列形），位置/槽寬由前後 frame 與引數框總和定。
- 槽寬集合擴為 {2,4,8,16}（v34 掃描限 {2,4}）。

候選生成以已存取 anchor 位置、存取 mnemonic 類別、槽寬一致性、呼叫 nargs、既有 nparam 證實過濾；同 frames+slots 取消費 word 最多者（maximal end）；唯一候選才採。GT 驗證（非事件 full 程序）：唯一候選 334 支 nparam 全對、誤判 0、多候選 0、無候選 13；未完整唯一 168 支 + nparam 新證實 10 支、多候選 1、無候選 44。直接完整增益約 +3 支，另 +10 支 nparam 證實。掃描改 lazy（僅 tile 失敗或型別未證實時算），全程序預算版量化逾時 900 秒實測後改此，結果不變。

### 2. 呼叫端標記嚴格升級為證實（分級變更，證據如下）

v29 起呼叫端引數框標記只計推定，因 Integer ByRef 標記 GT 625/636（例外 9 Integer ByVal、2 Variant ByRef）。本輪加嚴格條件後逐呼叫點 GT（sig34 full 程序、可分段呼叫點）：描述子 seq 已證實、該槽 tag 為 plain（非 Variant/陣列/placeholder 描述子）、槽寬與標記型別相符、存取形一致或未存取、全部可分段呼叫點標記型別唯一——Integer ByRef 681/681、String 495/495、Object 202/202、Single 42/42，**0 例外**（v29 例外恰被槽寬/tag 條件排除：Integer ByVal 槽 2、Variant ByRef 描述子非 plain）。不符嚴格條件者維持原推定層分開計。完整增益主要來自此項（估約 +65 支，與掃描/INT_C 有重疊，合計實測 +69）。

### 3. `STORE_LOCAL_INT_C` 歸入 Integer 存取形

handler 證實為 word store 至 local；ACCORD.EXE `seg4_Proc12` 兩槽 2 參數以 `LOAD_LOCAL_INT + STORE_LOCAL_INT_C` 存取，修後分類 Integer ByVal。量化無回歸。

## Declare 天花板再查證（結論不變）

- 未 typed 802 支中 **727 支在該樣本無呼叫點**，型別資訊不在該 exe 呼叫證據內，只能靠 transfer 推定；有呼叫點未 typed 75 支，其中 71 支含 ByRef Any 位置（117 個 Any 位置）。證實率天花板 46.32% 維持，transfer 仍是推定、分開計，不宣稱證實。
- Tracker 修正：`PUSH_LOCAL_ADDR` handler 證實 push `ss:bp+slot` far 位址（寬 4），舊版被 `PUSH_` 前綴誤作 int 寬 2。修後 solver none 13→4、unique +9、已分類位置 +2，typed 不變（Any 位置仍擋）。
- 副作用揭露：MultiLabel `QPRO200.DLL ParseString` 修後 arg_types 填入 Any/Long/Long，與 transfer 推定（ByRef Long, String, String）衝突，transfer 不再套用，含 transfer 由 100% 變 99.93%（剩 1 支）。這是證據變多揭露推定衝突，非證實退步；String 描述子參照證據未達證實分類，不硬套。
- solver 剩餘 4 支（GetNearestColor、Escape、ParseString、BitBlt）卡在 `LOAD_DESC_C`/`COERCE_DISPATCH`/通用 `LOAD` 寬度語意未證實，不猜。

## Alias 再查證（格式未存，結論不變）

VB2/VB3 普查（declare99）：池記錄 1,707（DLL 213、函數 1,494），相鄰記錄 gap 全 0（1,632 對），格式 `[len][name][link u16][00]` 連續、無第二名稱欄；同樣本池內函數名重複 0；link 目標 symbol 921 / 0 共 711 / sentinel 0x48 共 73 / 其他 2，與 hash chain 一致、非 Alias 指標；ext 描述子變動欄位僅 w0/w2/w10/w11/w12/w13/w20/w23，無未用欄位可存 Alias；Alias 推定候選 43 支的 VB 名在 id2 blob 僅 3 次出現且皆為 `_lclose` 子字串。`alias_stored=False` 維持，Alias 子句不作證實呈現。（VB1 Declare 記錄另有 Alias 欄，與 VB2/VB3 格式不同，不混淆。）

## 交付檔案

- `patch_decoder.diff`（530 行，a/vb1_decoder.py → b/vb1_decoder.py；已驗證套用到備份副本與工作副本逐位元一致）
- `vb1_decoder.py` 工作副本 SHA-256 `1a7a8aa4d4b1856a5bd09ef034b0f3529582423a96dc9c11483bf408808a22ea`
- `backup_v34_decoder.py` 備份 SHA-256 `1239653eb984ec8d165f443ebb5573ec6e59f173df321b12e23c07c8013a51c2`（與主檔相同，主檔未動）
- `patch_decoder.diff` SHA-256 `0fc4e5e170ad6f0b0c664a551bb8122069ce6e6f3d10d4a306a27fdd7a0507d6`
- `quant_before.json/.log`、`quant_after.json/.log`、`compare_quant.py`、`census_v35.py/.json` 與各 `analyze_*.py`、`scan2_proto.py`

## 測試

`test_decoder.py`（路徑調整副本，對工作副本解碼器）：**254 PASS / 0 FAIL，ALL PASS，EXIT:0**（`test_after.log`）。

## 未解

- 未完整 154 支：主因未存取參數型別（150 槽無存取）與 `LOAD_LOCAL_LONG` 單獨存取歧義（68 槽；事件 GT 證實 LONG 單獨可為 Integer ByRef/ByVal、String、少數 Single，不能證實）；無 frame/無 tile/無 scan 61 支（含空 handler 大片零區，placeholder 位置歧義，正確維持多候選/無候選）。
- 陣列參數元素型別：generic 陣列 mnemonic（`LOAD_ARRAY_ELEM_Q` 等）不證實元素型別，維持未分類。
- Declare：ByRef Any 與無呼叫點天花板如上；solver 4 支寬度語意未證實。
- Alias：VB 側名稱未存，43 支推定候選維持推定。
- Windows 真機 GUI 未測（本路未改 GUI）。
