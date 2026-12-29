# VB 解碼器第二十三輪 A 路報告：UPX 靜態解包＋常見 packer 偵測

## 結論

- **UPX PE 靜態解包已實作**（PE32/PE32+，NRV2B/2D/2E＋LZMA，純 Python 標準庫，
  原檔不動、不執行樣本）。38 個真 UPX 封裝樣本**解包成功 38/38**；
  其中 37 個可與 `upx -d` 對照者**逐位元組完全相同 37/37**；
  剩 1 個（nostd64，無 import/reloc）`upx -d` 本身失敗
  （CantUnpackException: xspan_check_range），本解包器成功，
  與封裝前原檔一致率 99.9690%。
- 與封裝前原檔總位元組一致率 **99.8830%**（2,678,442/2,681,579）；
  差異是 `upx -d` 既有行為：PE checksum 清零、IAT/bound-import 資料目錄清零、
  import descriptor 的 OriginalFirstThunk 清零與 descriptor 順序依 UPX import
  清單序。亦即本解包器輸出等同官方解包器輸出，而非逐位元組還原封裝前檔案。
- `--scan` 對 UPX PE **自動解包後再掃描**：VB6-like（import MSVBVM60.DLL）、
  VB5-like DLL（MSVBVM50.DLL）封裝後皆正確辨識 VB 版本與 imports
  （封裝層 stub import 本就含原 DLL，但解包後才有完整 import 清單與區段）。
  新增 CLI `--unpack-upx OUT` 輸出解包後檔案並附掃描結果。
- packer 偵測擴充至 ASPack、PECompact、FSG、MEW、NeoLite、LZEXE、PKLITE、
  EXEPACK、DIET、Petite、MPRESS、NsPack、Themida、VMProtect、Enigma、
  PKLite32 等（節名/簽名，僅偵測不解包；合成表頭測試明標合成）。
- 測試：`test_upx_v23.py` **69 PASS / 0 FAIL**（`test_result.txt`）；
  既有 `test_decoder.py` 對副本迴歸 **254 PASS / ALL PASS**
  （`test_decoder_result.txt`，測試檔路徑調整後執行、未留副本）。

## 重要格式更正：PE 不用 l_info/p_info

任務敘述的 l_info/p_info/b_info 是 UPX 的 **ELF/DOS 佈局**；Windows PE 用
32-byte **PackHeader**（實測 UPX 4.2.2 封裝檔＋公開文件對照一致）：

| offset | 欄位 |
|---|---|
| 0 | magic `UPX!`（前常有版本字串如 `4.22\0`） |
| 4 | header version（實測 13）／format（9=win32/pe、36=win64/pe）／method／level |
| 8 | u_adler、c_adler、u_len、c_len、u_file_size（各 u32 LE） |
| 28 | filter、filter_cto、n_mru、header checksum（bytes 4..30 和 % 251） |

壓縮資料緊接 PackHeader 之後 c_len bytes。定位不靠節名：全檔搜 `UPX!`，
以 header checksum＋壓縮資料 Adler-32 雙重驗證，故**改名 UPX0/UPX1 區段仍可解**
（實測）；抹除魔數或竄改壓縮資料則拒絕解包並明示原因（實測）。
ELF 的 l_info/p_info 另行解析並在 `--scan` 報告（實測 linux/amd64 封裝檔，
l_version=14、l_format=22、p_filesize 正確），ELF 解包未實作。

## 做法

1. **NRV 解壓**（method 2–10：NRV2B/2D/2E × 8/16/32-bit 位元緩衝）：
   控制位元以 LE 字組 MSB 先讀，literal/offset byte 與位元字組交錯消費；
   gamma 編碼 offset、repeat-offset、2D/2E 的 length 低位元塞在 offset、
   結束標記 0xFFFFFFFF。輸出以 u_adler 驗證。
2. **LZMA**（method 14）：前 2 bytes props（pb/lc/lp）＋raw LZMA1，
   用標準庫 `lzma` FORMAT_RAW。
3. **filter 還原**（x86）：CTO 家族 0x24/0x25/0x26/0x36/0x46/0x49
   （含 0x49 的 0F 8x 條件跳躍；disp = BE值 − cto<<24 − operand 位置，
   由實例逐一驗證）與 CT32 0x11–0x19。ARM/ARM64/CTOJR filter 明確 raise 未支援。
4. **尾部原表頭塊**：解壓輸出最後 4 bytes 指向原 PE 表頭＋節表；
   其後 extra 塊為條件式佈局（實測歸納，總長唯一對應）：
   `[import 8B][reloc 5B][icon count 2B]` 的子集，長度 0/2/5/7/8/10/13/15。
5. **import 重建**：UPX 緊湊 import 清單（DLL 名在 packed import 資料內的
   offset、IAT offset、逐函式 `01+名稱`／`FF+u16 序號`／
   `FE+packed import 資料內現成 IAT 值 offset`）；
   名稱回寫至 IAT slot 現值指向的 hint/name 區、DLL 名回寫 descriptor
   name 區、descriptor FirstThunk 還原。FE 語意由序號 7/42/1000/0x1234
   四組重封裝實驗證實（operand 恆指向 packed import 區的序號值）。
6. **reloc 重建**：gap 編碼（1B／0xF0 高位＋2B／F0 00 00＋4B）還原
   HIGHLOW/DIR64 fixup 位置，值由 big-endian 儲存形還原
   （+image_base+first_rva），LOW/HIGH 清單（flag 4/2），
   重建標準 reloc 表寫回原目錄位置。
7. **export 重建**：UPX 把 export 表留在未壓縮區時，依
   dir→funcs→name ptrs→ords→DLL 名→函式名→forwarder 順序重建，
   forwarder 字串辨識（函式值落在 stored export 範圍內）。
8. **資源**：保留資源（version/icon 等，前 4 bytes 為原 RVA）回拷；
   原資源目錄被清零時以 packed 緊湊目錄結構重建並修正 data entry RVA；
   icon group count 欄位還原（多 icon 未實測，見未解）。
9. **組裝**：packed DOS stub＋原表頭/節表＋各區段 raw＋overlay 保留
   （實測 overlay 往返相同）；checksum 與 IAT/bound-import 目錄清零（同 upx -d）。
10. **整合**：`--scan` 自動解包掃描（遞迴上限 3 層，雙層封裝可逐層解）；
    scan dict 新增 `packers`/`upx_info`/`upx_error`/`unpacked_scan`
    （JSON 可序列化，實測）；一般解碼路徑遇 PE 改印掃描結果與提示
    （原行為為 NEFile 例外 traceback）；`--unpack-upx OUT` 明確輸出。

## 測試證據

樣本全部自寫、自封裝（系統 UPX 4.2.2，apt upx-ucl；環境重啟後由
apt 快取 .deb 解出工具至 `tools_bin/`，僅作封裝/對照工具，未執行任何樣本）：

- PE32+：mingw64 hello（NRV2B/2D/2E/LZMA/best/fast/default）、
  含 version+RCDATA 資源版、DLL export 版、nostdlib 無 import/reloc 版。
- PE32：`samples/make_pe32.py` 合成 VB6-like exe（MSVBVM60 import、
  E8/E9/0F84 filter 目標、資源四型、HIGHLOW reloc）、VB5-like DLL
  （MSVBVM50、序號 import、export+forwarder）、無 reloc／無 import／
  無資源變體，各 × NRV2B/2D/2E/LZMA；overlay、icon count=3、
  delay-import、序號 7/1000/4660 變體。
- ELF：gcc hello_linux 以 UPX 封裝，驗 l_info/p_info 解析。
- 竄改：改名區段（可解）、抹魔數（拒絕）、竄改壓縮 byte（Adler 拒絕）。
- 合成 packer 表頭（明標合成）：11 種節名、4 種 DOS 0x1C 簽名、
  4 種簽名字串、合成 NE+PKLITE，偵測全中。**合成僅驗偵測邏輯，
  不代表真 packer 樣本覆蓋。**

量化（`test_result.txt`）：解包 38/38；與 upx -d 相同 37/37
（1 例 upx -d 本身失敗）；vs 原檔 99.8830%；scan VB5/VB6 辨識全對；
總計 69 PASS / 0 FAIL。迴歸 test_decoder 254 PASS。

## NE 封裝（目標 4）評估

- UPX 不支援 NE/Win16；LZEXE/EXEPACK 為 DOS MZ packer，
  對 NE 檔案不適用（會破壞 NE 表頭定位）。
- 支援 NE 封裝的公開工具為 PKLite 2.01+、WinLite、PackWin、Shrinker
  （公開資料查證）。本輪**無真 NE 封裝樣本**可驗證，
  故僅做偵測（NE/MZ 檔出現 PKLITE 等簽名時 `--scan` 明標
  「僅偵測未解包、無樣本驗證」），不宣稱可解。
  若日後取得 PKLite 2.01 封裝的 VB1–3 樣本，可再評估其 NE 段壓縮格式。

## 未解／限制（誠實列）

- **舊版 UPX 無樣本**：VB5/6 年代常見 UPX 1.x–3.x（PackHeader v10–12、
  filter 0x24/0x26/0x36）依公開文件版面相同且已實作，
  但本輪只有 UPX 4.2.2（v13）實測；v14 flags/gap 依文件解析、未實測。
- ARM/ARM64（WinCE/ARM64 PE）filter 0x50–0x53、CTOJR 0x80–0x87 未還原
  （明確 raise，不產出錯誤檔案）；VB 目標為 x86，不影響。
- import extra 第二欄位在所有樣本皆 0（delay-import 變體亦然）；
  非零時警告未重建（疑 delay-import 塊，語意未證實）。
- 多 icon group count 還原未實測（count=3 單 icon 樣本 UPX 未截斷、
  extra 欄位為 0，往返相同；真多 icon 樣本缺）。
- bound import、憑證表（Authenticode）未驗證：憑證存在時僅警告，
  overlay 處理可能不正確；解包後簽章本就失效（同 upx -d）。
- ELF/DOS（COM/EXE/SYS）UPX 僅偵測＋l_info 解析，未解包。
- 其他 packer（ASPack 等）僅偵測，未解包；節名/字串可改可偽造，
  偵測為線索非定論（報告以證據形式呈現）。
- VB5/6 native vs p-code 仍未判定（沿用 v22 口徑，解包後 import 層級辨識）。
- 效能：純 Python NRV 約每 250KB 解壓輸出數秒（VM 限流下實測），
  MB 級 VB6 exe 預期數十秒；LZMA 走標準庫 C 實作快得多。

## 交付檔案（work_v23/a_upx/）

- `vb1_decoder.py` — 副本（根目錄本體未動；SHA-256
  237a6c1dfc0e73368981f60dc37f8324b28684b3ecfa4c73ccc812f96453fb59）
- `vb_decoder_v23_a.patch` — diff -u 對根目錄原版（已驗證可乾淨套用、
  結果雜湊一致；SHA-256 2fd9c92909bb0516df2b0584f253e807662b83f28602c1c6e5ff3561d0cd016e）
- `test_upx_v23.py`、`test_result.txt`（69 PASS）、
  `test_decoder_result.txt`（迴歸 254 PASS）
- `samples/` — 自寫樣本與封裝檔（含 `make_pe32.py` 合成器、原始碼）
- `tools_bin/` — apt 快取解出的 UPX 4.2.2 工具（封裝/對照用，非交付本體）
