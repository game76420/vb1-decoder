# VB 解碼器第三十七輪 E 路：新盲測 21 支（v36 本體量測）

日期：2026-12-31。工作目錄 `work_v37/e_blind/`。本路只做盲測
選樣與 v36 本體量測，**未改解碼器**（根目錄 `vb1_decoder.py`
SHA-256 `c22411e6…ce44f`，與 `backup_v36_decoder.py` 相同）。
樣本/runtime 只靜態分析、絕不執行、不打包、不上傳；來源全登記
`sources.json`（selected 21、excluded 1,599 exe 項）。

## 結論先行

1. **新盲測 21 支**（VB1 7／VB2 7／VB3 7，exe SHA-256 不在
   既有 11,668 hash 盤點、basename 不在既有語料、archive ID
   不在歷輪已用 9,128 ID；21 支 zip/exe hash、NE import 版本
   已逐支複驗，`verify_selected.log` ALL OK）：
   v36 本體 restored **22,777/24,035＝94.77%**、**desync 0**、
   表單 122、控制項 2,781、parse_error 1（WINLOAN VB1）、
   unknown（敘述 reason）**70**、family（敘述 reason）**250**、
   comment_only 930。
2. 分版：VB1 **76.63%**（3,062/3,996）、
   VB2 **97.84%**（13,051/13,339）、VB3 **99.46%**
   （6,664/6,700）。VB1 低分主體是 comment_only 928
   （既有長尾口徑）；VB2 本批被 WALLPIX（91.46%）與
   T&C40（96.91%）拉低，VB3 接近語料水準。
3. **desync 0 支**（連續第二批盲測 desync 0）。
4. unknown 70 集中 WALLPIX（VB2）69（token 0x6396 x28、
   0x63AF x20、0x62A0 x16、0x626B x5，ctx 多在
   LOAD_GLOBAL_ADDR_B 後）與 SEEKER（VB3）1（0x361F）。
   family 250 全在 VB2：T&C40 220（LOAD/STORE_FAMILY
   0x2C49 x141、0x2B84 x41 等）＋WALLPIX 30
   （CALL/LOCAL_FAMILY 0x5EEB x20、CONST/TYPE_DESC_FAMILY
   0x35EA x10）。

## 1. 選樣

win3coll（1991–1994）已枯竭，先以 `search_pools.py/.log`
查新池（archive.org advancedsearch 只查目錄）：medleyid
（identifier:MEDLEY*）未用 106、zip91upper
（identifier:*_ZIP、1991）未用 122、vbdesc9194
（description:"visual basic" 1991–1994）未用 58、win3id
（identifier:win3_*）未用 15、win3collnodate
（collection:softwarelibrary_win3 非 1991–1998）未用 152、
win3coll9598（同 collection 1995–1998）未用 364；
VBRUN100.DLL／VBRUN200 全文等文字池未用 0–1，不取。
試取批次（stride 以 v36 後 sorted unused 計，量測前定案；
pool distinct VB2 不足 7 時於選樣／量測前追加並登記）：
medleyid 未用全取 106、zip91upper 全取 122、vbdesc9194
全取 58、win3id 全取 15（此時 pool distinct
VB1 7／VB2 3／VB3 12）→ 追加 win3collnodate 全取 152、
win3coll9598 off0/stride2（182）（VB2 仍 3）→ 追加
ziploweronly9194b（ziplower9194 扣 zip9294 池與已試取
id 的衍生池）off0/stride4（422）、zip9294b（zip9294 扣
已試取 id）off0/stride4（501），共試取 1,558 筆候選
（唯一 archive ID 1,545，`candidates_*.json` 8 檔、
`fetch_*.log`；網路錯誤同批次 retry 後殘 135 筆皆
「no small zip」確定性失敗，登記於 candidates）。
NE import 驗版本，URL／archive id／zip 與 exe
bytes+SHA-256 全登記 `sources.json`。選樣規則量測前定案
（`make_sources.py`）：fresh hash、basename 未見、distinct
zip+basename 取最大 exe、非 installer、競品/runtime 排除、
exe≤2MB、每版依 exe bytes 排序等距取 7
（pool distinct VB1 16／VB2 9／VB3 29，`pool_check.py`）。

| 樣本 | 版 | v36 restored | desync | 來源 |
|---|---|---|---|---|
| WMEM | VB1 | 7/18 38.89% | 0 | WMEM10_ZIP |
| FONTVIEW | VB1 | 54/77 70.13% | 0 | VBFONT_ZIP |
| TXTPRIME | VB1 | 20/26 76.92% | 0 | TXTPRIME_ZIP |
| WINLOAN | VB1 | 687/810 84.81% | 0 | MEDLEY_SE230130 |
| PCODE123 | VB1 | 523/726 72.04% | 0 | MEDLEY_SE160022 |
| ICLOCKS | VB1 | 437/563 77.62% | 0 | ICLOCKS_ZIP |
| CHASTITY | VB1 | 1334/1776 75.11% | 0 | CHASTITY_ZIP |
| JUNQUE | VB2 | 18/18 100% | 0 | MEDLEY_SE100012 |
| ICONMOVE | VB2 | 60/60 100% | 0 | ICNMVE10_ZIP |
| WALLPIX | VB2 | 910/995 91.46% | 0 | WALLPIX_ZIP |
| FONTME! | VB2 | 2191/2191 100% | 0 | FONTME12_ZIP |
| C-LINE | VB2 | 3191/3208 99.47% | 0 | C_LINE11_ZIP |
| WN5X5-20 | VB2 | 1073/1080 99.35% | 0 | win-5x5-solitaire-2.0-windows-1993 |
| T&C40 | VB2 | 5608/5787 96.91% | 0 | MEDLEY_SE200013 |
| MAGICKNO | VB3 | 32/32 100% | 0 | MEDLEY_SE130004 |
| SEEKER | VB3 | 718/723 99.31% | 0 | SEEKER12_ZIP |
| PHCODE | VB3 | 635/640 99.22% | 0 | phcode_SoftwareLibrary |
| YZ15 | VB3 | 776/778 99.74% | 0 | YZ_1020 |
| BMASTER2 | VB3 | 2253/2254 99.96% | 0 | BMASTER2 |
| DUCKS | VB3 | 112/112 100% | 0 | DUCKS_SCR |
| COOK4 | VB3 | 2138/2161 98.94% | 0 | MEDLEY_SE210008 |
| **合計** | | **22,777/24,035 94.77%** | **0** | 表單 122／控制項 2,781／perr 1 |

樣本存放 `work_v37/e_blind/samples/<archive_id>/`（zip 原檔
＋`extracted/`，含未選候選，約 1.1GB，不打包不上傳）。

## 2. 量化明細（`blind_before.json/.log`，measure_blind.py）

敘述 reason（全 21，agg top20 口徑）：comment_only 930、
family 250、underflow:binop 85、unknown 70、
bare_residual_unconsumed 22、underflow:dateserial 20、
underflow:date_part 19、explicit:GRAPHICS_FRAME_GUESS 14、
underflow:call_arg 14、explicit:FAR_STUB_GUESS 12、
exit_ambiguous 10、partial_unrestored 6。分版：VB1
comment_only 928＋partial_unrestored 6（全 WINLOAN；
unknown/family reason 皆 0）；VB2 family 250
（T&C40 220＋WALLPIX 30）、unknown 69（全 WALLPIX）、
underflow 群（binop 85、dateserial 20、date_part 19、
call_arg 14 等全 T&C40）、GRAPHICS_FRAME_GUESS 14＋
FAR_STUB_GUESS 10（C-LINE）、exit_ambiguous 10（T&C40）；
VB3 bare_residual_unconsumed 18（COOK4 16＋PHCODE 2）、
DISPATCH_52_GUESS 4（PHCODE）、FAR_STUB_GUESS 2、
unknown 1（SEEKER）、comment_only 1。partial 計數
（WALLPIX 85、T&C40 179、COOK4 23 等）與 reason 計數
口徑不同（partial 含已渲染但未完全還原者），勿混加。

指令層普查（`probe_blind.py/.json/.log`，與敘述 reason
口徑不同、勿混加）：unknown 指令 VB1 0、VB2 69
（全 WALLPIX：0x6396 x28、0x63AF x20、0x62A0 x16、
0x626B x5）、VB3 1（SEEKER 0x361F，ctx PUSH_1 後、
PUSH_IMM16 前）；family 指令 VB1 509（WINLOAN 409 等；
FAMILY mnemonic 多已渲染、敘述 reason 為 0）、
VB2 250（T&C40 LOAD/STORE_FAMILY 220、WALLPIX
CALL/LOCAL_FAMILY 20＋CONST/TYPE_DESC_FAMILY 10）、
VB3 0。desync 定位 0 支。

## 3. 給整合／後續

- 本 21 支併入語料後為 458 支；整合 quant 請加
  `v37blind21` 組（sources.json 格式與歷輪相同：
  name/exe_path/vb_version）。
- 優先序建議（證據未查、不硬命名）：WALLPIX unknown
  0x6396/0x63AF/0x62A0/0x626B 共 69＋family 30
  （VB2，91.46%，本批 VB2 最大缺口）、T&C40 family
  LOAD/STORE 220＋underflow 群（binop 85、dateserial 20、
  date_part 19、call_arg 14，VB2，96.91%）、SEEKER
  unknown 0x361F x1（VB3）、COOK4
  bare_residual_unconsumed 16（VB3）、WINLOAN
  parse_error 1＋partial_unrestored 6（VB1）。
- 來源池尚餘（扣歷輪已用與本輪試取 1,545 ID）：
  win3coll／medleyid／zip91upper／vbdesc9194／win3id／
  win3collnodate 枯竭（未用 0）、win3coll9598 未用 180、
  zip9294 未用 1,501、zip9596 未用 1,465、zip97_98
  未用 354、ziplower9194 未用 2,326（其中
  ziploweronly9194 未用 1,266）。VB1/VB2 密度池
  （win3coll／MEDLEY）已枯竭，後續盲測 VB1/VB2 須靠
  zip9294／ziplower9194 大批次試取（本輪 VB2 distinct 9
  靠 923 筆 zip 池追加才湊足）。
