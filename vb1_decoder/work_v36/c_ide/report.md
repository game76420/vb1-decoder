# VB 解碼器第三十六輪 C 路報告（IDE 可開證據／WinLite token）

基底：v35 整合版。主程式未直接修改；本路在 `work_v36/c_ide/`
副本上修改，產出 patch 供整合。樣本/runtime 只靜態分析、絕不
執行；競品僅學公開宣稱。**IDE 實開未測**（本機無 VB3/VB6 IDE），
以下格式對齊不宣稱 IDE 可開。

## 1. strict 失敗 28 項攻堅（v35 整合 256 支）

構成：TabIndex 同容器重複 21 檔、保留字名 6、同名無 Index 1。
逐項明細稽核（`audit_v36.py/log`，exports_integrated 全掃）：

- **保留字名 6 = 檢查器過嚴（已修正）**：WMORTPRO TextBox 陣列
  名 `Text`（Index 0–4）＋事件程序 `Text_Change(Index)`、
  KICKSTAR Menu 名 `Option`（子選單 Optionmenu_Click）皆原版
  VB2 值，情境關鍵字/屬性名非保留字。256 支匯出普查保留字名
  命中僅 Text/Option（加既有 Index 先例共三詞）；strict v36
  移除此二詞判定，其餘屬性名（Name/Caption/Value…）無原版
  證據、保守保留待證據。此為檢查器口徑修正，非匯出品質提升，
  分開揭露。
- **同名無 Index 1 = 檢查器誤計（已修正）**：DISKERS
  Progres2.FRM 根表單 `Progress`＋Label `Progress` 原版同名，
  非控制項陣列缺 Index。`dup_name_has_index` 改不計根表單名；
  `frm_dup_name_index_valid` 同步修正「全排除同名控制項」bug
  （改只排除根表單本身一筆）。
- **TabIndex 21 檔/27 組 = 原版值（保留不改值）**：重複組
  控制項 Label 27/54、PictureBox 7、TextBox 6、SSPanel 3、
  ComboBox 3、CheckBox 2、CommandButton 3 等；序列多為
  0..n-1 僅一組重複＋一號缺漏（如 TRIO dup4/missing34、
  BLINC 三檔 dup1/missing0、WALLPEEP dup12/missing3），
  EditConf PictureBox 工具列 0–3 與其他控制項重疊。
  **容器語意假設否證**（`tab_container_probe.py/log`）：改以
  最近 VB 容器祖先（Form/Frame/PictureBox）為 tab 容器、
  VBX 面板透明，256 支舊口徑 21 檔/27 組→新口徑 23 檔/29 組
  （解決 0、新壞 GTG/WMORTPRO SchedSet），維持直接父層口徑。
  改值重編號會破壞原版語意，不假修；改以 IDE 風險盤點揭露
  （下節）。IDE 載入容忍/重編號無公開證據、實開未測。

## 2. 匯出 IDE 載入風險盤點（解碼器 patch）

`_exp_ide_risks` 逐表單盤點寫入 `export_stats.ide_risks`
（+count/forms）與復原報告.md 專節「IDE 載入風險盤點（原版值
保留，IDE 實開未測）」：`tabindex_dup`（容器路徑/值/控制項）、
`contextual_name`（Text/Option/Index，原版證據有例）、
`reserved_name`（其餘保留字/屬性名，無先例）、
`form_control_same_name`、`dup_name_no_index`。原版值一律
保留不改名不改值；無風險時報告明示無並重申實開未測。
量化：277 支共 37 項 / 15 支樣本（tabindex_dup 27 組、
contextual_name 9、form_control_same_name 1；reserved_name/
dup_name_no_index 0）。

## 3. 格式逐欄對照擴項＋擴支數

- 真 designer 檔擴大盤點（`groundtruth_v36.py/json/log`，含
  work_v35 extracted）：唯一檔 1,113、唯一 FRM 684、文字 FRM 66（VERSION 2.00 53／
  4.00 13，二進位 618）；設計區塊 952/952 字母序、設計行
  8,006（v2.00 5,975＋v4.00 2,031）；TabIndex 同容器重複
  0 檔、保留字名 0、同名無 Index 0（BeginProperty Font
  誤計已修正）。
- strict v36 新增 4 種（159→163，逐欄公開值域＋匯出稽核
  `audit_fields_v36.py/log`）：`frm_borderstyle_range` 內建
  Label/TextBox/PictureBox/Image/Frame/ListBox/ComboBox 等
  BorderStyle 0–1（稽核 Label 1,677/PictureBox 1,283/
  TextBox 634/Image 111 全 0/1）、`frm_linkmode_range` 0–3、
  `frm_value_range` CheckBox/OptionButton Value −1..2
  （VBX SSCheck/SSOption 255 不查）、`frm_nonnegative_prop`
  Interval/MaxLength/DrawWidth/BorderWidth/Columns/
  HelpContextID 非負。分母增加屬新檢查，不宣稱品質提升。
- 匯出往返擴大驗證 256→277 支（+v35 盲測 21，VB1/2/3 各 7，
  `export_validate_v36.py` 首跑中斷後 `export_resume_v36.py`
  續跑合併）：errors 0、parsed_props 189,103、exported_named
  178,625（94.46%）、comment 10,479、lost 0、pictures 4,035。
  - 全 277：roundtrip 277,851/277,872（94 種）、strict
    2,044,960/2,044,981（163 種全觸發）；失敗皆僅 TabIndex
    同容器重複 21 檔（原版值，見 §1）。
  - 舊 256 子集：roundtrip 258,521/258,542（與 v35 整合相同）、
    strict 1,898,221/1,898,242（v35 為 1,892,499/1,892,527，
    159 種失敗 28；分母差為新檢查 5,715 項，失敗 28→21 為
    檢查器口徑修正 7 項，分開揭露非匯出改值）。
  - v35 盲測 21 子集：roundtrip 19,330/19,330、strict
    146,739/146,739，失敗 0。
  - 新檢查全過：borderstyle_range 3,841/3,841、linkmode_range
    378/378、value_range 212/212、nonnegative_prop
    1,550/1,550。

## 4. WinLite token 新假設（全否證，維持僅偵測）

`winlite_probe_v36.py/log`，判準消耗全部輸入（容許尾 ≤16B）
且輸出恰等 declared，seg2 14,837→24,128、seg3 6,104→52,668：

- OPTLOADER LZ 文法重用（offset 0–16）：兩 segment 皆失敗。
- PKLite NE 文法重用（補 0x80 頭/不補 × offset 0–16）：exact 0。
- PackWin LZ 文法重用（offset 0–16）：exact 0。
- LZO1X-1 形（自寫解碼器，手工向量 literal+end 自測通過，
  offset 0–16）：exact 0。
- word-token LZ（u16 flag bit15/0 × literal bit × offset/length
  分割 11/4、12/3、10/5、13/2 × bias，256 組/segment）：
  exact 0、無全消耗候選。
- LZ78 (index,char) 對形 8 組、 BPE 表頭 3 形：exact 0。
- 預置字典 flag-byte LZSS（字典 seg1 明文尾/零/空白 × 144 組）：
  exact 0（seg3 最佳全消耗誤差 33,157）。
- raw DEFLATE＋預置字典 seg1（zdict，offset 0–16）：無 >64B 輸出。
- 未測明標：PKWARE Implode (DCL)（Huffman 表格憑記憶實作
  風險高，否證不可靠）、QuickLZ（格式細節未查證）。
- `winlite_layout` blocker 已同步本輪否證。loader/Armor 僅
  靜態盤點，不模擬解密、不執行。

## 5. 測試

- `test_ide_v36.py`：187 PASS / 0 FAIL（新增 IDE 風險盤點、
  strict v36 修正/新欄位負例、VBX 不誤抓）。
- `test_decoder.py` 副本版：254 PASS / ALL PASS。
- patch 套用驗證：`patch_decoder.diff`、`patch_strict.diff`
  套回 v35 備份與副本 byte-identical（`verify/`）。GUI 未改。

## 6. 未解／推定／跳過

- IDE 實開未測；TabIndex 重複/表單控制項同名/情境關鍵字名
  之 IDE 容忍度未解（已盤點揭露、原版值保留）。
- 保留字表其餘屬性名（Name/Caption/Value 等）無原版證據，
  保守保留；真檔/匯出皆無例。
- WinLite 文法未解，僅偵測；Implode/QuickLZ 未測明標；
  plain WinLite 樣本無來源。
- Windows 真機 GUI 未測；本路副本基於 v35 整合基底，
  其他路 v36 變更未併入，整合後量化可能微異。

## 7. 檔案

`vb1_decoder.py`（副本）、`patch_decoder.diff`、
`patch_strict.diff`、`strict_checker_v36.py`、`test_ide_v36.py`、
`audit_v36.py/log/json`、`audit_fields_v36.py/log`、
`tab_container_probe.py/log`、`groundtruth_v36.py/json/log`、
`export_validate_v36.py/json/log`、`exports_v36/`、
`quantify_v36.py/log`、`winlite_probe_v36.py/log`、
`apply_v36.py`、`apply_strict_v36.py`、備份
`backup_v35_decoder.py`/`backup_v35_gui.py`、`verify/`。
