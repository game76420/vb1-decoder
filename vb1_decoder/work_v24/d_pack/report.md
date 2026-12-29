# 第二十四輪 D 路報告（封裝／散裝）

日期：2026-12-29。基線：`work_v24/backup_v23_decoder.py`（19,120 行）。
產出：`vb_decoder_v24_d.patch`（對基線 diff，1,226 行，已驗證可乾淨套用且套用後與副本逐位元組相同）、`test_pack_v24.py`、量化 JSON（`frm_results.json`、`upx_old_test/results.json`、`szdd_results.json`）。主程式未直接修改；樣本只靜態分析、絕不執行、不打包進交付。

## 結論

1. **DOS packer 靜態解包完成**：LZEXE 0.91、EXEPACK、PKLITE（DOS）三種可解，真樣本 7/7 解包成功，reloc 目標合理性 3,833/3,833。DIET 僅偵測（無真封裝樣本）。
2. **NE packer 僅偵測、未解包（明標）**：PKLite NE／Shrinker NE／WinLite 偵測已加；無公開完整格式，本輪不宣稱可解。取得真 WinLite 封裝檔 1 支並以 segment 結構異常偵測到（推定）。
3. **UPX 舊版覆蓋**：官方 UPX 3.91／3.96 封裝自製 PE 共 48 支，靜態解包 48/48 成功（PackHeader v13、NRV2B/2D/2E/LZMA 全覆蓋）。1.x–2.x 無真工具／真檔，未覆蓋（明標）；PackHeader v10–12 僅合成向量驗 parser。
4. **散裝 .FRM 擴大**：VB2 真檔從 0 支擴到 22 支（VB2 Professional 官方範例，KWAJ 解壓取得），連同 VB1 4 支、VB3 2 支，轉換＋文字回讀往返 28/28，屬性遺失 0。
5. **MS 安裝壓縮 KWAJ/SZDD 解壓**新增（散裝 `.FR_` 等的必要前置）：KWAJ 157/157、SZDD 抽樣 40/40。
6. 迴歸：`test_decoder.py` 對副本 254 PASS（與 v23 相同）；本路新測試 30 PASS / 0 FAIL。

重要格式更正：LZEXE／EXEPACK／PKLITE（DOS 版）／DIET 是 DOS MZ packer，不封裝 VB1–3 的 NE 本體；真正支援 NE 的是 PKLite 2.01 Windows、WinLite、PackWin、Shrinker 3.4（宣稱）。v23「NE 封裝僅偵測」的缺口本質是這幾種 NE packer 無公開格式，本輪把 DOS 側補到可解、NE 側補到可靠偵測。

## 任務 1：DOS/NE packer

### 實作

- `detect_dos_packer(data)`：入口指紋偵測 LZEXE（060e1f8b＋`*FAB*`@+233；LZ90/LZ91 表頭簽名輔助）、EXEPACK（reloc=0、IP 16/18/20、`RB`@entry-2、epilog）、PKLITE（IP=0x100/CS=-16＋intro 指紋三型）、DIET（入口指紋，取代 v23 單靠 `DIET`@0x1C 的弱證據）、Shrinker（`SHR3`@48）、WWPACK／COMPACK／RNC PROPACK／Spacemaker（入口指紋，僅偵測）。
- `unpack_lzexe / unpack_exepack / unpack_pklite / unpack_dos_packed`：靜態解包回 `(bytes, info)`，失敗 raise 明確原因。PKLITE 走 stub 型式判定參數（descrambler XOR/ADD 解擾、copier、decompressor、extra、large、v1.20、offset XOR key、PSP 簽名警告），不信任表頭版本欄。格式邏輯對照 Deark（Jason Summers，MIT-style）公開模組，自行實作並於程式註解 credit。
- `detect_ne_packer(data)`：PKLite NE（@66 `PKlite/Pklite` 版權字串、`TNT4`@NE+8；公開資料、無真樣本驗證，明標）、Shrinker NE（`SHR3`，推定）、WinLite／NE packer（segment 宣告長度超出檔案或檔案範圍重疊的結構異常＋WinLite 字串才命名 WinLite，推定）。
- `--scan` 整合：DOS 封裝自動靜態解包後再掃描（遞迴上限 3，雙層封裝如 INSTY.EXE 的 LZEXE 內含 EXEPACK 可逐層解）；NE packer 只報告偵測與未解原因。新增 CLI `--unpack-dos OUT`、`--expand-ms OUT`。
- 解包輸出為重建 MZ（28B 表頭＋reloc 表＋code＋overlay）；minmem/maxmem 為推估、表頭後自訂資料未還原，`info["warnings"]` 明標，不保證與原檔逐位元組相同。

### 量化（真樣本，分母明列）

| packer | 真樣本 | 解包成功 | reloc 目標合理 |
|---|---|---|---|
| LZEXE 0.91 | 3 | 3/3 | 821/821（另 INSTY 0 reloc） |
| EXEPACK | 2 | 2/2 | 2,893/2,893 |
| PKLITE DOS | 2 | 2/2 | 119/119 |
| 合計 | 7 | **7/7** | **3,833/3,833** |

樣本明細（本地既有語料）：

- LZEXE：`INSTY.EXE`（42,811 B，SHA-256 `9ad6906a…47e0`，解出 55,562 B code，內層再偵測 EXEPACK）、`ORDER.EXE`（7,684 B，`08a86031…276`，205 reloc）、`READ.EXE`（13,683 B，`cde767f7…c5`，616 reloc）。
- EXEPACK：`SLOT.EXE`（38,611 B，`77822df8…a2d`，hdr16，279 reloc）、`TERRAIN.EXE`（135,785 B，`9dbcc44a…f7`，hdr18，2,614 reloc，本輪掃描新發現）。
- PKLITE：`PKLITE.EXE`（15,862 B，`43f79678…cca`，intro112、extra=1、v1.20、small、ADD 解擾，35 reloc）、`PKZIP.EXE`（42,166 B，`900149dc…a5`，intro112、extra=1、v1.20、large，84 reloc）。兩支 footer 結尾皆精確貼齊檔尾，佐證解壓串流消費正確。
- 誤判檢查：本地語料唯一檔掃描（work_v15/16/20/21/22/6 共 551 支＋work_v23 共 465 支 EXE/DLL/VBX），NE packer 誤判 0 支；DOS packer 僅命中上述真封裝檔。NE 語料 1,592 支查 PKLite NE／Shrinker 簽名皆 0 命中。
- DIET：下載 DIET 1.02B 工具包，其 `DIET.EXE` 本身未被 DIET 封裝；未取得真 DIET 封裝樣本，解包未實作（明標），僅指紋偵測。
- WinLite：`WINLITE.EXE`（30,224 B，SHA-256 `45fe9705…280`）segment 3 宣告 52,668 B 超出檔案、segment 範圍互相重疊，判定為 WinLite 自封裝（推定）；同包 `_MSTEST.EXE`／`SETUP.EXE` 無異常、未誤判。WinLite 解包格式無公開規格，未解（明標）。

### 下載樣本登記（只靜態分析，未執行、未打包）

| 檔案 | 來源 URL | 大小 | SHA-256 |
|---|---|---|---|
| WINLITE1.ZIP | https://archive.org/download/WINLITE1_ZIP/WINLITE1.ZIP | 230,612 | `b7301fa4…cb` |
| COMPACT.zip | https://archive.org/download/compact_202403/COMPACT.zip | 551,893 | `1ae5a05d…b07` |
| DIET102B.ZIP | https://archive.org/download/msdos_shareware_fb_DIET102B/DIET102B.ZIP | 31,188 | `89e4ae3d…356` |
| en_vb2.0.exe（VB2 Pro 安裝包） | https://archive.org/download/microsoft_visual_basic_2.0_prof/en_vb2.0.exe | 8,366,080 | `514fe5ee…e4` |
| VisualBasic2.0Primer.zip | https://archive.org/download/visual-basic-2.0-primer/VisualBasic2.0Primer.zip | 1,417,166 | `ea3c9792…af` |

## 任務 2：UPX 舊版覆蓋

方法：下載官方 UPX 3.91（`upx-3.91-amd64_linux.tar.bz2`，SHA-256 `ec709333…0f0`）與 3.96（`upx-3.96-amd64_linux.tar.xz`，SHA-256 `ac75f517…3d`），來源皆 `https://github.com/upx/upx/releases/download/v<版本>/`。只把 UPX 當封裝／對照工具封裝我方自寫 PE 樣本（v23 `work_v23/a_upx/samples/`），被封裝樣本未執行。

| UPX 版本 | 封裝支數 | 我方解包成功 | PackHeader | method 覆蓋 |
|---|---|---|---|---|
| 3.91 | 4 | 4/4 | v13 | NRV2B×2、NRV2E、LZMA |
| 3.96 | 44 | 44/44 | v13 | NRV2B×25、NRV2D×7、NRV2E×6、LZMA×6 |
| 合計 | 48 | **48/48** | | |

- 基底：PE32 VB6-like／no-import／overlay／icon／no-reloc／no-rsrc（3.96，各 7 種選項：default、nrv2b、nrv2d、nrv2e、lzma、best、-1）、PE32+ hello64、DLL libtest64。UPX 3.91 無法封裝我方小 PE32 樣本（CantPackException），故 3.91 分母只有 PE32+/DLL 4 支，明列不灌水。
- 與該版 `upx -d` 逐位元組比較：48/48 皆有少量差異（PE32 小樣本 diff 1–36 B）。查證差異性質：我方保留 reloc/IAT 資料目錄與 `.reloc` 內容，`upx -d` 將其清零（封裝時已被 strip）；與封裝前原檔 diff 13–86 B，來自 packer 本身 strip 的 import/IAT 區。亦即我方重建比 `upx -d` 更接近原檔，此差異非解包錯誤。v23「與 upx -d 逐位元組 37/37」為 UPX 4.2.2 口徑，舊版口徑不同，明列。
- 未覆蓋（明標）：UPX 1.x–2.x（VB5/6 年代）官方 GitHub 無舊 release，本輪未取得真工具／真封裝檔，不宣稱覆蓋。PackHeader v10–12 以合成向量（改 version 欄＋修 checksum）驗 parser 接受，屬合成測試、非真舊版覆蓋，測試中明標。

## 任務 3：散裝 .FRM 覆蓋擴大

### VB2 真檔取得

VB2 Professional 安裝包 `en_vb2.0.exe`（NE 本體＋ZIP overlay，DISK1–8）內含 157 支 KWAJ 壓縮 `.FR_`。新增 `decompress_mscompress()`（KWAJ method 0/1/2/3、SZDD LZSS；method4 MSZIP 未實作明標）後全數解壓：

- KWAJ `.FR_` 解壓 157/157。內容分類：文字 FRM 90 支、FRX 二進位資源 44 支、**VB2 二進位 FRM 22 支**、空檔 1 支。VB2 二進位中 18 支魔數 `ffcc2b00`、4 支 `ffcc2b80`（新發現的第 4 byte 0x80 型，`detect_binary_frm` 已接受 0x00/0x80 兩型；VB3 同理接受）。
- `convert_binary_frm()` 現在接受 KWAJ/SZDD 包裝的 `.FR_` 直接轉換；`--scan` 對 KWAJ/SZDD 自動解壓後再掃描辨識。
- SZDD 本地真檔抽樣（最小 40 支唯一檔，明列抽樣偏差）：解壓長度吻合表頭 40/40。

### 往返量化（分版分母，不混文字 FRM）

| 版本 | 真檔 | 轉換成功 | 文字回讀往返 | 控制項（生成名） | 屬性：真名/註解/遺失 |
|---|---|---|---|---|---|
| VB1 | 4 | 4/4 | 4/4 | 89（0） | 539 / 19 / 0（共 558） |
| VB2 | 22 | 22/22 | 22/22 | 247（0） | 1,008 / 89 / 0（共 1,097） |
| VB3 | 2 | 2/2 | 2/2 | 68（0） | 349 / 9 / 0（共 358） |
| 合計 | 28 | **28/28** | **28/28** | 404（0） | 1,896 / 117 / 0（共 2,013） |

- VB1 新增真檔：`HA.FRM`（7,888 B，36 控制項）、`MA.FRM`（10,737 B，43 控制項），加上 v23 已驗的 `MIDPLAY.FRM`、`PLAYWAV.FRM`。
- VB2 22 支為官方範例（frmAbout、frmEditor、Flip、VBMAIL、MailLst 等），表單名與控制項名皆真名、生成名 0，證實 VB2 散裝路徑（表單名長度欄 +14）與 VB3 同型。
- 往返定義：轉出文字 FRM 能被 `parse_text_frm()` 回讀、root 存在、Begin/End 無未閉合。IDE 實際載入未實測（明標）。

## 未解／未實作（明標）

- NE packer 解包：PKLite NE、WinLite、PackWin、Shrinker NE 皆僅偵測。無公開完整格式、無足夠真樣本逆向；WinLite 真檔 1 支已取得但格式未逆。
- DIET 解包：無真封裝樣本，未實作（僅指紋偵測）。LZEXE 0.90：無真樣本，未實作（reloc 表為 EXEPACK 型式，路徑已備但未驗證不宣稱）。
- PKLITE 其他 intro 型（beta、Megalite、COM 版）僅偵測；真樣本只有 intro112 兩支（v1.20 系 extra），其他版本覆蓋以 stub 型式表為據、未真檔驗證。
- UPX 1.x–2.x 真覆蓋缺席；PackHeader v10–12 僅合成向量。
- KWAJ method4 MSZIP 未實作；KWAJ 無長度欄時以串流耗盡判定結尾，尾端不完整符號捨棄（與文字 FRM 結尾完整性交叉驗證一致）。
- DOS 解包輸出表頭為重建值（minmem/maxmem 推估、自訂表頭資料未還原），不保證可執行；本工具定位為靜態分析。

## 測試

- `test_pack_v24.py`：30 PASS / 0 FAIL / 0 SKIP（DOS 真樣本 7 支、NE 合成向量明標、WinLite 真檔、KWAJ/SZDD、FRM 往返、UPX 合成向量、截斷拒絕）。
- `test_decoder.py` 迴歸（路徑調整後對副本跑）：254 PASS，ALL PASS（`test_decoder_result.txt`）。
- patch 驗證：對 `backup_v23_decoder.py` 副本 `patch -p1` 套用成功，結果與 `d_pack/vb1_decoder.py` 逐位元組相同。
