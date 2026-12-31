# VB 解碼器第四十輪 B 路報告：VB4 程序名/簽名/member 身分＋推定語意轉證實

工作區 `work_v40/b_vb4names/`，只改副本 `vb1_decoder.py`、`vb1_gui.py`，主程式未動、未打包、未改版號。樣本/runtime/VBX 只靜態分析，未執行。量化同舊 11 支（`quantify_v40b.py` → `quantify_v40b.json`），wrapper 程序另列新分母，不混入 604 thunk 口徑。

## 量化對照（v39 → 本路）

| 項目 | v39 | 本路 | 說明 |
|---|---|---|---|
| thunk resolved | 589/604 | **600/604** | dx reloc 定 segment |
| unresolved thunk | 15 | **4** | 全為 T1/T2 變體（見未解） |
| token（resolved thunk 程序） | 46,752（589 支） | 50,439（600 支） | 分母因多解 11 支增加，不直接比增減 |
| proven-oplen | 46,734（99.96%） | 50,421（99.96%）、推定 18、desync 0 | 同比率 |
| 語意證實/推定/未知 | 36,086 / 10,106 / 560 | **45,839 / 3,878 / 722** | 推定大降；未知上升是新解 11 支程序含 inline data token，誠實列出 |
| 偽 Basic restored（BOS 切分嚴口徑） | 129/1,041 | **587/1,232** | param_prep/call_far 等轉證實後可計 |
| 描述子匹配 證實/推定/歧義 | 604 / 110 / 139（/853） | **835 / 9 / 9**（/853） | link chain exact cover |
| 事件綁定表單 | 424/446 | **444/446** | 剩 2 為 T 變體表單 |
| 事件命名 證實/推定/未命名 | 299 / 63 / 84 | **446 / 0 / 0** | VB3 eventmap 序＋參數數對照 |
| 事件參數數吻合 | — | 442/446 | 4 筆 T 變體無程序可對 |
| 程序簽名 | 0/604 | **thunk 600/604** | Sub/Function 回傳寬度＋argc |
| 事件程序命名（控制項_事件） | — | 440 | 其餘 thunk 為一般程序 |
| Declare 完整 name+dll | 40/44 | 40/44 | 未變 |

新分母（另列）：native wrapper 程序 **950 支**（APH 9、RUMMY 414、GINRUM 442、ctltk 4、SETUP 81），token 162,384、proven-oplen 162,382、desync 0、語意證實 139,847／推定 16,767／未知 5,770。簽名總計 1,550/1,554（thunk+wrapper）。

call 身分（thunk+wrapper 程序內）：call_far 7,881 次，import RTC 名 1,537、wrapper 程序 5,447、native stub 897、未解 0；current-object method call（0x1670）6,663 次；vtable call 帶 IID 身分 9,160 次。

## 證據與實作

1. **NE relocation chain**（`_vb4_reloc_chains`）：thunk `ba dx` 欄（+10）type2 reloc target = descriptor segment，604/604；`ea` 欄 type3 import PROCCALLENGINE ord186。舊跨段唯一性驗證太嚴（desc[3] 上限 50、候選不唯一）漏 11 支，reloc 定段後全解。descriptor 關係驗證：desc[3]=desc[7]+14、desc[4]∈{8,10}、desc[5/6/8]=0、0<desc[2]≤ax（desc[7]%4、desc[10]=0 有例外，已放寬並明標）。
2. **簽名**：endtok 0x1069=Sub、0x103f=Byte、0x104a=word、0x1032=dword 回傳（handler 反組譯證實）；desc[0]=4+4*argc（事件參數對照）。事件參數名用標準表（`_VB23_EVENT_PARAM_NAMES`，推定明標，Index 陣列參數在前），local bp+10/14/… 對應參數名渲染。
3. **wrapper 程序**：pattern `59 5a 36 a1 32 00 … b8 ax ba dx ea PROCCALLENGINE`＋dx reloc＋ea import ord186＋descriptor 驗證，950 支全解碼渲染，Function 回傳型別由此證實。
4. **call 身分**：call_far operand far ptr reloc——word0 type3 import，ordinal→RTC 名（embedded 表 185 筆，由 VB40016.DLL 非駐留名表靜態提取，公開包不含 runtime 本體）；word1 type2 內部 target→wrapper 程序名或 native stub 身分。0x1670 舊 render 誤作一般 call，handler 證實為 current-object method call（vtable offset＋arg_bytes），已修正。0x1675/0x161e 帶 IID GUID＋vtable offset 身分。
5. **描述子 link chain exact cover**：link 欄 reloc 定下一描述子，chain 內同表單；以 (index,guid_byte) 鍵做 exact cover，唯一解/各解一致者證實（節點上限 200,000 防爆）。歧義 139→9（APH 8、SETUP 1；T 變體 GUID 已由後續輪次處理不在此列）。
6. **事件命名**：slot 序 = VB3 runtime eventmap 序（`_VB23_STD_EVENTS[3]`），VB4 desc[0] 參數數與事件 nparam（+Index）442/442 可對者全吻合；handler pair y reloc（desc_off+30+slot+2）定 thunk segment，446/446，事件→程序綁定證實，程序以「控制項_事件」命名。
7. **推定語意轉證實**（handler 反組譯，probe8/handlers1）：0x4110/4118/4107 param_prep、0x158b/15a3/15a8 call_far、0x1869 CSng、0x1876 CDbl、0x1811 CInt、0x1a26 CStr、0x1ac8/1acd/1adc Variant store、0x32f6 Variant Error literal、0x3fa2/402e object store/exchange、0x464f current object 經 helper 存 local、0x3deb Variant 副本 push、0x436c Variant/object 指派 local。0x3956/3968 舊 label 錯誤（非 store local，是 fstp Single/Double 到 stack temp），已修正為 float_push。label 不超出 handler 證據宣稱 Basic 名（464f 等只述行為）。
8. **GUI**：摘要加 wrapper 程序/簽名證實/事件程序命名/call_far 身分/method call/vtable IID 一行。

## 回歸

副本路徑調整版測試（`test_decoder.py`、`test_gui.py` 複製到工作區、樣本路徑改指專案根）：decoder **254 PASS / 0 FAIL**、GUI **72 PASS / 0 FAIL**（UI 測試無顯示環境 SKIP 明示），與 v39 基線相同，VB1–3 不退步。log：`regression_decoder.log`、`regression_gui.log`。

## 未解（誠實列）

- T1/T2 各 2 支 thunk 變體：endtok 0x14a7、desc[4]=0、stream 為資料表非 p-code，維持 unresolved 明標，不硬解；其 2 筆事件未綁表單、4 筆事件參數無程序可對。
- member 真名：vtable call 只有 IID＋vtable offset 身分，member 名不在 runtime（GUID 在 VB40016 內搜不到），真名未解。
- native stub 897 次 call_far 身分只到 segment:offset，Declare DLL 對應（global descriptor offset→Declare entry）未定案。
- public 程序名（TYPELIB）與程序本體對應未解；cx=16384 群疑標準模組程序、cx/desc[1]/desc[9]/desc[11] 語意未定案。
- runtime_call 等 helper 身分只有行為、無名，維持推定；語意未知 722（thunk）＋5,770（wrapper）多為 inline data。
- 屬性未命名 613 本路未處理。
- Windows 真機 GUI、IDE 實開未測。

## 交付檔案

- `patch_decoder.diff`（相對 `work_v40/backup_v39_decoder.py`，標籤 a/vb1_decoder.py b/vb1_decoder.py，1,087 行）
- `patch_gui.diff`（相對 `work_v40/backup_v39_gui.py`，21 行）
- `quantify_v40b.json`、`quantify_v40b.py`、probe1–19 腳本與 log
