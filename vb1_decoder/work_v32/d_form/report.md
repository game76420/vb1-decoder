# 第三十二輪 D 路報告（表單九維度）

## 結論

- 九維度新鏡像等權證實率 **88.23%**（修前 88.00%，+0.23 個百分點）；
  pooled **68,077/77,452 = 87.90%**（修前 67,852/77,452 = 87.61%，
  證實 +225）。
- 保守口徑（`MIRROR=v31conservative`，排除本輪新子帶與新證實）
  等權 **88.00%**、pooled 67,855/77,452 = 87.61%。pooled 比修前
  多 3：SSDir/SSFile/VBMailslots 真幾何修正的連帶（z 祖先/不繪
  分類 +2）與 TurboThought ComboBox 空 Text 證實 +1（保守標記
  為避免誤扣修前已證實的同類 2 例而收窄，見下）。兩口徑並列不擇高。
- 分母不變：92 支、760 表單、14,080 實例、visual 11,412、
  menus 2,532、pictures 1,327；收集 errors 0。
- 重疊對 2,057（不變）、文字溢出 276/5,527 = 4.99%（不變，
  同模型修前修後）；主體為設計疊放/裁切，不以模型調整壓低。
- 主程式未改（根目錄 SHA-256 與 `work_v32/backup_v31_*.py` 相同：
  decoder `f2ee3842…e30d`、gui `1848cc25…b691`）、未打包、未上傳；
  樣本/runtime/VBX 只靜態分析，絕未執行。Windows 真機未測。

## 逐維度對照（修前 → 修後新鏡像；保守口徑等權 = 修前）

| 維度 | 分母 | 修前證實 | 修後證實 | 增量 | 修後推定/未解 |
|---|---|---|---|---|---|
| 座標 | 11,412 | 11,368（99.61%） | 11,380（99.72%） | +12 | 22 / 10 |
| 大小 | 11,412 | 11,368（99.61%） | 11,380（99.72%） | +12 | 22 / 10 |
| caption | 7,497 | 7,496（99.99%） | 7,497（100.00%） | +1 | 0 / 0 |
| 顏色 | 12,172 | 10,805（88.77%） | 10,824（88.93%） | +19 | 1,337 / 11 |
| 字型 | 9,116 | 4,499（49.35%） | 4,546（49.87%） | +47 | 4,569 / 1 |
| 邊框 | 10,572 | 10,524（99.55%） | 10,543（99.73%） | +19 | 19 / 10 |
| z-order | 11,412 | 8,151（71.42%） | 8,266（72.43%） | +115 | 3,136 / 10 |
| picture | 1,327 | 1,113（83.87%） | 1,113（83.87%） | 0 | 213 / 1 |
| menu | 2,532 | 2,528（99.84%） | 2,528（99.84%） | 0 | 4 / 0 |

增量合計 +225（pooled 口徑）。

## 本輪修正（證據與普查）

1. **長尾 VBX 文法補齊（座標/大小各 +12，連帶顏色/邊框/字型）**：
   靜態解析隨包 VBX/DLL 的 MODEL struct（defname/class/parent/
   pprops/pevents，未執行）取得 propmap，補齊型別表後串流整鏈
   走完、幾何錨定：
   - SSDir（SS3D2.VBX，46 props）：BorderStyle4 自訂預設 1、
     Fore5、Font14、Back37、Caption43。舊型別 prop4=i32 為
     solver 誤型，舊掃描幾何 [7425,7681,8191,8447] 為垃圾值，
     真幾何 [2520,720,2295,1380]。
   - SSFile（63 props）：Border4 預設 1、Fore5、Back42；
     真幾何 [240,720,2175,1920]（舊 [7937,8195,8448,8704] 垃圾值）。
   - SSDrive（43 props）：無 BorderStyle、Fore4、Back32、Font13。
   - SSMenu（SS3D3.VBX，24 props）：Fore10、BevelTopMenu11/
     BevelDropdown12 預設 0、Font4，無 BorderStyle。
   - MhFileList（MHEN200.VBX，pprops@7978，78 props）：
     Back21、Fore22、Caption39、Border40、Font14。
   - csPicture（CSPICTUR.VBX 三變體 pprops@1522/1638/1760）：
     Back2、Fore3、Caption9、Font11、Border21、Picture26。
   - Gauge（GAUGE.VBX）：Left2、Back12、Fore13、Inner14–17、
     Min18/Max19、Style21、Autosize22、Picture24、TabIndex25、
     NeedleWidth27（prop26 為 u8，合成測試抓到誤設 u16 後修正）。
   - ClfFld100（field100.dll，14 props）：Back2、Left3、TabIndex7、
     cx/cyField9–12、CharSet13；無 FontName/BorderStyle/ForeColor
     槽，移出幾何擴充類別（同 Grid/HMeter v30 定案）。
   - VBAScroll（VBASCROL.VBX，19 props）、Init（INICON2.VBX）、
     VBMailslots（MSLOT1.VBX）：無顏色/邊框槽，入無邊框/無顏色
     MODEL 表；VBMailslots 真幾何 [2820,60,30,30]
     （舊 [15371,7680,7680,1280] 垃圾值）。
   - ComboBox TabStop29 bool（runtime propmap 序號）：FontMonster
     2 例空 Text 後接 TabIndex18/TabStop29/ff00，舊型別表缺 29
     使空 Text 守衛整鏈驗證失敗、str-overrun 假失敗；補齊後
     座標/邊框/顏色/字型連帶證實。TurboThought 同類 2 例修前
     已走完，保守口徑以 TAIL 空標記區分、不誤扣。
2. **Mh3dButn ForeColor26（caption +1，連帶座標/邊框/顏色/字型）**：
   LabStats MhNewButn 串流 `1a ffffff00`（白）後接 28 bool、
   34–39 i16、40–42 pic、44–46/49 color、50 pic 整鏈走完；
   舊 u16 型別截斷致 prop0 假失敗、caption 降推定。補
   type 26=color 後 caption 空字串證實，caption 維度推定歸零。
3. **顏色槽補齊（顏色 +19）**：MODEL 顏色槽 MhFileList21/22、
   csPicture2/3、SSDir37/5、SSFile42/5、SSDrive32/4、SSMenu10
   （僅 fore）、ClfFld100 2（僅 back），GUI 清單類
   （MhFileList/SSFile/SSDir/Editor/MhInput）與 SSDrive 填底
   改照已存 back（缺存白）。stored +9、default +7、
   無顏色槽固定 +3，stored_inferred −3。
4. **邊框槽/預設（邊框 +19）**：SSDir4/SSFile4/MhFileList40/
   csPicture21 BorderStyle 預設皆 1（stored +4、default +4）、
   SSMenu bevel +1、無邊框 MODEL 表加 SSDrive/VBAScroll/Init/
   VBMailslots/ClfFld100（+7）、Mh3dButn bevel 色 +1、
   ComboBox 固定 chrome +2。
5. **字型新子帶（字型 +47）**：
   - `font_no_glyphs_whitespace_proven` +41：caption/Text 為
     單/雙空格且儲存證實（ff00-seq/prop11-seq）、無解析字型，
     空格無字形、字型無效應。普查候選 50 例（Label23、
     TextBox17、Frame9、ComboBox1）；Frame 9 例排除（群組框
     caption 空格寬影響邊框缺口），不計。
   - `font_no_font_property_fixed_proven` +2：ClfFld100 MODEL
     無字型槽、文法走完。
   - 連帶：Mh3dButn 空 caption +1、ComboBox 空 Text +3。
6. **z 新子帶（z +115）**：
   - `overlap_nothing_self_z_irrelevant` +104：本體
     draws-nothing-proven（Image88 無圖+Border0+透明、Label15
     透明空、其餘 1）且與他者重疊——v29 只計「重疊對象不繪」，
     本輪補本體方向，本體不繪則 z 無效應。
   - `overlap_painted_subset_disjoint_v32_z_irrelevant` +9：
     Shape 本體繪製子集對稱不交、透明 Label 已存字型 >9.75pt
     以 1.5em 字形帶高延伸不交（WordWrap True 24 例排除，
     僅 False 已存/預設證實者入帶）。
   - 連帶：祖先/後代 +2、不繪 +1、v31 子集 −1（幾何修正後
     分類移動）。

## 重疊/溢出分類（同口徑，修前修後不變）

- 重疊對 2,057：祖先/後代 1,209、容器包含 328、裝飾包含 150、
  裝飾重疊 108、透明 Label 101、Line/Shape bbox 86、
  互動候選 60、同矩形疊放 13、非視覺 2。主體為設計疊放，
  真幾何修正（SSDir/SSFile/VBMailslots）未改變總數。
- 文字溢出 276/5,527 = 4.99%：Label150、CheckBox82、
  OptionButton16、SSCommand10、CommandButton10、SSPanel4、
  SSCheck3、SSOption1；BioBase 81 為主（設計裁切）。
  字族替代量測模型不調整壓低。

## 刻意不灌分（查證後維持推定）

- 字型缺存預設（有字 4,569 推定）：runtime 無 font default
  證據、form 字型繼承未證。不晉級。
- CommandButton BackColor 缺存 1,293：描述子預設與按鈕面灰
  覆寫語意未靜態證實。
- Form icon fit 213：BorderStyle 分布 1:99、缺存（預設 2）:71、
  3:40、0:3；BorderStyle=0 僅 3 例，icon 不繪論證弱，未採用。
- z 一般重疊 3,136：無顯式 z 欄，記錄序推定。
- 座標長尾 22：vsInForm7（MODEL 55 props 已解析，但
  ConvInfo53 尾段未解、幾何無 Width/Height 槽，本輪不補）、
  MhSpread/MHChart 自訂陣列、MhInput 對齊推測、MhTool 圖片
  陣列、vsPrinter/VideoSoftAwk/IndexTab、TxtWnd（無 MODEL）、
  TextBox42 DataField 型別未證、MhInvisible 錨定不一致等。
- VBMsg MessageList12 陣列文法未補（543B 多零），負結果。
- VBAScroll 幾何 [0,6,60,1792] 無 Width/Height 槽證據修正，
  維持原值明標。
- Menu 推定 4：level0、caption 缺存、unknown_tail 非空
  （ffff00 / ffff01310c / ffff01a12f / ffff01212c），維持推定。
- Frame 空白 caption 9：邊框缺口受空格寬影響，不入字型帶。

## 驗證

- 合成測試 `synthetic_v32.py`：55 PASS / 0 FAIL（11 條真串流
  hex 在 decoder+gui 皆 parse_ok 且錨定幾何正確；字型空白/
  Frame 排除/推定 caption 排除/Text 有字排除、z 本體不繪/
  Shape 對稱/實心 Shape 排除/透明 Label 大字型帶/WordWrap
  True 排除）。
- 回歸（pkg_after 副本）：test_decoder 254 PASS、test_gui
  （Xvfb）86 PASS、test_samples 215 PASS，FAIL 0（同 v31 整合數）。
- `apply_patch_v32d.py` 套用到 backup 副本與 pkg_after
  byte-identical（cmp 驗證）；decoder 19 處、gui 21 處
  （共用段同步，GUI 專屬僅清單填底改 back）。
- 截圖（Xvfb，非 Windows 真機，逐張分開）：
  `shots/ves_frmopensave.png`（SSDir/SSFile/SSDrive 真幾何+
  清單白底）、`shots/labstats_mainmenu.png`（Mh3dButn 工具列
  空 caption+bevel 色）。預覽標頭仍顯示 v31，版號由整合輪更新。

## 產出

- `patch_decoder.diff`（381 行，相對 `work_v32/backup_v31_decoder.py`）
- `patch_gui.diff`（405 行，相對 `work_v32/backup_v31_gui.py`）
- `apply_patch_v32d.py`、`measure_v32.py`（含 v31 保守鏡像）、
  `collect_v32.py`、`synthetic_v32.py`、`overflow_v32.py`、
  `analyze_v32.py`、`screenshot_v32.py`、probe 腳本與 MODEL
  解析 logs、rows/measure/analyze/overflow logs、shots/

## 未解

字型預設、CommandButton 底色、form icon、z 一般重疊、座標長尾
（vsInForm 等，見上）；Windows 真機 GUI 未測、IDE 實開未測
（整合輪事項）。
