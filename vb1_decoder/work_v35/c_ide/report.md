# VB 解碼器第三十五輪 C 路報告（IDE 可開證據／WinLite／VB5-VB6 轉介）

基底：v34 整合版。主程式未直接修改；本路在 `work_v35/c_ide/` 副本上修改，產出 patch 供整合。樣本只靜態分析、絕不執行；競品僅學公開宣稱。**IDE 實開未測**（本機無 VB3/VB6 IDE），以下格式對齊不宣稱 IDE 可開。

## 1. IDE 可開證據

### 1.1 真 designer 檔擴大盤點（groundtruth_v35）

排除本輪 `work_v35` 後，掃歷輪 samples extracted 散裝檔，SHA-256 去重：

- 唯一檔 1,044（重複副本 258）：FRM 635（文字 62、二進位 573）、MAK 200（多為 C/Ghostscript makefile 污染）、BAS 208、VBP 1。
- 文字 FRM：VERSION 2.00 ×49、VERSION 4.00 ×13。
- 設計區塊（≥2 屬性）896/896 字母序（v34 證據 220/220 擴大）。
- 設計屬性行 7,609（v2.00 5,578＋v4.00 2,031）**全數**為 prop 名補齊 16 欄＋`=   `＋值。
- 顏色 `&H........&` 266/266（8 位 hex＋尾 &）。
- VERSION 2.00 FRX 參照 39/39 不加引號、offset 大寫、恰 4 位 hex。
- VB MAK（以 `ProjWinSize=` 過濾）37 檔：尾段以 `ProjWinSize,ProjWinShow,IconForm,Title,ExeName` 最常見（18），但有省略 IconForm（9）、只到 IconForm（6）、加 Path/HelpFile/Command 等變體；匯出五欄尾段為常見 designer 形，非全域必要條件，strict 該項屬匯出不變量。
- VERSION 4.00 真檔：`VB.` 前綴類別、Attribute 僅 VB_Name/VB_Creatable/VB_Exposed、Font 欄小寫（name/charset/weight/size…）、LinkTopic 13/13 為 `"Form1"`（表單名各異）。
- 唯一真 .vbp 為 VB4 形式：無 `Type=` 首行，Form/Module 交錯、ProjWin 尾段。

### 1.2 匯出修正

- 設計屬性 designer 對齊：`_exp_pad_design_lines` 將表單/控制項/Font 內行 prop 補齊 16 欄＋`=   `（僅改空白不改值；prop >16 欄真檔無例，單空白分隔、推定明標）。v34 明列偏差本輪修掉。
- 生成 LinkTopic 改 designer 預設 `"Form1"`（原誤用表單名），保留 `[generated]` 標記。
- 往返檢查擴項：`frm_design_prop_alignment`（每 FRM 計 1，避免逐行灌分母）、`frm_enum_value_range`（內建類別公開值域；VBX 自訂類別不查，如 SSPanel Alignment 0–8、Shape BorderStyle 0–6、Gauge Style 3 不誤抓）、布林屬性擴列 KeyPreview/AutoRedraw/FontTransparent/MDIChild/Stretch/Sorted/WindowList/NegotiatePosition。
- strict checker v35：157→159 種（對齊逐行計、列舉值域、布林擴列）。分母增加屬新檢查，不宣稱為 IDE 可開證據增強以外之品質提升。

### 1.3 匯出往返擴大驗證（235→256 支）

新增 v34 blind 21 支，合計 256 支（VB1 85／VB2 85／VB3 86），errors 0。首跑逾時 238 支完成，續跑重算 rt/strict＋補 18 支（`export_resume_v35.py/log`）。

- 全 256：parsed_props 173,992、exported_named 164,539（94.57%）、comment 9,454、lost 0、name_known 95.92%、pictures 3,883、FRM 1,764 檔。
- roundtrip 258,063/258,084（94 種觸發；v34 為 92 種）：失敗 21 全為同容器 TabIndex 重複（原版值）。
- strict 1,888,203/1,888,231（159 種全觸發）：失敗 28＝TabIndex 重複 21＋同名無 Index 1（DISKERS progress）＋保留字名 6（v34 blind 新增：KICKSTAR 控制項名 Option ×1、WMORTPRO Text ×5；原版名，strict 保留字表過嚴之疑，保留不改名）。
- 舊 235 子集：roundtrip 239,664/239,684、strict 1,741,773/1,741,794（失敗 20 TabIndex＋1 同名無 Index，與 v34 strict 失敗 21 同構成；分母大增因對齊逐行 288,403 項等新檢查）。
- v34 blind 21 子集：roundtrip 18,399/18,400、strict 146,430/146,437。
- 新檢查全過：strict 對齊 288,403/288,403、列舉值域 11,680/11,680、布林 16,117/16,117；roundtrip 對齊 1,764/1,764、列舉值域 7,577/7,577。
- 生成 LinkTopic 7 處全為 `"Form1"`。

原版值失敗保留不假修。

## 2. WinLite token 文法

真樣本 1 支，維持**僅偵測**。本輪新否證家族（判準：消耗全部輸入容許尾 ≤16B 且輸出恰等 declared）：

- escape-byte LZ：escape 0–255 × 6 token 形 × bias 0–3 ＝ 6,144 組/segment，seg2/seg3 exact=0。seg2 最佳全消耗誤差 45（esc=231、form2、bias0）；洗牌基線（同直方圖）：同參數洗牌 117/200 亦全消耗（誤差 min 26／median 1,440），form2 全 esc/bias 洗牌 20 試最佳誤差多數 <45（最小 1）——最佳候選為多重比較巧合，不作證據
- nibble token LZ 20 組、LZRW1 形 128 組、Elias gamma bitstream 192 組、byte 變換（bit-reverse/nibble-swap/invert）後 flag-LZSS 各 40 組：exact 全 0。
- seg3 結構：小 byte（<16）比例 0.2328（seg2 0.0898）；`01 07 06` 出現 149 次（seg2 為 0）；尾段 26-byte 單位完整重複 21 次；lag3/6/26/52 byte-match 率 0.0833/0.0712/0.1063/0.0887。序列結構證實，但文法未解。
- loader/Armor 僅靜態盤點，不模擬解密、不執行。`winlite_layout` blocker 已同步本輪否證。

## 3. VB5/VB6 轉介體驗

- 結構欄位：scan 新增 `referral_kind`（vb56/vb4/vb456/dotnet）/`referral_label`/`vb_header`，MS 解壓與 UPX 解包子掃描傳播。
- VERSION 4.00 FRM、無 `Type=` 的 .vbp → VB4 辨識，明示未支援且 VB6 反編譯器支援未驗證，不假轉介（舊版誤標 VB5/VB6）。
- `Type=` .vbp、VERSION 5.00 designer 檔、VBGROUP .vbg → VB5/VB6 轉介；VERSION 1.0 CLASS .cls → VB4/VB5/VB6 未區分轉介；VB2/VB3 .mak 辨識。
- PE：bound import 目錄解析；VB5! EXEPROJECTINFO header 辨識（入口 push 錨定＋簽名掃描，lang 欄與指標範圍驗證避免資源字串誤判），無 runtime import 亦轉介且版本未區分不假定；mscoree/.NET 明確區分、不轉介 VB6 反編譯器。
- GUI：`vb_scan_for_path` 結構 helper（舊 API 相容）、狀態列新增「開啟 VB6 反編譯器網頁」鈕（複製鈕保留）、VB4/.NET 訊息不誤標 VB5/VB6。

## 4. 測試

- `test_ide_v35.py`：174 PASS / 0 FAIL（新增對齊、LinkTopic、VB4/CLS/VBG/VBP/MAK、.NET、VB5! header、隨機 VB5! 不誤判、bound import、GUI 訊息、strict 負例與 VBX 不誤抓）。
- `test_decoder_v35.py`（v34 測試對副本，路徑調整）：254 PASS / ALL PASS。
- patch 套用驗證：`patch_decoder.diff`、`patch_gui.diff` 套回 v34 備份與副本 byte-identical。

## 5. 未解／推定／跳過

- IDE 實開未測；TabIndex 重複 IDE 容忍度、MAK 裸 VBX 檔名搜尋路徑、List 空記錄 2B/4B、VB6 Client* 幾何語意維持未解。
- prop 名 >16 欄對齊形為推定（真檔/匯出皆無例）。
- VB5! header 僅辨識轉介，VB5/VB6 不區分；DLL/OCX 匯出模板深挖未做。
- WinLite 文法未解，僅偵測；不模擬 loader/Armor。
- Windows 真機 GUI 未測；開啟網頁鈕僅邏輯層，未實開瀏覽器驗證。
- 本路副本基於 v34 整合基底，其他路 v35 變更未併入，整合後量化可能微異。

## 6. 檔案

`vb1_decoder.py`、`vb1_gui.py`（副本）、`patch_decoder.diff`、`patch_gui.diff`、`strict_checker_v35.py`、`test_ide_v35.py`、`test_decoder_v35.py`、`groundtruth_v35.py/json/log`、`audit_v35.py/json/log`、`export_validate_v35.py/json/log`、`export_resume_v35.py/log`、`quantify_v35.py/log`、`exports_v35/`、`winlite_probe_v35.py/log`、`winlite_shuffle_v35.py/log`、`apply_v35.py`、`apply_strict_v35.py`、備份 `backup_v34_*.py`、`verify/`。
