# VB 解碼器第四十一輪 F 路：新盲測 21 支（含 VB4，v40 本體量測）

日期：2027-01-01。工作目錄 `work_v41/f_blind/`。盲測先用 v40 本體
（`work_v41/backup_v40_decoder.py` SHA-256 `df871c01…391c`，與本目錄
副本修前相同）量測，**未改主程式、未改版號**；發現一個通用 bug
（N1 全選單 VB4 表單整張丟棄，mark5 記錄＋head byte 0x14 雙重
擋下），副本修法附 `patch_decoder.diff`（相對 backup_v40），
`patch_gui.diff` 空（GUI 無需改）。樣本/runtime 只靜態分析、絕不
執行、不打包、不上傳；來源全登記 `sources.json`（selected 21、
excluded 3,016 exe 項）。交付：`blind_before.json/.log`、
`blind_after_patch.json/.log`、`probe_blind.json/.log`、`sources.json`、
`verify_selected.log`、`patch_decoder.diff`、樣本 `samples/`
（含未選候選，整合量化用 selected 路徑即可）。

## 結論先行

1. **新盲測 21 支**（VB1 4／VB2 5／VB3 6／VB4 6）。exe SHA-256 不在
   既有 22,622 hash 盤點（v40 盤點＋v40 f_blind 試取/已選＋work_v40
   其他路＋work_v41 其他路啟動時狀態，`inventory.py`）、basename 不在
   既有語料、archive ID 不在歷輪已用 18,478 ID（CD 內層另排除
   inner630＋歷輪已試 inner zip basename 3,517）；21 支 zip/exe hash、
   NE import 版本逐支複驗（`verify_selected.log` ALL OK）。
2. VB1–VB3（15 支）v40 本體 restored **27,419/28,267＝97.00%**、
   **desync 0**、表單 74、控制項 1,253、parse_error **5**（全 ORBITAL
   SSPanel VBX）、unknown（敘述 reason）**14**（全 Socbase）、
   family（敘述 reason）**8**（VB2 PROP/CTL 0x4afd）、comment_only 425。
   高於 v40 盲測 93.97%（本批無 WINGEN 型間接呼叫大程式；Socbase
   佔分母 77% 且 98.07%）。
3. 分版：VB1 **74.19%**（1,187/1,600，未還原 413 全 comment_only，
   低於語料 VB1 81.19%，見 K1）、VB2 **99.29%**（1,257/1,266，
   family 8）、VB3 **98.32%**（24,975/25,401；扣 Socbase 後其餘
   5 支 3,731/3,740＝99.76%）。
4. VB4 16-bit（6 支，另列分母不混敘述口徑）：辨識 **6/6**
   （NE import VB40016 證實）、表單 **62/63**（_IID_ 63；缺 1＝
   TRUCKLOG frmMainMenu 全選單表單，N1）、控制項 **770 全命名**、
   幾何 602、caption 485、選單 2、表單 caption 61/62、表單幾何
   62/62、圖片 26、字串字面值 1,703、公開成員 37、Declare 完整
   name+dll **8/12**、匯出 6/6、未知類別 0xff 控制項 5（全 TRUCKLOG）；
   程序 thunk 476、resolved **476（100%）**、unresolved 0、
   desync 程序 **0**；token 28,219、proven-oplen **28,120（99.65%）**、
   inferred 99（IMPLODE 43＋TRUCKLOG 53＋其餘 3）；語意證實
   26,382（93.5%）/推定 220/未知 1,617（TRUCKLOG 1,209 佔 75%）；
   偽 Basic restored **204/482（42.3%，BOS 切分嚴口徑）**；
   描述子 719（證實匹配 406/推定 157/歧義 156，歧義幾乎全
   TRUCKLOG 因主表單缺失，N1 修復後見下）、事件綁定 350/382
   （命名證實 382/382）、屬性串流整鏈 475/832、props 命名
   3,631/4,063、partial 表單 1（TRUCKLOG frmLoading 零控制項，
   v40 N1 修復保留明標）。多樣性明標：VB4 6 支中 5 支來自
   CICA 1997-08 Ultimate 兩片 shareware CD（實務/螢幕保護程式，
   非書籍範例，較 v40 書籍範例多樣）、1 支 VBPJ Sampler 1996
   期刊程式碼；eng207 為 ENG20x 同系列 9 支中依同系列規則只取 1。

## 1. 選樣

盤點（`inventory.py`）：hash 22,622、archive ID 18,478、inner630 628、
inner_tried 3,517。來源池查詢（`search_pools*.py/.log`）：VB4 書籍
CD 標題搜尋 fresh 0（歷輪已用盡），改新角度：VBPJ 期刊 CD、
Master VB3、Toolbox、Multimedia 1994、CICA 1994-09/1996-08 disc2/
1997-08 disc1+2、Simtel for Windows 1996、Que Platinum 1995
（`probe_cds.py/.log` 探測 listing；Toolbox listing 被 IA 截斷
226,691 B 只得前段 363 項、Butterfly/CICA 1995-02 listing 失敗
明標未用）。試取批次（量測前定案）：vbpj1995 exe140＋zip79、
sampler1996 exe93＋zip94、mastervb3 exe84、multimedia1994 exe76、
toolbox1996 exe28（截斷 listing）、cica199409 zip stride6 428、
simwin0696 zip stride2 406、cica199608d2 zip stride2 473、
cica199708d2 zip523＋exe71、cica199708d1 zip429、queplat95
exe stride2 149＋zip198，共試取 3,271 筆候選
（`candidates_*.json` 15 檔、`fetch_*.log`）。VB4 fresh 主要來自
CICA 1997-08（disc1+2 共 14 支含 ENG 同系列 9），證實 1997
shareware CD 仍有 VB4 16-bit 實務程式（v40 CICA 1996/97-02 為 0，
年份/片別差異明標）。
選樣規則量測前定案（`make_sources.py`）：fresh hash、basename
未見、distinct zip+basename 取最大 exe、非 installer、競品/runtime
排除、exe≤2MB、每版依 exe bytes 排序等距取樣、VB4 表單名
Jaccard≥0.8 同族跳過＋**v41 追加同系列規則**（同 archive＋同
inner 目錄＋basename 去數字相同只取 1，量測前定案，ENG20x 9→1）；
pool distinct VB1 11／VB2 5／VB3 173／VB4 16（`pool_check.log`），
配額 VB1×4/VB2×5/VB3×6/VB4×6＝21。VB2 pool 僅 5 支全取，
密度枯竭明標。

| 樣本 | 版 | v40 restored | desync | 來源 | exe SHA-256（前16） |
|---|---|---|---|---|---|
| BURGLAR | VB1 | 18/26 69.23% | 0 | Visual_Basic_Toolbox_P.I.E._1996 inner ANIMATN/BURGLAR/BURGLAR.EXE | `9f34e3f4e10ac7d7…` |
| metademo | VB1 | 399/532 75.0% | 0 | CICA_Shareware_for_Windows_Walnut_Creek_September_1994 inner WIN3/PROGRAMR/VBASIC/METALIB.ZIP | `81bd051afadb1348…` |
| ORBITAL | VB1 | 267/385 69.35% | 0 | Visual_Basic_Toolbox_P.I.E._1996 inner ANIMATN/ORBIT/ORBITAL.EXE | `f40cfda545d4e5a7…` |
| CLASSTM | VB1 | 503/657 76.56% | 0 | Visual_Basic_Toolbox_P.I.E._1996 inner ANIMATN/CTHC10/CLASSTM.EXE | `679f1a4da84e68a3…` |
| qcal11 | VB2 | 105/105 100.0% | 0 | CICA_Shareware_for_Windows_Walnut_Creek_September_1994 inner WIN3/DESKTOP/QCAL11.ZIP | `f880cbccca264d29…` |
| EASY3D2 | VB2 | 82/86 95.35% | 0 | Visual_Basic_Toolbox_P.I.E._1996 inner 3D/VB3D2/EASY3D2.EXE | `87c0f519021d95e7…` |
| LOCALIZE | VB2 | 251/251 100.0% | 0 | Visual_Basic_Programmers_Journal_VB-CD_Quarterly_Limited_Edition_1995 inner SHAREWAR/LOCALIZE/LOCALIZE.EXE | `b3969582521d2921…` |
| APIHELP | VB2 | 478/479 99.79% | 0 | Visual_Basic_Toolbox_P.I.E._1996 inner API/AH30/APIHELP.EXE | `2d199ddaedcaf0fd…` |
| emptymdi | VB2 | 341/345 98.84% | 0 | CICA_Shareware_for_Windows_Walnut_Creek_September_1994 inner WIN3/PROGRAMR/VBASIC/VBMDIXPL.ZIP | `4b645891e42cc5e4…` |
| BARDEMOX | VB3 | 4/4 100.0% | 0 | Visual_Basic_Software_Sampler_Visual_Basic_Programmers_Journal_1996 inner SHARWARE/BOKAI/BARDEMOX.EXE | `c3f0795db52309cc…` |
| KENNEDY | VB3 | 34/34 100.0% | 0 | Master_Visual_Basic_3_SAMS_Publishing_1994 inner MVPROG/ORIGINAL/CH21/KENNEDY.EXE | `2f48595e9451f94d…` |
| biblio | VB3 | 239/248 96.37% | 0 | CICA_Shareware_for_Windows_Walnut_Creek_September_1994 inner WIN3/PROGRAMR/VBASIC/BIBLIO.ZIP | `1fae38ccfd268a6c…` |
| VBDEMNAV | VB3 | 257/257 100.0% | 0 | Visual_Basic_Programmers_Journal_VB-CD_Quarterly_Limited_Edition_1995 inner 3RDPARTY/VBDEMNAV.EXE | `648b94b9b86fe0ba…` |
| CHARTS | VB3 | 3197/3197 100.0% | 0 | Visual_Basic_Programmers_Journal_VB-CD_Quarterly_Limited_Edition_1995 inner 3RDPARTY/VISTOOLS/FIRSTIMP/CHARTS.EXE | `45fe66796fe8ec91…` |
| Socbase | VB3 | 21244/21661 98.07% | 0 | CICA_Ultimate_Collection_of_Shareware_for_Windows_Walnut_Creek_August_1997 inner DISC1/HOBBY/SPORTS/SB232.ZIP | `c4f974a1ea9aca57…` |
| VB4PER16 | VB4 | 表單 2/2、控制項 72、thunk 5/5、restored 3/5 | 0 | Visual_Basic_Software_Sampler_Visual_Basic_Programmers_Journal_1996 inner ISSUES/05MAY96/CODE/VBBENCH.ZIP | `9fbc7ec0e690c732…` |
| BIBLE_V | VB4 | 表單 2/2、控制項 10、thunk 11/11、restored 1/11 | 0 | CICA_Ultimate_Collection_of_Shareware_for_Windows_Walnut_Creek_August_1997 inner DISC1/DESKTOP/SCRSAVE/BIBLE_V.ZIP | `beb230c2bcfc8150…` |
| WROSARY | VB4 | 表單 2/2、控制項 13、thunk 30/30、restored 11/30 | 0 | CICA_Ultimate_Collection_of_Shareware_for_Windows_Walnut_Creek_August_1997 inner DISC2/EDUCATE/RELIGION/WROSARY.ZIP | `680e4c0c7f826a34…` |
| IMPLODE | VB4 | 表單 3/3、控制項 42、thunk 37/37、restored 13/37 | 0 | CICA_Ultimate_Collection_of_Shareware_for_Windows_Walnut_Creek_August_1997 inner DISC1/DESKTOP/SCRSAVE/IMP1_2.ZIP | `f92d5e9041940a97…` |
| eng207 | VB4 | 表單 36/36、控制項 245、thunk 143/143、restored 114/149 | 0 | CICA_Ultimate_Collection_of_Shareware_for_Windows_Walnut_Creek_August_1997 inner DISC2/EDUCATE/MISC/ENG207V6.ZIP | `34c1e4747b1ce5e0…` |
| TRUCKLOG | VB4 | 表單 17/18、控制項 388、thunk 250/250、restored 62/250 | 0 | CICA_Ultimate_Collection_of_Shareware_for_Windows_Walnut_Creek_August_1997 inner DISC1/BUSINESS/MISC/TRKLOG22.ZIP | `0bac9fbe1de89400…` |
| **合計 VB1–3** | | **27,419/28,267 97.00%** | **0** | 表單 74／控制項 1,253／perr 5 | |
| **合計 VB4** | | **表單 62/63、控制項 770、thunk 476/476、token 28,120/28,219** | **0** | 匯出 6/6、Declare 8/12 | |

完整來源 URL 與 exe/zip SHA-256 見附錄與 `sources.json`。
量測單跑完成（`blind_before.json/.log`，約 6 分鐘；Socbase
982KB analyze 約 3 分鐘）。

## 2. 量化明細（blind_before.json、probe_blind.json）

敘述 reason（VB1–3 全 15）：comment_only 425（VB1 413：CLASSTM 154、
metademo 133、ORBITAL 118、BURGLAR 8；VB3 12）、
bare_residual_unconsumed 332＋expr_operand_lost 30＋unknown 14＋
spurious_literal 11＋bare_array_fragment 8＋underflow:cleanup 6
（全 Socbase）、bare_var_ident 12（Socbase 10＋biblio 2）、
family 8（VB2 EASY3D2 4＋emptymdi 4）、exit_ambiguous 1（APIHELP）、
underflow:binop 1。

指令層普查（probe）：unknown 指令 VB1 0、VB2 0、VB3 14（全 Socbase：
0x4bdd×6、0x772e×2、0x4c46×2、0x60ae×2、0x6dad×2，ctx 多在
GET_PROP/COERCE 鄰域）；family 指令 VB1 20（RUNTIME_FAMILY
0x3157×6、RUNTIME_HELPER_FAMILY 0x2038×4/0x16b5×2 等，多已渲染、
敘述 reason 為 0）、VB2 8（PROP/CTL_FAMILY **0x4afd×8**，與敘述
family 同數）、VB3 0。desync 15 支全 0。

VB4 明細：class 普查 Label 289、TextBox 209、CommandButton 193、
ComboBox 17、Image 11、Frame 8、OptionButton 6、Timer/FileList/
DriveList/DirList/CheckBox/未知0xff 各 5、PictureBox 3、Menu 2、
ListBox 2。控制項幾何缺 168（Menu/Timer 無幾何為正常、其餘推定）、
caption 缺 285。p-code segment 16 個 203,188 B。TRUCKLOG
semantic_unknown 1,209/14,097（8.6%，其餘 5 支合計 408）、
描述子歧義 152/402、事件未綁 28/205、prop 串流整鏈僅
475/832（57%，eng207/TRUCKLOG 大表單為主）。

## 3. 根因分類清單

### 已知長尾（歷輪已明標，本批再現）
- K1 VB1 comment_only 413（74.19% 主因）：語料 VB1 81.19% 同型，
  本批 4 支全低於 77%，VB1 敘述還原仍是最弱版別。
- K2 VB2 PROP/CTL_FAMILY 0x4afd×8：family 長尾，量小。
- K3 Socbase bare_residual 332＋unknown token 5 種 14：大型 VB3
  程式（982KB、約 1,100 procs）殘差/未知長尾，佔 VB1–3 未還原
  848 的一半以上；非 desync。
- K4 VB4 程序名/member 真名未解、0xff 類別 5、屬性未命名 432、
  語意未知 1,617、偽 Basic 42.3%：歷輪未解清單原樣；本批
  thunk 476/476 全 resolved 為正面證據。
- K5 ORBITAL parse_error 5（SSPanel VBX prop 10 unknown @25，
  icon1/icon2/SSPanel1-3）：VBX 屬性長尾，幾何/back_color 已得。
- K6 VB4 prop 串流整鏈 57%：大表單屬性串流中途未知 pid 斷鏈，
  props 命名 89% 靠部分解析，交 e_form/b 路。

### 新問題／本批新證據
- **N1（優先，附 patch）全選單 VB4 表單整張被丟棄（雙重擋下）**：
  TRUCKLOG frmMainMenu（19 個 Menu 控制項、無一般控制項）：
  (a) 首記錄 mark=**5**（其餘 ln/flag/idx/name_len/名稱/class
  與 mark1 同格式；放行後 19 記錄鏈恰走至 actual-2、與 count
  欄位 19 相等證實），`_fp_parse_vb23_record_list` 只認 mark
  1/2/3 → recs=[]＋anomaly；(b) 表單 head name 後 byte 為
  **0x14**（本批 VB4 候選 360 張表單 359 張 0x0d、僅此 1 張
  0x14，語意未解），`_vb4_parse_form_blob` 硬驗 `00 0d` 拒絕。
  任一單修都救不回，須雙修。副本修法（`patch_decoder.diff`）：
  mark5 入通用記錄分支、parent=None＋stack 重置（語意推定
  選單區起始，同 sub=5）；head byte 只接受 0x0d/0x14 二值。
  副本實測全 21 支重測（`blind_after_patch.json`）：TRUCKLOG
  表單 17→**18/18**、控制項 388→407（+19 Menu）、選單 0→19、
  事件綁定 177→199/205、props 命名 1,235→1,271/1,305、
  描述子證實匹配全批 406→**699**、推定 157→0、歧義 156→20
  （主表單控制項補齊後描述子可定案）；其餘 20 支逐支與修前
  完全相同（VB1–3 restored/desync 不變）。未跑全語料回歸，
  整合套用前請跑 quant 對照（預期僅新增 mark5/0x14 表單，
  此二路徑修前必失敗、不影響既有成功解析）。
  附帶觀察：frmMainMenu 有子選單者 help_context_id 出現
  210/500/590 等疑似誤讀值（menu tail 解析既有問題，非本
  patch 引入），交 e_form 查。
- N2 Socbase unknown token 0x4bdd/0x772e/0x4c46/0x60ae/0x6dad
  共 14：新 unknown token，ctx 在 GET_PROP_IDX/COERCE 鄰域，
  交 c_tail 普查。
- N3 VB4 inferred-oplen 99（IMPLODE 43、TRUCKLOG 53）：token
  長度推定佔比高於 v40 盲測（0），runtime-live 口徑下仍有
  未證實 oplen token，交 a/b 路對照 VB40016 handler。
- N4 來源面：Toolbox listing IA 截斷、Butterfly/CICA 1995-02
  listing 502/IncompleteRead、CICA Aug1995 disc1 listing 僅 3 項
  （疑巢狀/異常）——CD 內層來源可用性逐片不一，下一批先探測
  再定案（本批已如此）。

## 4. 給整合／後續

- 本 21 支併入語料：VB1–3 509→524 支、VB4 23→29 支
  （VB4 本批以 shareware 實務程式為主、eng207 同系列只取 1
  明標）。整合 quant 請加 `v41blind21` 組（sources.json 格式
  同歷輪：name/exe_path/vb_version；category 已設 `v41blind21`；
  VB4 另列分母；Socbase analyze 約 3 分鐘需預留）。
- 優先序建議：N1 mark5＋head 0x14 patch（附 diff，先跑回歸）、
  K1 VB1 comment_only、K3/N2 Socbase 殘差與 unknown token、
  N3 VB4 inferred oplen、K6 prop 串流斷鏈。
- 來源池尚餘：CICA 1994-09 stride 其餘 offset（eligible 2,566
  只試 428）、CICA 1997-08 兩片已全試 zip、Simtel Windows
  stride 其餘、CICA 1993/1995 其他片別（listing 可用性先探）、
  Toolbox listing 截斷後段（需另法取目錄）、VBPJ 其他年份
  期刊 CD。VB2 pool 枯竭（本批 distinct 僅 5），下一批 VB2
  配額須靠更早期 CD（1992–93 CICA/Simtel）或降配額明標；
  VB4 建議續用 1996–97 shareware CD（本批證實密度）。

## 附錄：樣本清單（來源 URL＋exe SHA-256）

- BURGLAR（VB1，4646 B）exe SHA-256 `9f34e3f4e10ac7d74bec02f0b594e63a9f7178ea5deb86ef82fab19f2cb7a3b4`；來源 https://archive.org/download/Visual_Basic_Toolbox_P.I.E._1996/Visual%20Basic%20Toolbox%20%28P.I.E.%29%281996%29.ISO/ANIMATN/BURGLAR/BURGLAR.EXE
- metademo（VB1，33418 B）exe SHA-256 `81bd051afadb1348f6d55b86f0e629a47386ee2b535f050bfbf05ac17a53e77b`；來源 https://archive.org/download/CICA_Shareware_for_Windows_Walnut_Creek_September_1994/CICA_Shareware_for_Windows_Walnut_Creek_September_1994.iso/WIN3/PROGRAMR/VBASIC/METALIB.ZIP
- ORBITAL（VB1，77119 B）exe SHA-256 `f40cfda545d4e5a7b1b2cba28f243c99729abc0bedc6b418ddbd594bb1636ccd`；來源 https://archive.org/download/Visual_Basic_Toolbox_P.I.E._1996/Visual%20Basic%20Toolbox%20%28P.I.E.%29%281996%29.ISO/ANIMATN/ORBIT/ORBITAL.EXE
- CLASSTM（VB1，888445 B）exe SHA-256 `679f1a4da84e68a3dfad626cecadf346930c20f250c7ac5c3931f78a9e245d46`；來源 https://archive.org/download/Visual_Basic_Toolbox_P.I.E._1996/Visual%20Basic%20Toolbox%20%28P.I.E.%29%281996%29.ISO/ANIMATN/CTHC10/CLASSTM.EXE
- qcal11（VB2，9902 B）exe SHA-256 `f880cbccca264d29f9e67037cb382d378fdca47aa769944e1c960d9b79a41179`；來源 https://archive.org/download/CICA_Shareware_for_Windows_Walnut_Creek_September_1994/CICA_Shareware_for_Windows_Walnut_Creek_September_1994.iso/WIN3/DESKTOP/QCAL11.ZIP
- EASY3D2（VB2，11535 B）exe SHA-256 `87c0f519021d95e7c9a6531f9044fbfae3109aec3f1b1c11e33ecf3162eeef18`；來源 https://archive.org/download/Visual_Basic_Toolbox_P.I.E._1996/Visual%20Basic%20Toolbox%20%28P.I.E.%29%281996%29.ISO/3D/VB3D2/EASY3D2.EXE
- LOCALIZE（VB2，18764 B）exe SHA-256 `b3969582521d2921760bacbe6b138e1aeaa2fedf1c7def6510934d57c40d8761`；來源 https://archive.org/download/Visual_Basic_Programmers_Journal_VB-CD_Quarterly_Limited_Edition_1995/Visual_Basic_Programmers_Journal_VB-CD_Quarterly_Limited_Edition_1995.iso/SHAREWAR/LOCALIZE/LOCALIZE.EXE
- APIHELP（VB2，31091 B）exe SHA-256 `2d199ddaedcaf0fde9d8458503f7dd0dfa8211052de7ebdaa46cce17073e5c2f`；來源 https://archive.org/download/Visual_Basic_Toolbox_P.I.E._1996/Visual%20Basic%20Toolbox%20%28P.I.E.%29%281996%29.ISO/API/AH30/APIHELP.EXE
- emptymdi（VB2，35867 B）exe SHA-256 `4b645891e42cc5e4df650a7534d3a0a58bd052ad2b1a5ea4a345b1e320c73996`；來源 https://archive.org/download/CICA_Shareware_for_Windows_Walnut_Creek_September_1994/CICA_Shareware_for_Windows_Walnut_Creek_September_1994.iso/WIN3/PROGRAMR/VBASIC/VBMDIXPL.ZIP
- BARDEMOX（VB3，6168 B）exe SHA-256 `c3f0795db52309cc4a9f270aa9ba2c67173d70bfb9a1d12b8014cd82e6e30239`；來源 https://archive.org/download/Visual_Basic_Software_Sampler_Visual_Basic_Programmers_Journal_1996/Visual_Basic_Software_Sampler_Visual_Basic_Programmers_Journal_1996.iso/SHARWARE/BOKAI/BARDEMOX.EXE
- KENNEDY（VB3，7470 B）exe SHA-256 `2f48595e9451f94d6bdf8a4e8ef6594fb132d8fea9c5cc8d6e28d137d0c32faa`；來源 https://archive.org/download/Master_Visual_Basic_3_SAMS_Publishing_1994/Master%20Visual%20Basic%203%20%28SAMS%20Publishing%29%20%281994%29.ISO/MVPROG/ORIGINAL/CH21/KENNEDY.EXE
- biblio（VB3，19465 B）exe SHA-256 `1fae38ccfd268a6c7e5630e9ebb3bc18d29a7496b5d9252b3c1dd0653aba7541`；來源 https://archive.org/download/CICA_Shareware_for_Windows_Walnut_Creek_September_1994/CICA_Shareware_for_Windows_Walnut_Creek_September_1994.iso/WIN3/PROGRAMR/VBASIC/BIBLIO.ZIP
- VBDEMNAV（VB3，56446 B）exe SHA-256 `648b94b9b86fe0ba3c6541c4eb27ccb81f7f4cd4675cdfa9841814d7be8d3582`；來源 https://archive.org/download/Visual_Basic_Programmers_Journal_VB-CD_Quarterly_Limited_Edition_1995/Visual_Basic_Programmers_Journal_VB-CD_Quarterly_Limited_Edition_1995.iso/3RDPARTY/VBDEMNAV.EXE
- CHARTS（VB3，133210 B）exe SHA-256 `45fe66796fe8ec91f137f0c9240d70a144e27d5241a7ae95cd04d763a8bdf55e`；來源 https://archive.org/download/Visual_Basic_Programmers_Journal_VB-CD_Quarterly_Limited_Edition_1995/Visual_Basic_Programmers_Journal_VB-CD_Quarterly_Limited_Edition_1995.iso/3RDPARTY/VISTOOLS/FIRSTIMP/CHARTS.EXE
- Socbase（VB3，982086 B）exe SHA-256 `c4f974a1ea9aca57195f465a933d67818b85efa16efb81ea7d2f2b62869d2f20`；來源 https://archive.org/download/CICA_Ultimate_Collection_of_Shareware_for_Windows_Walnut_Creek_August_1997/CICA%20-%20The%20Ultimate%20Collection%20of%20Shareware%20for%20Windows%20%28Walnut%20Creek%29%20%28August%201997%29%20%28Disc%201%29.iso/DISC1/HOBBY/SPORTS/SB232.ZIP
- VB4PER16（VB4，20496 B）exe SHA-256 `9fbc7ec0e690c7328d9aae697eac9526c1dbea934dbc4f981463621790189a7d`；來源 https://archive.org/download/Visual_Basic_Software_Sampler_Visual_Basic_Programmers_Journal_1996/Visual_Basic_Software_Sampler_Visual_Basic_Programmers_Journal_1996.iso/ISSUES/05MAY96/CODE/VBBENCH.ZIP
- BIBLE_V（VB4，54640 B）exe SHA-256 `beb230c2bcfc8150f6542347107d96fea7bdecc8596b8aa01d5db0533c2ee788`；來源 https://archive.org/download/CICA_Ultimate_Collection_of_Shareware_for_Windows_Walnut_Creek_August_1997/CICA%20-%20The%20Ultimate%20Collection%20of%20Shareware%20for%20Windows%20%28Walnut%20Creek%29%20%28August%201997%29%20%28Disc%201%29.iso/DISC1/DESKTOP/SCRSAVE/BIBLE_V.ZIP
- WROSARY（VB4，60832 B）exe SHA-256 `680e4c0c7f826a34fe09a7a398f1517a50ed79121c21823bbf363087bc7760dc`；來源 https://archive.org/download/CICA_Ultimate_Collection_of_Shareware_for_Windows_Walnut_Creek_August_1997/CICA%20-%20The%20Ultimate%20Collection%20of%20Shareware%20for%20Windows%20%28Walnut%20Creek%29%20%28August%201997%29%20%28Disc%202%29.iso/DISC2/EDUCATE/RELIGION/WROSARY.ZIP
- IMPLODE（VB4，98656 B）exe SHA-256 `f92d5e9041940a975d24c71d3ffeef29ac0850044be424277ff5692ef8023cee`；來源 https://archive.org/download/CICA_Ultimate_Collection_of_Shareware_for_Windows_Walnut_Creek_August_1997/CICA%20-%20The%20Ultimate%20Collection%20of%20Shareware%20for%20Windows%20%28Walnut%20Creek%29%20%28August%201997%29%20%28Disc%201%29.iso/DISC1/DESKTOP/SCRSAVE/IMP1_2.ZIP
- eng207（VB4，195888 B）exe SHA-256 `34c1e4747b1ce5e0503e9a070c80d32c67c06be889bf278baf12a2767c684c29`；來源 https://archive.org/download/CICA_Ultimate_Collection_of_Shareware_for_Windows_Walnut_Creek_August_1997/CICA%20-%20The%20Ultimate%20Collection%20of%20Shareware%20for%20Windows%20%28Walnut%20Creek%29%20%28August%201997%29%20%28Disc%202%29.iso/DISC2/EDUCATE/MISC/ENG207V6.ZIP
- TRUCKLOG（VB4，227328 B）exe SHA-256 `0bac9fbe1de894006290bcb80ee86dcd2a1aa9783d82d6007a77c038508f010f`；來源 https://archive.org/download/CICA_Ultimate_Collection_of_Shareware_for_Windows_Walnut_Creek_August_1997/CICA%20-%20The%20Ultimate%20Collection%20of%20Shareware%20for%20Windows%20%28Walnut%20Creek%29%20%28August%201997%29%20%28Disc%201%29.iso/DISC1/BUSINESS/MISC/TRKLOG22.ZIP
