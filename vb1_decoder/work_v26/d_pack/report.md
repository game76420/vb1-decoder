# VB 解碼器第二十六輪 D 路報告（NE packer 真樣本／匯出 IDE 證據）

日期：2026-12-30。工作目錄 `work_v26/d_pack/`，只改副本
`vb1_decoder.py`，主程式未動。Patch：
`vb_decoder_v26_d.patch`（533 行，diff 對
`backup_v25_decoder.py`＝v25 整合後主程式；已驗證套用後與
副本 byte-identical）。量化：`quant_v26.json`。

鐵律遵守：樣本只靜態分析、絕不執行（解包只在副本上靜態
解壓）；樣本不打包不上傳；證實／推定分開；無真 IDE，不
宣稱 IDE 可開；無真樣本者明標偵測 only。

## 1. NE packer 真樣本

公開資料先行查證：NE packer 已知僅 WinLite、PackWin、
PKLite 2.01、SLR Optloader、NeLite（OS/2）（Wikipedia
New Executable／Executable compression；fileformats.org
各條目）。Shrinker v3.4 亦可壓 Win16（fileformats.org
Shrinker 條目）。本輪真樣本取得結果：

| Packer | 真樣本 | 狀態 |
|---|---|---|
| OPTLOADER（SLR） | dunzip.dl_、MATHGEN.EXE | **解包驗證 2/2**（本輪新增） |
| PKLite NE | pk250w16.exe SFX、PKZIPW.EXE、PKUNINST.EXE | 偵測證實 3/3，格式未解 |
| Shrinker NE | SHRINK16.DLL | 偵測證實 1/1，格式未解 |
| WinLite | WINLITE.EXE（v24 既有） | 偵測，格式未解（維持） |
| PackWin NE | — | 未取得（維持合成驗證明標） |

### 1.1 OPTLOADER 解包（新增，證實）

格式依據：公開開源 deoptloader（csnover，Apache-2.0）
文件化之格式事實，實作自行撰寫（`_OptLz`、
`_opt_lz_decompress`、`_opt_fixups`、`unpack_optloader_ne`，
`unpack_ne_packed` 分派）。與公開實作的一處差異（真樣本
證實）：版權字串位於 BootApp mov si/di 參數表**之前**
（seg1 offset 383 < 457），公開實作以版權字串切分搜尋
範圍會失敗；本實作全 seg1 搜尋 `mov si,imm/mov di,imm`
並以 alloc 範圍 sanity 篩選。

- LZ：16-bit flag word MSB-first 交錯；bit1=literal；
  bit0 後 2-bit 碼階梯 copy 長度 2/3/4+/6+/8+/12+/byte
  （0x81=noop、>0x81=結束）；距離階梯高位（0..127）<<8
  |byte，實際距離=值+1。
- segment 佈局：seg1=loader（boot_code_size 在
  SELFLOADHEADER 後 +6；壓縮碼搬移後原地解壓）；
  seg2.. 首 u16=reloc 數、LZ 串流、壓縮 fixup 表
  （分組編碼，轉回標準 8-byte NE reloc 記錄）。
- 重建：prefix+解壓 segments+資源搬移（sector 更新）+
  trailer+清 self-loading 旗標；loader segment 保留
  （解壓型式）未移除，產出供靜態分析，不保證可執行，
  明標。

真樣本驗證（串流精確消耗、解出=alloc 或合理、reloc 數
吻合、解包後 NE 無異常且不再偵測 packer）：

| 樣本 | 輸入→輸出 | segment 解壓（壓→解） | reloc | 資源 |
|---|---|---|---|---|
| dunzip.dl_ | 50,320→86,528 | 2164→2530、26279→49532、14712→21117、5313→10113（另 1 空段） | 107/61/4 | 4 |
| MATHGEN.EXE | 2,208,399→2,211,279 | 2164→2530、3920→5452、580→1601 | 41/0 | 15（trailer 2,190,479 B 保留） |

偵測：self-loading + seg1 內 `OPTLOADER` 版權字串才命名
（`unpackable=True, verified=True`）；簽名破壞負例不逕稱、
解包 raise（test_pack_v26）。

### 1.2 PKLite NE（真樣本偵測證實，格式未解）

PKZIP for Windows 2.50 套件（pk250w16.exe）本身及其內
PKZIPW.EXE、PKUNINST.EXE 皆 PKLite NE 封裝，證實：

- `@66` 版權字串 `Pklite(R) Copr. 1990-1996 PKWARE Inc.`
  （SFX/PKUNINST 小寫 l、PKZIPW 為 `PKlite`）；
- `TNT4`@NE+8（CRC 欄位）三支皆有，v25 公開資料說法
  獲真樣本證實；
- self-loading、seg1 loader 含 `Copyright (c) 1993
  Tal Nevo.`（BRM Technologies，PKLITE 2.01 文件載明
  授權來源）；PKLITE 2.01 官方文件（pklts201.exe 內
  WHATSNEW.201）明言 Windows 封裝檔**不能**以 PKLITE
  解壓。
- segment 串流非 OPTLOADER LZ（試解距離立即越界）、
  首 u16 非 reloc 數；loader 反組譯存
  `pklite_seg1_dis.txt`，格式未解，**僅偵測**，不宣稱
  解包覆蓋。

### 1.3 Shrinker NE（真樣本偵測證實，格式未解）

Shrinker 3.4 套件內 SHRINK16.DLL 為 self-loading NE，
seg1 含 `SHRINKER: Error in loading module` loader 字串；
偵測新增此分支（真樣本證實）。segment 試 OPTLOADER LZ
解失敗（不同格式），**僅偵測**。SHR3@48 仍為 DOS 證據
推定分支，維持明標。

### 1.4 WinLite／PackWin NE（維持）

WinLite 真樣本 WINLITE.EXE 偵測維持（seg1 頭
`41 30 c3 17` 與公開 boilerplate 一致，本輪複核）；
segment 格式未解（試 OPTLOADER LZ 亦失敗）。PackWin NE
真樣本仍未取得（DiscMaster 全文搜尋 Yellow Rose 無
NE 樣本），解包維持合成 fixture 驗證明標。

### 1.5 selfload header 欄位（證實）

`_ne_selfload_info` 補 SELFLOADHEADER 欄位解析：
`"A0"+reserved2+BootApp u32+LoadAppSeg u32`（offset 低
16 位），OPTLOADER／Shrinker 真樣本證實（BootApp=361、
LoadAppSeg=487）；reloc 表存在時（WinLite）以 reloc 為準。

### 1.6 語料誤判掃描

解碼器目錄樹既有 NE 檔 2,115 支（.exe/.dll/.vbx/.ocx/
.scr，排除 repo/exports）以新偵測器掃描：僅本輪下載
樣本 2 支被偵測（MATHGEN、pk250w16；dunzip.dl_ 副檔名
不在掃描範圍），既有語料誤判 0。

## 2. 匯出 IDE 證據強化

依據：fileformats.org「VB6 forms and projects」公開格式
說明（VERSION/Object/Begin/BeginProperty Font 七欄/
布林 -1/0/VBP 欄位/Startup 可為 Sub Main）+ 46 專案
語料調查（316 表單 TabIndex 無重複、Font 155 區塊七欄
齊全、布林值僅 -1/0、Attribute 僅已知集合）。IDE 實開
仍未測，以下僅格式層級證據。

### 2.1 檢查器擴項（解碼器內建 + 獨立 strict_checker_v26）

新增檢查：`frm_tabindex_unique`（316）、
`frm_font_fields_complete`（155）、`frm_boolean_value`
（2,731）、`frm_attribute_known`（325）、
`frm_root_names_unique`（46）、`startup_known_target`
（15）、`iconform_known_target`（46）、
`frx_picture_magic`（884，獨立檢查器；BMP/ICO/CUR/GIF/
WMF/JPEG/DIB，含 StdPicture CLSID 後 payload——順修
v25 檢查器 CLSID 位元組序錯誤 `0435e3…`→`0452e3…`，
該錯誤先前被 caption-string fallback 掩蓋）。

另修：MAK 內 `STATUS.DLL` 型控制項庫行（v25-E
StatusBar MODEL 新增，WinCover32 匯出出現）先前被判
未知行；兩檢查器改與 .VBX 行同等看待（明標依據：
VBX 格式 DLL 列於 MAK）。此為本輪重新匯出時發現的
1 項失敗，修正後歸零。

### 2.2 46 樣本重新匯出驗證

同 v25 口徑（v24 盲 19+v23 盲 19+v23-C 8），patched
副本匯出（`exports_v26/`、`export_v26.json`）：

| 項目 | v25 | v26 |
|---|---|---|
| parsed_props | 32,996 | 33,131（差異含 v25 其他路整合，非本輪） |
| exported_named / lost | 31,389 / 0 | 31,440 / **0** |
| pictures | 881 | 884 |
| 內建檢查器 | 25,878/25,878 | **29,572/29,572** |
| 獨立嚴格檢查器 | 141,334/141,334 | **145,925/145,925** |

同口徑對照：v26 檢查器跑 v25 exports 為
145,846/145,846（擴項本身 +4,512 項全過，非灌水：
新檢查皆有負例測試證明會抓錯，見 test_pack_v26
匯出負例 5 項）。

IDE 實開仍未測；未對映 VBX 的 VB6 GUID 不捏造（維持）。

## 3. 測試

- `test_pack_v26.py`：**32 PASS / 0 FAIL / 0 SKIP**
  （OPTLOADER 偵測/解包 16、PKLite 6、Shrinker 1、
  WinLite/負例 2、簽名破壞 2、匯出檢查負例 5）。
- `test_decoder_reg.py`（副本，路徑調整版主測試）：
  **254 PASS，ALL PASS**。
- 匯出驗證 46/46 無錯誤（見 2.2）。
- Patch 套用驗證：套用到 backup_v25 後與副本 identical。

## 4. 下載登記（只靜態分析，不打包不上傳）

| 檔案 | 來源 | 大小 | SHA-256 |
|---|---|---|---|
| dunzip.dl_ | https://discmaster.textfiles.com/file/818/Monster%20Media%20Number%2016%20(Monster%20Media)(October%201996).ISO/mview16/dunzip.dl_/dunzip.dl | 50,320 | 89e36ae74eeabdd02fe077cfc6597577c7b82d0b065c56a1477445bb2329b3e8 |
| MATHGEN.EXE | https://discmaster.textfiles.com/file/15957/POWERDRIVE0998.ISO/VOLLVERS/MATHEGEN/MATHGEN.EXE | 2,208,399 | 623d013af909c54e590efc5be91f84cc6c40590ec9f133fb80a1b389cbd0b7df |
| pk250w16.exe | https://files.mpoli.fi/software/WIN16/COMPRESS/pk250w16.exe | 590,132 | b94347fd33850f585b4957d30c59630ab5a300863ec2b75f88656954417b9e8d |
| pklts201.exe | https://discmaster.textfiles.com/file/6142/MWIN95_2.ISO/_utils/pkware/pklts201/pklts201.exe | 93,862 | 46095353bb6b160ee55c53cd10e628fe54224792ce5ed739fea0fb5ef7687436 |
| Shrinker3.4.zip | https://discmaster.textfiles.com/file/43408/Applications/Shrinker%203.4.zip | 912,023 | 1247f2641557170b19229979f4fcdcb7faf0be3b554f69600213426a5ce0b98f |
| deoptloader-master.tar.gz | https://codeload.github.com/csnover/deoptloader/tar.gz/refs/heads/master | 17,428 | f25f16350f145bd6f607ce3a43fea5bce59d1a5ff8b8c6ea83afafe53799df9c |

內含真樣本雜湊：PKZIPW.EXE 341,088 B
`254cf4f8cd1f29cb996f6badeb42fc152b798dc3641310f1d601f1f46ae3c767`、
PKUNINST.EXE 15,200 B
`c312e14bdc2b165e56c29fb4e2ccc4ffabb1e59a322e4be8183e35a952e063d6`、
SHRINK16.DLL 58,224 B
`7c2aebb26ecf3627b590292278507d4b325e7e2d258dc5a3ffe8732d9fdcbff9`
（樣本只存 samples/dl，不入公開包）。

## 5. 未解清單

1. PKLite NE segment 格式未解（loader 反組譯已存，
   需續逆向 Tal Nevo loader 解壓常式）；真樣本僅偵測。
2. Shrinker NE／WinLite segment 格式未解；真樣本僅偵測。
3. PackWin NE 無真樣本；解包僅合成 fixture 驗證。
4. OPTLOADER 解包產出保留 loader segment、不保證可
   執行（供靜態分析）；Director trailer 位置重寫未做
   （MATHGEN trailer 原樣保留）。
5. IDE 實開未測（VB3/VB6 皆然）；未對映 VBX 的 VB6
   GUID 不捏造，裸類別名保留。
