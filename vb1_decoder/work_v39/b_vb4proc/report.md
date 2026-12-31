# VB 解碼器第 39 輪 B 路報告：VB4 16-bit 程序／事件／簽名／匯出深化

工作區：`work_v39/b_vb4proc/`（只改副本，未改主目錄原檔；樣本/runtime 只靜態分析，未執行；公開包不含樣本/runtime）。
量化：`quantify_vb4_v39b.py` + `quantify_vb4_v39b.json`（11 支真樣本，匯出在 `exports_v39b/`）。
Patch：`patch_decoder.diff`（1,334 行）、`patch_gui.diff`（54 行），相對 v38 主程式；已在 /tmp 以 v38 原檔實測 `patch -p1` 套用並與副本逐位元相同。

## 改了哪些函式（方便與 A 路整合）

Decoder（全部集中在 VB4 區塊，未碰 p-code token 本體）：
- 新增：`_vb4_parse_font`、`_vb4_parse_props`、`_vb4_prop_name`、`_vb4_parse_descriptors`、`_vb4_parse_stubs`、`_vb4_cstr`、`_vb4_parse_declares`、`_vb4_typelib_members`、`_vb4_match_descriptors`（及常數表 `_VB4_*`）。
- 修改：`_vb4_parse_form_blob`（head/control 屬性串流、caption 補齊、lt 圖片、Font、class255 VBX 資訊）、`analyze_vb4`（描述子/stub/事件/Declare/公開成員/模組 procs/totals）、`_export_vb4_project`（巢狀 FRM、命名屬性、FRX、事件骨架、strict 自檢）。
- 與 A 路可能衝突點：`analyze_vb4` 的 totals/components/return 欄位、`_vb4_parse_form_blob` 回傳欄位（新增 appearance/font/pictures/caption_stored）。A 路若改 p-code 敘述，應只動 token 解碼與 pseudo 欄位，合併時保留本路 totals 新鍵。

GUI：`summary_text` 新增 VB4 摘要行；`forms_text` 事件列支援 VB4 event dict 形狀。其餘未動。

## 關鍵結構（證據）

1. 控制項描述子（descriptor segment flags 0x1d50）：`[u16 3][GUID 16B][u16 index][u16 3][u16 size][u16 link][u16 c][u16 0][tail size-2]`，GUID 首字節多為 `0x1a+8*class_code`（陣列 +1）。853 筆；唯一控制項總數 896，差額 43 = Line 38 + Shape 4 + class255 1（此三類無描述子）。
2. 事件 handler slot：描述子 tail 非零 4B pair `[stub_off][y]`，slot 為 tail 內 offset。446 pair 全數對到 stub offset；y 語意未解，保留原值不猜。
3. Proc stub（p-code segment flags 0x1d10）：22B `b9 A 3d33c9 b8 B ba C ea D D 0000000000`，B = proc body 起點。604 stub；body 在 segment 內 598/604（6 筆 B 越界，疑特殊/外部 stub，未解）。
4. Declare entry 10B：`[name_off][entry+8][sig][dll_off][entry+12]`，name/dll 為同 segment NUL 字串。每組末筆常僅 name_off 殘存。
5. 圖片 prop 為 OLE `lt` 封裝 `[i32 total][lt\0\0][i32 len][payload]`，與 VB6 FRX lt 記錄同形。
6. 屬性串流 pid 與 VB3 propmap 大致同序；字串 u16 長度+NUL；Font 為 VB4 物件形 `[01][flag3][weight u16][size*10000 i32][name_len][name]`；串流尾可有 ff。VB4 新增 pid 只定寬度、語意未解者不命名。

## 量化（11 支合計，證實／推定分開）

| 項目 | 結果 |
|---|---|
| 表單 | 56；caption 已存 51/56，未存 5/56（見下） |
| 控制項記錄 | 1,260 全命名；幾何 1,099；caption 939；選單 148 |
| 唯一控制項 | 896；描述子適用 853（扣 Line/Shape/class255） |
| 描述子匹配 | 證實 604/853（全域唯一鍵）；推定 110/853（stub 段投票/link 鏈消歧 102 + T1/T2 GUID 變體 8）；歧義未硬配 139/853 |
| 事件 handler | 446；綁到表單/控制項 424/446；歧義 22/446 |
| 事件命名 | 證實 299/446（slot10：Menu/Timer/Command/Check/Option）；推定候選 63/446；未命名 84/446 |
| Proc stub 切分 | 604；body 在段內 598/604；被事件引用（唯一段）417/604；其餘 187 為非事件/歧義段 proc（Form_Load、公開 proc 等，歸屬未解） |
| 程序簽名 | 0/604（Sub/Function/參數/回傳未解；A/C/D 欄位與 header 原值保留） |
| Declare | 44：完整 name+dll 證實 40/44；組末殘筆僅 name 推定 4/44；完整簽名 0/44（sig_field 語意未解） |
| 公開成員 | 唯一 27（v38 計 28 含 ctltk16 VBDriverInstance 跨 TYPELIB 重複）；proc 推定 17、變數/物件推定 10；類別模組 2（CControls/_CControls） |
| 屬性串流 | 整鏈走完 1,315/1,316（唯一失敗 TDEMO40 XList1 class255）；屬性項 6,666，命名 6,053/6,666（VB3 同序推定 + Font），未命名 613（VB4 新增 pid 語意未解） |
| 圖片 | 79 張全數格式辨識（BMP 32、ICO 44、WMF 2、CUR 1）；無圖哨兵 37；FRX 匯出 33 檔 |
| 匯出 strict 自檢 | 300/300（VBP/FRM/BAS/FRX 檔案存在、FRM Begin/End 平衡、控制項 Begin 數、FRX offset 可解析） |
| p-code 敘述 | 0%（未解，A 路範圍；完成度估計 15.5%→約 28.5%，容器/切分口徑，不可與 VB1–VB3 嚴格口徑比較） |

Declare 明細：APHVB423 3 完整 + SetWindowPos 殘筆；ctltk16 7 完整 + WritePrivateProfileString 殘筆（與完整筆同名，可能是另一模組宣告，未去重）；T1/T2 各 15 完整（ainet16.dll）+ aiCreateModel 殘筆。其餘 7 支無 Declare entry。v38 的 16 候選（含假候選與 `\x00` 尾字元 bug）已由 entry 定案取代。

表單 caption：T1/T2 的 caption 在幾何後以 ff00（pid0）出現，已補齊（`aiNet DLL & VB40 16 bit; Example #1/# 2`）。其餘 5 張（APHVB423 frmSplash、RUMMY/GINRUM Intro、ctltk16 FSplash、SETUP1 frmMessage）head 串流整鏈走完且無 pid0，證實未存（預設/空值未解，不自創；先前看到的 "Form1" 是 pid36 LinkTopic，不是 caption）。

OCX/VBX class 255：全樣本 1 個（TDEMO40 XList1），串流 pid15 字串 `VBX.TreeListBox`、幾何 pid3 已提取，匯出保留註解 + PictureBox 佔位明標；其事件綁定未解（TDEMO40 stub 19、控制項 handler 17，差 2 疑 Form_Load + XList 事件，推定）。

## 匯出品質

FRM：巢狀 Begin/End（依 depth）、Menu 階層、Index、Caption/Text、幾何、命名屬性、Font BeginProperty、Picture/Icon FRX 參照、事件 proc 骨架（stub/body/slot/分級註解，程序體未解明標）。BAS：Declare（簽名未解註解）+ 公開成員分類 + 類別模組。VBP 引用與檔案存在性經 strict 自檢 300/300。IDE 實開未測，不宣稱可編譯。

## 回歸測試

- `test_vb4_v38.py`（B 路副本）：10/10 PASS。
- `test_decoder.py`（VB1–VB3 回歸，B 路副本，僅修測試路徑）：235 PASS、ALL PASS（`regression_decoder.log`）。
- GUI import ok；Windows 真機 GUI 未測。

## 未解（誠實列出）

- 程序簽名（Sub/Function/參數/回傳）0/604；stub A/C/D 欄位、handler y 欄位、Declare sig_field、TYPELIB kind 語意未定案。
- 描述子歧義 139/853（同鍵多表單且投票/鏈結不足以消歧），其中 handler 22 筆未綁表單；不硬配。
- 事件 slot 命名：證實僅 slot10 五類；其餘 slot 候選推定或未命名（84/446）。
- VB4 新增屬性 pid 語意 613/6,666 未命名；class255 propmap 未解。
- 5 張表單 caption 未存的預設值、6 筆 stub body 越界、187 筆非事件 proc 歸屬未解。
- p-code 敘述 0%、IDE 實開、Windows 真機 GUI、FRX 在 VB4 IDE 載入皆未測。
