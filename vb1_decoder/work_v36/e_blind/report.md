# VB 解碼器第三十六輪 E 路：新盲測 21 支（v35 本體量測）

日期：2026-12-31。工作目錄 `work_v36/e_blind/`。本路只做盲測
選樣與 v35 本體量測，**未改解碼器**（根目錄 `vb1_decoder.py`
SHA-256 `278348c7…cef320`，與 `backup_v35_decoder.py` 相同）。
樣本/runtime 只靜態分析、絕不執行、不打包、不上傳；來源全登記
`sources.json`（selected 21、excluded 1,168 exe 項）。

## 結論先行

1. **新盲測 21 支**（VB1 7／VB2 7／VB3 7，exe SHA-256 不在
   既有 10,584 hash 盤點、basename 不在既有語料、archive ID
   不在歷輪已用 8,183 ID；21 支 zip/exe hash 已逐支複驗）：
   v35 本體 restored **14,286/15,420＝92.65%**、**desync 0**、
   表單 121、控制項 2,252、parse_error 0、unknown（敘述
   reason）**22**、family（敘述 reason）**3**、
   comment_only 1,034。
2. 分版：VB1 **78.23%**（3,828/4,893）、
   VB2 **99.66%**（5,214/5,232）、VB3 **99.04%**
   （5,244/5,295）。VB1 低分主體是 comment_only 1,029
   （既有長尾口徑）；VB2/VB3 已接近語料水準。
3. **desync 0 支**（v35 盲測 desync 1 已由整合輪修復，本批
   未再出現新 desync）。
4. unknown 22 集中 ELIM1（VB3）21（token 0x3C3A x21，
   ctx PUSH_SINGLE_CONST_00040003 後、IF_BRANCH2_D 前）與
   FONTPRT2（VB2）1（0x4FFC）。family 3 全在 MINICAL
   （VB2，0x1478 BRANCH/FOR_FAMILY x3）。VBTEST2（VB3）
   72.5%（58/80）partial 22 無 reason 標記，列後續查證。

## 1. 選樣

archive.org 池（stride 以 v35 後 sorted unused 清單計）：
win3coll（collection:softwarelibrary_win3，1991–1994）未用
全取 365（此池至此枯竭）、zip9294 off0/stride8（287）、
zip9596 off0/stride6（293），共試取 945 筆候選
（`candidates_*.json` 3 檔、`fetch_*.log`；網路錯誤同批次
retry 後殘 34 筆皆「no small zip」確定性失敗，登記於
candidates）。NE import 驗版本，URL／archive id／zip 與 exe
bytes+SHA-256 全登記 `sources.json`。選樣規則量測前定案
（`make_sources.py`）：fresh hash、basename 未見、distinct
zip+basename 取最大 exe、非 installer、競品/runtime 排除、
exe≤2MB、每版依 exe bytes 排序等距取 7
（pool distinct VB1 13／VB2 9／VB3 33，`pool_check.py`）。

| 樣本 | 版 | v35 restored | desync | 來源 |
|---|---|---|---|---|
| TEMP | VB1 | 6/16 37.5% | 0 | MEDLEY_SE230165 |
| suman | VB1 | 194/265 73.21% | 0 | win3_tmplus |
| TIMER1_0 | VB1 | 312/467 66.81% | 0 | MEDLEY_SE200033 |
| pbnotepd | VB1 | 741/926 80.02% | 0 | win3_pbnotepd |
| LOANMATE | VB1 | 1047/1164 89.95% | 0 | MEDLEY_SE120015 |
| WINSTOCK | VB1 | 1402/1887 74.3% | 0 | MEDLEY_SE230160 |
| ENGINE | VB1 | 126/168 75.0% | 0 | 4strkeng |
| RECOIL | VB2 | 93/93 100% | 0 | MEDLEY_SE180015 |
| DLL_TEST | VB2 | 295/296 99.66% | 0 | QCARDDLL |
| RATEW15 | VB2 | 47/47 100% | 0 | MEDLEY_SE180002 |
| MINICAL | VB2 | 1480/1489 99.4% | 0 | MEDLEY_SE130040 |
| FONTPRT2 | VB2 | 1185/1188 99.75% | 0 | FONTPRT2_ZIP |
| MACKS | VB2 | 675/675 100% | 0 | MEDLEY_SE130002 |
| ZANTI12C | VB2 | 1439/1444 99.65% | 0 | win3_ZAN12C |
| BEERDEMO | VB3 | 2/2 100% | 0 | BEER_demu_zip |
| DANGFEET | VB3 | 369/369 100% | 0 | DANGFEET_WIN |
| VBTEST2 | VB3 | 58/80 72.5% | 0 | AINET122_ZIP |
| soupdiet | VB3 | 123/123 100% | 0 | 7DAYDIET_ZIP |
| TRAP | VB3 | 334/336 99.4% | 0 | win3_TrapShot |
| CHERRY | VB3 | 1970/1970 100% | 0 | CHERRY44_ZIP |
| ELIM1 | VB3 | 2388/2415 98.88% | 0 | EliminationWhist |
| **合計** | | **14,286/15,420 92.65%** | **0** | 表單 121／控制項 2,252／perr 0 |

樣本存放 `work_v36/e_blind/samples/<archive_id>/`（zip 原檔
＋`extracted/`，含未選候選，約 959MB，不打包不上傳）。

## 2. 量化明細（`blind_before.json/.log`，measure_blind.py）

敘述 reason（全 21）：comment_only 1,034、
partial_unrestored 36（全 WINSTOCK VB1）、unknown 22、
family 3、explicit:VARIANT_TABLE_OP_GUESS 2（TRAP）、
bare_residual_not_rendered 1、bare_residual_unconsumed 1
（皆 FONTPRT2）。分版：VB1 comment_only 1,029＋partial 36
（unknown/family reason 皆 0）；VB2 comment_only 5
（ZANTI12C）、family 3、unknown 1、bare_residual 2；
VB3 unknown 21（全 ELIM1）、VARIANT_TABLE_OP_GUESS 2。
VBTEST2 partial 22、DLL_TEST partial 1、MINICAL partial 9
等 partial 計數與 reason 計數口徑不同（partial 含已渲染
但未完全還原者），勿混加。

指令層普查（`probe_blind.py/.json/.log`，與敘述 reason
口徑不同、勿混加）：unknown 指令 VB1 0、VB2 1
（FONTPRT2 0x4FFC）、VB3 21（ELIM1 0x3C3A x21）；
family 指令 VB1 2,201（WINSTOCK 2,053、LOANMATE 122、
TIMER1_0 23、TEMP 2、suman 1；FAMILY mnemonic 多已渲染、
敘述 reason 為 0）、VB2 3（MINICAL 0x1478
BRANCH/FOR_FAMILY）、VB3 0。

## 3. 給整合／後續

- 本 21 支併入語料後為 437 支；整合 quant 請加
  `v36blind21` 組（sources.json 格式與歷輪相同：
  name/exe_path/vb_version）。
- 優先序建議（證據未查、不硬命名）：ELIM1 unknown
  0x3C3A x21（VB3）、VBTEST2 partial 22 無 reason
  （VB3，72.5%）、MINICAL family 0x1478 x3（VB2）、
  FONTPRT2 unknown 0x4FFC x1（VB2）。
- 來源池尚餘：win3coll 枯竭（未用 0）、zip9294 未用
  2,006、zip9596 未用 1,465、zip97_98 未用 354、
  ziplower9194 未用 3,178（僅搜尋未取樣；VB1/VB2 密度
  未知，win3coll 枯竭後 VB1/VB2 選樣可能需靠此池）。
