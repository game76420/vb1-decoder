# VB 解碼器 v29 D 路：表單九維度 + z-order

## 結論先行

- 九維度（92 支同鏡像）：新鏡像等權 **85.78% → 86.76%**（pooled 85.36% → **86.29%**，證實 66,114 → 66,837，+723）；保守口徑（排除本輪新子帶）**85.78%**，與修前逐數重現。**兩口徑並列，不擇高。**分母全不變（forms 760、instances 14,080、visual 11,412、menus 2,532、pictures 1,327）。
- 重疊對 2,057 → 2,057；文字溢出 276/5,527 = 4.99% → 同。兩者主體為設計疊放/設計裁切（分解見下），本輪不以模型調整壓低；另揭露視覺子集：重疊對中 205 對涉及「證實不繪任何像素」者、溢出在 GUI 端已全裁切不溢框。
- 只在 `work_v29/d_form/` 工作；主程式未改（SHA 與修前相同）、未打包、未發布。樣本/runtime/VBX 只靜態分析，絕未執行。截圖為 Xvfb，非 Windows 真機。
- 競品 VB Source Code Recovery 無視覺預覽（公開宣稱，未實測）；本輪拉開的是預覽證據分級與 SSRibbon 真繪製修正，不宣稱超越未實測數字。

## 基線與產出

| 檔案 | 修前 SHA-256 | 修後（pkg_after）SHA-256 |
|---|---|---|
| vb1_decoder.py | `b0a976a1…d607` | `39e3b376…9211` |
| vb1_gui.py | `1ed76c45…6b9d` | `2863bc36…25c6` |

- `patch_decoder.diff`（289 行）、`patch_gui.diff`（318 行，含 GUI 專屬段）、`apply_patch_v29d.py`（套用到 pkg_before 副本 byte-identical 重現 pkg_after，已驗證；GUI 專屬 patch 套用位置：`vb1_gui.py` `_fp_picture_png` center 模式 + `_draw_control` 圖片分支 SSRibbon 置中，decoder 無此二段）。
- 修前量化以現行主程式重收集 92 支，與 v28 整合數字逐數重現（85.78%/pooled 85.36%），確認基線可重現。修後收集於 fallback 小修前啟動；fallback 僅在 picture 文法讀不到 AutoSize 時啟動，對 92 支結果無影響（FontMonster 已讀得 AutoSize=0、空 tail 者舊文法亦空），合成測試覆蓋。

## 本輪修正（證據分級，不灌分）

新子帶六個：

1. `font_not_drawn_irrelevant`（+468）：clean 預覽不繪者（本體/祖先 Visible=False 證實、表單外停放且幾何證實）字型無效應。Visible/幾何推定者不計；含 TextBox 等執行期輸入類（整體不繪，與 v28 空 caption 排除不同）。新增共用 `_fp_not_drawn_kinds`。
2. `color_not_drawn_irrelevant`（+110）：同判準顏色無效應（v28 明列「不繪邏輯未擴張到顏色/邊框/picture，留待鏡像裁決」，本輪一致化）。新增 `_fp_render_evidence` 寫 `color_evidence`/`border_evidence`；繪製者不晉級（CommandButton 缺存 BackColor 繪製者 1,293 仍推定）。
3. `border_not_drawn_irrelevant`（+94）：同上邊框無效應（MhCardDeck 隱藏 85 等）。
4. `overlap_nothing_z_irrelevant`（z +29）：重疊對象全為祖先/後代或「證實不繪任何像素」者（`_fp_draws_nothing_proven`：Line/Shape BorderStyle=0 證實、Label 透明+空 caption+無框證實、Image 無圖+無框+透明證實；任一欄推定即不計），z 無效應。
5. `dragicon_clean_not_drawn_proven`（picture +12）：DragIcon clean 預覽不繪（GUI extras 僅除錯模式 inset 徽章），模式無效應；`picture_mode.dragicon_clean_not_drawn` 旗標明標。
6. `ssribbon_autosize_stored_proven`（picture +10）+ 真繪製修正：SSRibbon tail 解析 bug——PictureDn（prop0x12）為 picture 型別 `<i32 len><payload>`，舊版當 4-byte 值，其後 AutoSize（0x14）被截斷，FontMonster 10 例誤判 crop。修正後讀得 AutoSize=0 已存證實（THREED.VBX MODEL prop20、預設 2、列舉）；GUI 小圖改原尺寸置中（舊版 crop 左上，新增 center 模式）。舊文法 fallback 保留（picture 文法讀不到才試，合成串流相容）。TicTacDrop 3 + FontMonster 3 tail 缺席者維持推定。

刻意不灌分：form icon fit 213（Win3.1 標題圖示縮放無靜態證據）、CommandButton BackColor 缺存繪製者 1,293（描述子預設 COLOR_WINDOW 與按鈕面灰覆寫語意未證）、字型缺存有字 caption 5,387（預設名/大小未定案；儲存 MS Sans Serif 8.25 regular 270 例 + Helv 8.25 regular 156 例，序列化非等值省略）、捲軸顏色 61（無顏色屬性證實，但軌道色 exact shade 近似）、menu 推定 8（caption 缺席/None，狀態證實但 caption 未存）、座標/大小推定 49（ff02 擴充 11、純掃描/歧義其餘，prop2 語意未解）。

## 九維度對照（92 支，兩口徑並列）

| 維度 | 分母 | 修前證實 | 修後新鏡像證實 | 保守口徑（排 v29 子帶） |
|---|---:|---:|---:|---:|
| 座標 | 11,412 | 11,353（99.48%） | 同 | 同 |
| 大小 | 11,412 | 11,353（99.48%） | 同 | 同 |
| caption | 7,497 | 7,496（99.99%） | 同 | 同 |
| 顏色 | 12,172 | 10,619（87.24%） | 10,729（88.14%） | 10,619 |
| 字型 | 9,116 | 3,260（35.76%） | 3,728（40.90%） | 3,260 |
| 邊框 | 10,572 | 10,330（97.71%） | 10,424（98.60%） | 10,330 |
| z-order | 11,412 | 8,094（70.93%） | 8,123（71.18%） | 8,094 |
| picture | 1,327 | 1,085（81.76%） | 1,107（83.42%） | 1,085 |
| menu | 2,532 | 2,524（99.68%） | 同 | 同 |
| **等權合成** | — | **85.78%** | **86.76%** | **85.78%** |
| **pooled 合成** | 77,452 | 66,114（85.36%） | 66,837（86.29%） | 66,114（85.36%） |

量測鏡像 `measure_v29.py`：預設新鏡像；`MIRROR=v28conservative` 排除本輪子帶重現 85.78%，`v27conservative`/`v26conservative` 亦保留。修前 rows 在新鏡像下同為 85.78%（新子帶皆以證據欄為門檻）。

## z-order 顯式證據查證

- runtime 三版（VBRUN100/200/300）靜態掃描：`ZOrder` 字串 0 命中；歷輪已證 runtime propmap 與 VBX MODEL 無 ZOrder 設計時屬性（只有 ZOrder 方法）。無顯式 z 欄，記錄序=繪製序維持推定明標，不晉級。
- 本輪僅以無效應子帶提升（overlap_nothing +29）；推定剩 3,279（同層/跨樹一般重疊）。

## 重疊/溢出（同口徑，誠實不變）

- 重疊 2,057 → 2,057。分解：祖先/後代 1,209、容器包含 328、裝飾包含/重疊 258、透明 Label 101、Line/Shape bbox 86、互動候選 60（GOLF 牌陣疊放等設計）、同矩形疊放 13、非視覺 2。主體為設計疊放，非幾何錯誤；205 對涉及證實不繪像素者（視覺上無疊放，子集揭露不改 headline）。
- 溢出 276/5,527 = 4.99% → 同。分解：Label 150、CheckBox 82（BioBase 76 為 255 twips 僅容方框、caption 設計裁切）、OptionButton 16、SSCommand 10、CommandButton 10。GUI 端單行/換行皆裁切（`_clip_single`/`_wrap_clip`，窄 CheckBox 回空字串），預覽不溢框；指標量的是設計裁切，不以模型調整壓低。

## 驗證

- 合成測試 `synthetic_v29.py`：19 PASS / 0 FAIL（not-drawn 三維度含推定排除、z nothing 含文字夥伴排除、SSRibbon AutoSize 解析、center PNG 置中像素）。
- 回歸：test_decoder 254 PASS（ALL PASS）、test_gui（Xvfb）86 PASS / 0 FAIL、test_samples 215 PASS / 0 FAIL（ALL PASS）。
- AST 共用段：common 50、diff 4（全既有：`_fp_parse_control_stream`/`_fp_parse_vb1_form`/`_fp_parse_vb23_record_list`/`main`）；新函數三支 decoder/GUI 同步。
- apply 重現：pkg_before 副本套 `apply_patch_v29d.py` 與 pkg_after byte-identical。
- 截圖（Xvfb，非真機）：`screenshots/fontmonster_printfrm_after.png`（SSRibbon 小圖置中，X 圖示在框中央）。已親自檢視。

## 未解（誠實列出，不宣稱完成）

- 字型缺存預設（有字 caption 5,387 推定）：描述子無 font default dword、儲存等值例存在，預設名/大小未定案。
- CommandButton BackColor 缺存塗色（1,293）：按鈕面覆寫語意未證。
- form icon fit 213、DragIcon 除錯徽章位置、SSRibbon tail 缺席 6、menu caption 缺席 8、座標推定 49/未解 10、caption 推定 1。
- z-order 記錄序推定 3,279：無顯式欄，runtime 建立序未直接證實。
- 重疊/溢出設計主體不降；Windows 真機 GUI 未測。
