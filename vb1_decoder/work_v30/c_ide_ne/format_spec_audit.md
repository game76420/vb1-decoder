# IDE 匯出格式逐欄對照公開規格（v30-C，實開未測）

本機無 VB3/VB6 IDE，**IDE 實開未測**；下表為格式層對照，
不宣稱 IDE 可開已證實。依據分級：公開規格/文件、語料真檔、
推定（明標）。

## 公開來源

- fileformats.org「VB file format: VB6 forms and projects」：
  VERSION 5.00（VB5/6）/2.00（VB3，無 library prefix）、
  `Object = "{GUID}#major.minor#flags"; "file.ocx"`、
  `Begin Library.Class Name … End`、屬性 `Name = value`
  （數字/字串雙引號跳脫/&H 色碼/-1 True 0 False/FRX 參照）、
  `BeginProperty … EndProperty`、Attribute 五欄後接程式碼。
- PRONOM fmt/1548（Visual Basic MAK File 3 or earlier）：
  MAK 為文字專案檔，尾段簽名
  `ProjWinSize=… ProjWinShow=… IconForm="Form…`。
- Microsoft KB Q131453（VB3 + SourceSafe）：專案含
  .FRM/.FRX/.BAS/.MAK；圖形（bitmap/icon/metafile）存 .FRX；
  表單/模組預設 binary、可 Save as Text。
- Microsoft VB6 文件「Setting the Tab Order」：TabIndex
  決定 tab order、變更時 IDE 自動重編號、最高值 =
  tab order 控制項數-1、不能取得焦點者無 TabIndex。
- Microsoft KB 136877：VB3 不支援長檔名（8.3）；
  8.3 為 Win95 前 FAT 慣例。
- 語料真檔：SCROLL-1/VISDATA 等真 MAK（裸 VBX 行、全路徑
  VBX 亦見）、真 FRM VERSION 2.00、FRX u32 長度記錄、
  FRX 參照不加引號 hex offset（MAK 目標）。

## 逐欄對照

| 檔案/欄位 | 匯出形狀 | 依據 | strict 檢查 |
|---|---|---|---|
| MAK 檔案清單行 | 裸檔名行（FRM/BAS/VBX/DLL），首表單=啟動 | 真 MAK；KB Q131453 | project_files_exist/no_dup/no_orphan |
| MAK 檔名 | 8.3 截斷+碰撞尾綴（VBX 去掃描前綴 v30） | VB3 無 LFN（KB 136877） | mak_filename_83/project_filename_83/vbx_no_prefix_dup |
| MAK ProjWinSize | `100,373,248,215` 生成預設 | PRONOM 尾段；真 MAK 形狀 | mak_meta_/projwinsize_format/meta_order |
| MAK ProjWinShow | `2` | 同上 | mak_meta_/projwinshow_format/meta_order |
| MAK IconForm | `IconForm="首表單"`（真檔可缺） | PRONOM 尾段 | iconform_known/is_first/meta_order |
| MAK Title/ExeName | 引號字串、ExeName .EXE/.SCR | 真 MAK | mak_meta_/exename_format/meta_quoting |
| VBP Type/Reference/Object | `Type=Exe`、Reference `*\\G{GUID}#x.y#z#path#desc`、Object `{GUID}#x.y#0; FILE.OCX` | fileformats.org | vbp_type/reference/object_format |
| VBP Form/Module | `Form=x.frm`、`Module=Name; x.bas` | fileformats.org | project_files_exist/vbp_module_name_matches_bas |
| VBP IconForm/Startup/Title/ExeName32/Name/HelpFile/Command32/HelpContextID/CompatibleMode | 引號字串 | 公開 VBP 範例（推定欄位齊全） | vbp_meta_*/meta_quoting/name_identifier/exename32_format |
| VBP 設計器數值欄（MajorVer…MaxNumberOfThreads、AutoRefresh） | 無引號整數、[MS Transaction Server] 區段 | 公開 VBP 範例（推定） | vbp_designer_field_*/numeric_field/section_known |
| FRM VERSION | MAK 目標 2.00、VBP 目標 5.00 | fileformats.org | frm_version_line/target |
| FRM Object 行（VB6） | `Object = "{GUID}#x.y#0"; "FILE.OCX"`，VERSION 後 Begin 前 | fileformats.org | frm_object_line_format/object_in_vbp |
| FRM Begin/End | `Begin Class Name` 巢狀、根 Form/MDIForm（VB6 VB.Form/VB.MDIForm） | fileformats.org | frm_blocks_closed/end_balance/root_*/begin_* |
| FRM 屬性行 | `Name = value`、同區塊不重複、列舉整數、布林 -1/0、&H 色碼、字串引號跳脫、尺寸非負 | fileformats.org | prop_name_ident/no_duplicate_props/enum/boolean/hex/string_quotes/size_nonnegative |
| FRM BeginProperty Font | 七欄 Name/Size/Charset/Weight/Underline/Italic/Strikethrough；內建類別無 GUID、自訂帶 StdFont GUID | fileformats.org；語料 | beginproperty_known/font_fields_complete/font_guid_rule/font_size/weight |
| FRM Menu | 父層 Menu/Form；屬性限 Caption/Index/HelpContextID/Checked/Enabled/Visible/Shortcut/NegotiatePosition/WindowList（VBX 自訂選單除外）；Shortcut 文字 token（^X/+{F1}…非數值） | 語料真 FRM；MenuAccelConstants 公開表 | menu_parent/menu_prop_known/frm_shortcut_token_format |
| FRM TabIndex/Index | 非負；TabIndex 同容器唯一（v30 容器範圍）；同名控制項 Index 全有/唯一/同類別 | MS Tab Order 文件；容器範圍推定+原版跨容器證據 | frm_tabindex_unique/nonnegative/index_nonnegative/dup_name_has_index/dup_name_index_valid |
| FRM Attribute（VB6） | 五欄 VB_Name/GlobalNameSpace/Creatable/PredeclaredId/Exposed 順序、VB_Name=根名、在程式碼前 | fileformats.org | frm_attribute_* |
| FRM/BAS 程式碼 | Sub/Function 與 End 配平、Type/Enum 配平、Declare 含 Lib、Alias 引號 | VB 語法公開文件 | frm/bas_proc_balance/type_enum_balance/declare_* |
| BAS Attribute（VB6） | 首行 `Attribute VB_Name = "模組"`、已知集合 | fileformats.org | bas_attribute_* |
| FRX 參照（MAK） | `NAME.FRX:HEX` 不加引號、offset 大寫 hex | 真 FRM | frx_ref_quoting/offset_hex_uppercase/name_case_exact |
| FRX 參照（VB6） | `"$Form1.frx":0000` 字串屬性帶 $、圖片不帶 | 公開 FRX 範例 | frx_string_dollar_prefix/ref_quoting |
| FRX 記錄 | 自 offset 0 起無縫隙/重疊、精確覆蓋、無孤兒、圖片魔數（BMP/ICO/GIF/WMF/JPEG、StdPicture CLSID） | KB Q131453（圖形存 FRX）；記錄形狀語料真檔 | frx_starts_at_0/no_gap_overlap/exact_coverage/no_orphan/record_parse/picture_magic/file_exist |
| 文字編碼/行 | CRLF、檔尾 CRLF、行長 ≤1023 byte、cp950 混合回讀一致、無 ????、無控制字元 | VB 單行上限公開文件；編碼推定（zh-TW ANSI） | *_crlf/text_final_crlf/line_length/encoding_roundtrip/no_qmark_run/no_control_chars |

## 未證實/推定（明標）

- VBP 設計器欄位齊全與值為公開範例推定，非原專案證據。
- ProjWinSize 為生成預設值，非原專案視窗狀態。
- cp950 混合編碼在非繁中 ANSI IDE 可能亂碼（結構 ASCII 不受影響）。
- TabIndex 同容器重複（原版值）與 MAK VBX 裸檔名搜尋路徑，
  IDE 容忍度未測。
- MDIForm 判定、FRM 設計區註解行容忍度未測（既有風險）。
