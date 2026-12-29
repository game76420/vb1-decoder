# VB 解碼器第二十七輪 A 路報告（完整簽名提升）

## 結論

- 同口徑（主31+盲21 中 VB2/VB3 34 支、4,228 程序）：
  - 證實完整簽名 3,425/4,228=81.01% →
    **3,428/4,228=81.08%**（+3，Rotext 事件表定案）。
  - 推定完整簽名（新推定層，與證實分開計）**+103**；
    含推定 3,531/4,228=**83.51%**。
  - desync 0（修前修後皆 0）；敘述 75,645/76,971 修前
    修後逐支不變（量化 json 對照）。
- 主程式 `vb1_decoder.py`／`vb1_gui.py` 未修改；patch 與
  副本在本目錄。樣本/runtime/VBX 只靜態分析，未執行、
  未打包、未上傳。GUI 無簽名共用段副本，無需同步。

## 未完整組成（修前普查，803 支）

- 非事件 nparam>0 型別未證實 789 支（1,733 參數）；
  事件 event_idx 3 支（ViaPrint PicAngles）；
  nparam 未證實 21 支（w7 高 byte 奇數 20 支、128 一支；
  其中 11 支無呼叫點 nparam=None）。

## 證實增益：Rotext VBX 事件表（+3）

ViaPrint 隨附 `ROTEXT1.VBX` MODEL pevents 靜態抽取
（`probe8.py`，decoder `analyze_vbx_bytes`）：13 事件
Click/DblClick/DragDrop/DragOver/MouseDown/MouseMove/
MouseUp/std-13..-17/std-4096。PicAngles（控制項陣列，
尾段 ff=13）idx2/3/4 = DragDrop/DragOver/MouseDown，
nparam 4/5/5 與 Index+事件型別完全吻合：
`PicAngles_DragDrop(Integer,Object,Single,Single)`、
`PicAngles_DragOver(...,Integer)`、
`PicAngles_MouseDown(Integer,Integer,Integer,Single,Single)`。
std-13..-17/-4096 名稱未解明標、型別不猜（param_types
None，不計證實）。加入 `_VB23_VBX_EVENTS['Rotext']`。

## 新證據：描述子 heap operand 區塊 + typed 存取（推定層）

前輪已排除描述子 words、呼叫端 coercion、參數槽全量
存取。本輪新普查（`census1-9.py`，資料
`procs_mainblind.json`）：

- local operand 為模組描述子 heap 偏移；排除跨程序共用
  的模組全域 operand 後，程序專屬 operand 區間依程序序
  分配（1,617/1,618 對有序），參數描述子在區塊首部、
  間距 2，區域變數在其後（例 BlackBox MouseDown 區塊
  464：Button/Shift/X/Y=464/466/468/470，Variant 區域
  472/476；heap 模板影像同址為 frame offset/variant
  描述子序列，`probe9.py`）。
- typed 存取定型別類：Single/Double/Currency/Variant/
  Integer 為確定類；Long/String/Far/WordDeref 為 far
  指標/字串把手歧義類（事件 ground truth：Integer 參數
  73 例以 LOAD_LOCAL_LONG 載入 far 指標），不作確定推定。
- 對齊：區塊起點候選須大於前一程序 operand 上限、
  參數 operand 落在 [start, start+2*nparam) 間距 2；
  全部參數皆確定類且推定型別序列唯一才採。
- 事件 ground truth 驗證（597 支 nparam>0）：全推定
  12 支、正確 10 支（83%，錯 2 支皆 MouseDown 對齊
  偏移）；強型態子集（operand 數=nparam、間距 2、
  全確定類）8/8。覆蓋低因事件參數多未存取/歧義類。
- 套用非事件：103 支全推定（Integer 70 參數、Single
  23、Variant 18、Double 3；GradeBook302 41 支最多）。
  新增欄位 `types_inferred`、`complete_inferred`、
  `params[].type_inferred`，totals 新增
  `sig_full_inferred`／`sig_full_with_inferred`；
  `types_proven` 與證實完整率不動，簽名文字不改
  （推定不冒充證實渲染）。

## w7 引數框 word 數（新觀察，未升級證實）

w7 高 byte x 與呼叫 nargs n 對照（934 支 x=2n）：
x-2n 為 -1（5 支）、-2（3 支）、-3（3 支），無正值
（3DXWD 兩支 x=25/128 疑描述子錯配除外）。即 x 為
引數框 word 數：Variant/ByRef/Long/String 參數 2 word、
ByVal Integer 類 1 word（BlackBox Proc2/3/22 x=3、
呼叫 3 引數、Integer 存取；Proc20 x=2、呼叫 2 引數）。
奇數 x 的 nparam 維持呼叫點推定分級，不因本觀察升級；
String Function 奇數 x 8/34 支，nparam 可能為
(x-1)/2 或含 ByVal Integer 參數，無呼叫點不可定案。

## 量化（quant_v27a.py，Pool4，34 支）

| | 修前（主程式） | 修後（副本） |
|---|---|---|
| 證實完整 | 3,425/4,228=81.01% | 3,428/4,228=81.08% |
| 推定完整 | 0 | 103 |
| 含推定 | 81.01% | 3,531/4,228=83.51% |
| desync | 0 | 0 |
| 敘述 restored | 75,645/76,971 | 同左逐支不變 |

結果檔 `quant_before.json`／`quant_after.json`。
patch 驗證：對主程式新鮮副本 `patch -p1` 套用
`vb_decoder_v27_a.patch` 成功、與副本逐位元相同
（`verify/`）。副本 SHA-256
`8d2e7b9971d605a2f4c9fc493ba75a585ca2cf21139786557f8db14c3e811c21`；
patch SHA-256
`4dfd4247d528ec8f7316b35105c6d24ab04a111f9cd8089a087ab39104af3bc3`
（169 行）。test_decoder/test_samples/test_gui 未跑
（整合者統一）；Windows 真機未測。

## 產出（work_v27/a_sig/）

- `vb_decoder_v27_a.patch`、`vb1_decoder.py`（副本）
- `quant_v27a.py`、`quant_before.json`、`quant_after.json`
- `probe1-9.py`／`census1-9.py`／`edit_patch.py` 證據腳本、
  `procs_mainblind.json` 普查資料、`report.md`

## 未解（明標）

- 非事件參數型別證實仍無來源：描述子 heap 影像含
  frame offset 與 Variant 描述子，但描述子佈局
  （operand 與影像偏移差、ByVal/ByRef 編碼）未完全
  解，推定層準確率以事件驗證約 83%（全推定子集），
  不計證實。686 支非事件程序仍無全推定。
- 參數名、ByVal/ByRef：無證據，維持 argN/None。
- nparam 奇數 x 20 支：引數框 word 數觀察如上，
  無呼叫點 11 支 nparam 未定。
- Rotext std-13..-17 事件名/型別未解。
- 3DXWD XView 描述子錯配（x=25/128、同名程序重複）
  未查，屬 seg3 歸屬問題。
