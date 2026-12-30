# VB 解碼器第二十八輪 A 路報告（完整簽名非事件參數）

## 結論

- 同口徑（主31+盲21 中 VB2/VB3 34 支、4,228 程序）：
  - 證實完整簽名 3,428/4,228=81.08% →
    **3,845/4,228=90.94%**（+417）。
  - 推定完整簽名 103 → 26（多數升級證實、部分因參數數
    誠實降級退出推定層）；含推定 3,531=83.51% →
    **3,871/4,228=91.56%**。
  - desync 0（修前修後皆 0）；敘述 75,907/76,971 修前修後
    逐支不變；事件簽名 2,408 支逐支不變（量化 json 對照）。
- 主程式 `vb1_decoder.py`／`vb1_gui.py` 未修改；patch 與副本
  在本目錄。樣本/runtime/VBX 只靜態分析，未執行、未打包、
  未上傳。GUI 無簽名共用段副本，無需同步。

## 新證據：heap 模板參數描述子 frame offset

- id2 heap 模板鍵為程序描述子 **w10**（非 module_desc_off）：
  全 4,228 程序恰一模板（前輪以 md 查 593 程序無模板）。
- local operand-4 處 word 為變數 frame offset：Variant 區域
  [-38,1][-54,3][-70,5]…（frame 遞減 16、tag 奇數遞增）、
  控制項三元組同理；參數 frame offset 為正值遞減，末參數
  bp+6、首參數最大，槽寬=型別大小（ByVal Integer 2、
  far 指標/Single/Object/String 4、Variant ByVal 16）。
  例 BlackBox Proc2 參數描述子 [10,8,6]=3×ByVal Integer
  （w7 高 byte=3 為引數框 word 數，非參數數）；
  Proc28 [12,10,6]=Integer,Integer,String；
  Proc20 [8,6]=2×Integer（舊版誤計 nparam=1）。
- 事件 ground truth 驗證（600 支、1,099 參數）：被存取參數
  描述子 409 個，frame offset 全吻合 slot4 佈局、0 不符；
  型別分類規則套事件 320/409 分類且**全正確、0 誤判**
  （Integer 211、Single 68、Object 41；LONG 歧義 89 不分類）。

## 分類規則（證實分級）

- Tiling：描述子 frame offset 自 bp+6 起完整覆蓋引數框
  （w7hi*2 bytes）、每槽寬=存取形固有寬、呼叫 nargs 不矛盾
  → 參數數/順序證實（474 支；全分類 417、部分 57）。
- 型別：INT 槽2=Integer ByVal；SINGLE 槽4=Single ByVal；
  DOUBLE 槽4/8=Double ByRef/ByVal；VARIANT_C 槽4=Variant
  ByRef、TYPED 槽16=Variant ByVal；DESC_FAR/STRING_B=
  Object（ByVal/ByRef 不定）；FAR/DEREF/WORD_C far word
  解參照=Integer ByRef（事件驗證+上下文全 Integer 用法：
  陣列索引/QBColor/CMP_EQ_INT 等，無字串/物件反例）；
  LONG 僅字串上下文（TAG_STRING/LEN/字串比較/Declare
  fixup/MsgBox 等）=String ByVal，其餘 LONG 歧義不分類。
- 證實型別分佈（tile 參數）：Integer 463、Object 60、
  String 52、Variant 43、Single 34、Double 3。
- 參數數誠實修正：w7hi 為引數框 word 數，舊版 w7hi/2
  冒充參數數證實；無 tiling 且呼叫 nargs 不符者 243 支
  nparam_proven 降推定，tile 升級 20 支，nparam 值修正
  18 支（7 支舊版曾宣稱證實）。nparam_proven 總數
  4,207→3,984（降級為誠實分級，非退步）。

## 量化（quant_v28a.py，Pool4，34 支）

| | 修前（主程式） | 修後（副本） |
|---|---|---|
| 證實完整 | 3,428/4,228=81.08% | 3,845/4,228=90.94% |
| 推定完整 | 103 | 26 |
| 含推定 | 3,531=83.51% | 3,871=91.56% |
| tile 證實/部分 | 0 | 417 / 57 |
| desync | 0 | 0 |
| 敘述 restored | 75,907/76,971 | 同左逐支不變 |

結果檔 `quant_before.json`／`quant_after.json`。
patch 驗證：對主程式新鮮副本 `patch -p1` 套用
`vb_decoder_v28_a.patch` 成功、與副本逐位元相同
（`verify/`）。副本 SHA-256
`31a7b591ea9b58331be2bdb9b278d0c70ef7f683acc9e5c70bc84a01ccf6597d`；
patch SHA-256
`eaad7654676da057c3885c946dbaa6e5809147b8a003711f4946522214c6c9ce`
（203 行）。test_decoder/test_samples/test_gui 未跑
（整合者統一）；Windows 真機未測。

## 產出（work_v28/a_sig/）

- `vb_decoder_v28_a.patch`、`vb1_decoder.py`（副本）
- `quant_v28a.py`、`quant_before.json`、`quant_after.json`
- `census2.py`（普查）/`census3-12.py`/`probe1-5.py` 證據腳本、
  `census_param_desc.json` 普查資料、`edit_patch.py`、`report.md`

## 未解（明標）

- 未完整 383 支：tile 部分分類 57 支（LONG 轉傳歧義為主，
  可由被呼叫端參數型別傳播，未做）；無 tiling 326 支
  （參數未被 LOCAL 形存取、存取經 DESC 形、或描述子不完整
  覆蓋引數框）。
- 參數名無證據，維持 argN；Object ByVal/ByRef 不定；
  Long/Currency 參數無分類規則（語料 tile 內未出現確定例）。
- 推定層剩 26 支與證實分開計，不灌分。
