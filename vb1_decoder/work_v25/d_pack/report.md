# VB 解碼器第二十五輪 D 路報告（NE packer 解包／匯出 IDE 證據）

日期：2026-12-30。工作目錄 `work_v25/d_pack/`，只改副本
`vb1_decoder.py`，主程式未動。Patch：
`vb_decoder_v25_d.patch`（986 行，diff 對
`work_v25/backup_v24_decoder.py`；已驗證套用到備份後與副本
byte-identical）。

鐵律遵守：樣本/runtime/VBX 只靜態分析、絕不執行（解包只在
副本上靜態解壓；UPX 封裝對象為自寫 PE，封裝檔不執行）；
樣本不打包不上傳；證實/推定分開；無真 IDE，不宣稱 IDE 可開。

## 1. NE packer

### 1.1 PackWin LZ 格式證實（DOS stub 反組譯）

取得 PackWin 1.0 工具包 `packwin.zip`（30,461 B，
SHA-256 `8a951889…921f4`，來源
https://www.sac.sk/download/pack/packwin.zip）。
`PACKWIN.EXE`（29,545 B）本身以 PackWin DOS 型式自封裝
（`YRZLITE (C) 1993 WYellow Rose` 簽名@30）。靜態反組譯其
解壓 stub，證實 LZ 格式：

- 位元流 LSB-first，16-bit flag word 與資料交錯；關鍵時序：
  第 16 個 bit 消耗後、處理該 bit 資料前，先載入下一個
  flag word（stub `shr/dec/jne/lods` 順序證實；此時序若
  實作錯誤，短 match 距離立即越界，已實測對照）。
- bit1 = literal；bit0,0 = 短 match（2-bit 長度+2 = 2..5，
  距離 256-byte = 1..256）；bit0,1 = 長 match（u16：距離
  8192-((w>>11)<<8|(w&0xff)) = 1..8192，長度欄 3..9，
  長度欄 0 時再讀 byte：0=結束、1=segment 正規化、
  其他=長度 byte+1）。

實作 `decompress_packwin_lz()`、`unpack_packwin_dos()`
（stub 參數表：entry IP/CS、SP/SS、壓縮 paragraph 數；
reloc delta 編碼 0 escape：word 0=+0xFFF paragraph、
1=delta0、0x65=結束）。真樣本驗證 1/1：串流消耗
27,619/27,632 B，解出映像 103,840 B，reloc 1,435 筆，
字串（Usage/SELFLOAD.BIN/PSTUB.TMP 等）與入口合理。
重建 MZ 的 minmem 為推定（SS/SP 與映像大小推算），明標。
`detect_dos_packer` 新增 PackWin 分支，
`unpack_dos_packed` 新增分派。

### 1.2 NE 偵測強化與解包框架

`detect_ne_packer` 重寫，新增 `_ne_parse()`、
`_ne_segment_anomalies()`、`_ne_selfload_info()`、
`unpack_ne_packed()`：

- PackWin NE：`STUBYellow Rose Software Co. LEI` 簽名@28
  （32 字元；公開格式文件，`/w` 停用 winstub 壓縮時無此
  簽名）。`unpackable=True` 但 `verified=False`：LZ 格式
  證實、NE segment 佈局僅自製 fixture 驗證、無真 NE 樣本。
- PKLite NE：@66 版權字串 / TNT4@NE+8（公開資料，
  無真樣本，僅偵測）。
- Shrinker NE：SHR3@48 為 DOS 證據，NE 識別未證實（推定，
  僅偵測）。
- WinLite/self-loading：flags 0x0800 + segment1
  SELFLOADHEADER；僅有 Rosenthal/WinLite 字串才命名
  WinLite，否則「NE self-loading（推定 packer）」
  （Word/Excel/Optloader 亦用 self-loading，不可逕稱）。
- `unpack_ne_packed()`：逐 segment 嘗試 PackWin LZ 解壓，
  輸出長度恰等宣告長度才接受；重建 NE（清除 self-loading
  旗標、segment 對齊排列、reloc 表保留、資源 sector 更新、
  nonresident names 位置更新、loader segment 保留未用）。
  格式不符即 raise 明標，不宣稱成功。

### 1.3 WinLite 真樣本（僅偵測，格式未解）

v24 樣本 `WINLITE.EXE`（30,224 B，self-loading，
flags 0x0b02）：segment1 版本位元組 `A0`，由 segment1
reloc 表證實 BootApp=0xDED、LoadAppSeg=0x847、
EntryAddrProc=0xD87；segment 異常：seg3 宣告 52,668 B
超出檔案、seg2/seg3 與 seg3/seg1 檔案範圍重疊。
BootApp 含 INT3 反除錯/Virus Armor 解密邏輯，
LoadAppSeg 在解密前不可讀；以 PackWin LZ 試解 seg2/seg3
皆立即距離越界，證實 WinLite 為不同格式。
`unpack_ne_packed` 對其誠實 raise「segment 格式未解」。
正常 NE（SETUP.EXE）負例不誤判。

### 1.4 合成驗證（明標合成，不計真樣本覆蓋）

自製 PackWin NE fixture（MZ 簽名 + self-loading NE +
seg1 loader stored + seg2/seg3 PackWin LZ 壓縮 + 資源 +
nonresident names）：偵測正確、解包後 segment 異常清零、
self-loading 旗標清除、seg2/seg3 內容與原文逐 byte 相同、
資源保留。合成 PKLite NE 簽名向量、通用 self-loading
不逕稱 WinLite 皆通過（見 test_pack_v25.py）。

未解：WinLite segment LZ 格式（需靜態模擬 BootApp 解密
後再反組譯 LoadAppSeg）；PKLite NE / PackWin NE /
Shrinker NE 真樣本皆未取得（工具包本身為 DOS 程式，
依鐵律不執行以製造樣本）。

## 2. 匯出 IDE 證據強化

### 2.1 序列化修復（`_exp_prop_lines` 等）

- 同一控制項重複設計屬性去重：新增 emitted 追蹤，
  串流與推定路徑（Line 端點、選單 Checked/Enabled/
  Visible/Shortcut、幾何掃描、Caption 掃描、Index、
  掃描圖片）重複輸出時，值相同略過、不同以
  `[duplicate-suppressed]` 註解保留衝突值；圖片重複時
  先改用 MODEL 未用圖片真名，無可用名才抑制且不寫 FRX
  記錄（避免孤兒記錄破壞 FRX 精確覆蓋）。統計計數同步
  調整，不灌分。
- PicBtn 圖片真名：v24 匯出兩張圖皆名 `Picture`（38 次），
  本輪為 PicUp 19 + PicDown 19，`Picture` 0 次。
  （根因：v24 exports_after 生成時 MODEL 圖片名尚未生效；
  本輪另加同名改真名防護。）
- Font GUID：VBX（自訂）控制項 `BeginProperty Font`
  加 StdFont CLSID `{0BE35203-8F91-11CE-9DE3-00AA004BB851}`，
  內建控制項不帶（公開 FRM 範例/VBLM 文件對照）。
  46 專案共 155 個 Font 區塊，其中 8 個帶 GUID（自訂類）。
- 控制字元：`_exp_fmt_str` 將 NUL 等控制字元（tab 除外）
  以 `?` 代替，避免破壞 FRM 行結構（串流字串屬性另有
  FRX 字串記錄路徑保留原始位元組）。
- FRX 參照種類判斷補 `^Pic`（PicUp/PicDown 正確歸類
  圖片記錄）。

### 2.2 檢查器擴項

解碼器內建 `parse_exported_project()` 與獨立檢查器
`strict_checker_v25.py`（v24 版複製擴項）同步新增：

- 同區塊重複設計屬性（`frm_no_duplicate_props`）
- FRM 控制字元（`frm_no_control_chars`）
- Font GUID 規則（`frm_font_guid_rule`：自訂帶、內建不帶）
- Begin 識別字、&H 色碼格式、字串引號平衡（含 FRM
  `Object = "{GUID}#…"; "….OCX"` 行格式專檢）
- MAK 欄位：ProjWinSize 四整數、ProjWinShow 整數、
  ExeName .EXE/.SCR（.SCR 為螢幕保護程式，實樣本
  DBEAR.SCR 證實不可只認 .EXE）
- VBP 欄位：Type 列舉、Name 識別字、ExeName32、
  MajorVer 等數值欄位；BAS Attribute VB_Name 與檔名一致

### 2.3 46 樣本重新匯出驗證

同 v24 口徑（v24 盲 19 + v23 盲 19 + v23-C 8），
`export_validate_v25.py`，結果 `export_v25.json` /
`exports_v25/`：

| 項目 | v24 exports_after | v25 exports_v25 |
|---|---|---|
| 重複設計屬性總數 | 574（X1/Y1/X2/Y2 各 104、Shortcut 101、Picture 19、Checked 17、Enabled 13、Visible 8） | **0** |
| FRM 控制字元 | 422（全在 FontMonster31/MainForm.FRM，NUL 404） | **0** |
| Font 區塊 / 帶 GUID | 155 / 0 | 155 / 8 |
| PicBtn Picture/PicUp/PicDown | 38 / 0 / 0 | 0 / 19 / 19 |
| 內建檢查器 | 7,193/7,193（v24 口徑） | **25,878/25,878** |
| 獨立嚴格檢查器 | 83,911/83,911（v24 口徑） | **141,334/141,334** |

匯出統計（分母口徑同前）：parsed_props 32,996、
exported_named 31,389（named_ratio 0.9513）、
exported_comment 1,607、lost_props 0、pictures 881。
注意：與 v24 數字差異含 backup_v24 解碼器本身相對
exports_after 生成時點的進展（MODEL 圖片名等），非全為
本輪修復，不灌分宣稱。

IDE 實開仍未測：以上僅格式層級證據，不宣稱 VB3/VB6 IDE
可直接開啟。未對映 VBX 在 VB6 目標仍僅保留裸類別名
（不捏造 GUID）；MAK 的 .VBX 裸檔名行（真檔有全路徑例）
維持現況明標。

## 3. UPX 舊版殘餘覆蓋

自源碼建置（工具只在本目錄，不打包樣本）：

- UCL 1.03（SHA-256 `b865299f…0348`，與公開值一致）
- UPX 2.03 源碼（SHA-256 `5c8aa10c…5353`；
  建置調整：移除 src/Makefile 的 -Werror、
  CXXFLAGS=-std=gnu++98 -fpermissive）
- UPX 1.25 源碼（SHA-256 `531dc224…7c92`；
  UCLDIR 指向 UCL 1.03）

自寫 PE32（mingw32 nostdlib：nostd32.exe、imp32.exe、
libnostd32.dll；現代 mingw 含 TLS callbacks 者舊 UPX
拒絕封裝，PE32+ 亦不支援）封裝後靜態解包
（`upx_old_test/run_upx_old.py`，封裝檔不執行）：

- UPX 2.03：18/18 解包成功（3 檔 × default/nrv2b/
  nrv2d/nrv2e/-1/--best），PackHeader version 13，
  method 2/5/8，解出大小與原檔相同。imp32 與
  `upx -d` 參考差 3 byte（0xD5/0x121/0x124），該處
  本解碼器輸出與原檔相同、參考輸出不同。
  nostd32 與 DLL 的 `upx -d` 本身失敗/segfault
  （舊工具問題），本解碼器解包成功。
- UPX 1.25：15/15 成功封裝者解包成功（--nrv2e 選項
  1.25 不支援，3 例未封裝不計分母），PackHeader
  version 12，method 2/5。

未覆蓋：UPX 1.x 其他版本、2.x 其他版本、PackHeader
v10/v11 真樣本（仍僅合成向量）、LZMA（舊版無此 method）。

## 4. 測試

- `test_pack_v25.py`：**30 PASS / 0 FAIL**
  （PackWin LZ 往返 4、PackWin DOS 真樣本 5、WinLite
  偵測/誠實失敗/負例 4、合成 PackWin NE 7、簽名向量 2、
  匯出去重/PicBtn/Font GUID/控制字元 5、檢查器負例 3）
- `test_decoder_reg.py`（副本）：253 PASS / 1 FAIL；
  該 FAIL（MARK-only 虛構字面值降 partial）在
  backup_v24 基線同樣失敗，為既有問題非本輪引入。
- 匯出驗證 46/46 無錯誤（見 2.3）。
- Patch 套用驗證：套用到 backup_v24 後與副本 identical。

## 5. 下載登記（只靜態分析，不打包不上傳）

| 檔案 | 來源 | 大小 | SHA-256 |
|---|---|---|---|
| packwin.zip | https://www.sac.sk/download/pack/packwin.zip | 30,461 | 8a9518892f0954dd891bc327bfcc6f4de8f65d7984d8f4f3d6b8b522ab9921f4 |
| upx-2.03-src.tar.gz | http://ftp.gwdg.de/pub/misc/freedos/files/devel/upx/upx-2.03-src.tar.gz | 466,173 | 5c8aa10cbde128587b3b8679ce5d8000036b40add2ee45bed06b53a3b024b353 |
| upx-1.25-src.tar.bz2 | https://dl.t2sde.org/mirror/6.0/u/upx-1.25-src.tar.bz2 | 211,385 | 531dc224091a96455427d8bc7aa2919698698edb44b98194ad11bfdbc6f77c92 |
| ucl-1.03.tar.gz | https://www.oberhumer.com/opensource/ucl/download/ucl-1.03.tar.gz | — | b865299ffd45d73412293369c9754b07637680e5c826915f097577cd27350348 |

## 6. 未解清單

1. WinLite segment LZ 格式未解（BootApp INT3 解密 +
   LoadAppSeg 靜態模擬未做）；真樣本僅偵測。
2. PKLite NE / PackWin NE / Shrinker NE 無真樣本；
   PackWin NE 解包僅合成 fixture 驗證。
3. IDE 實開未測（VB3/VB6 皆然）；未對映 VBX 的 VB6
   GUID 不捏造，裸類別名保留。
4. UPX PackHeader v10/v11、1.x/2.x 其他版本無真覆蓋。
5. BAS 偽 Basic 仍可能含非法字串常數等語法問題
   （屬還原口徑，非本輪範圍）。
