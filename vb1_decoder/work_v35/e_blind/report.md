# VB 解碼器第三十五輪 E 路：新盲測 21 支（v34 本體量測）

日期：2026-12-31。工作目錄 `work_v35/e_blind/`。本路只做盲測
選樣與 v34 本體量測，**未改解碼器**（根目錄 `vb1_decoder.py`
SHA-256 `1239653e…a51c2`，與 `backup_v34_decoder.py` 相同）。
樣本/runtime 只靜態分析、絕不執行、不打包、不上傳；來源全登記
`sources.json`（selected 21、excluded 1,060 exe 項）。

## 結論先行

1. **新盲測 21 支**（VB1 7／VB2 7／VB3 7，exe SHA-256 不在
   既有 9,493 hash 盤點、basename 不在既有語料、archive ID
   不在歷輪已用 7,306 ID；21 支 zip/exe hash 已逐支複驗）：
   v34 本體 restored **21,773/23,897＝91.11%**、**desync 1**、
   表單 154、控制項 2,595、parse_error 5、unknown（敘述
   reason）**181**、family（敘述 reason）**12**、
   comment_only 1,826。
2. 分版：VB1 **77.31%**（6,299/8,148，desync 1）、
   VB2 **98.17%**（5,671/5,777）、VB3 **98.31%**
   （9,803/9,972）。VB1 低分主體是 comment_only 1,826
   （既有長尾口徑）；VB2/VB3 已接近語料水準。
3. **desync 1 支**：TIMEBILL（VB1）`InvEditor.Standard_Click`，
   desync_off 31,342（0x7A6E），第 690 條指令起 token
   0xD60C 無 mnemonic、其後整段錯位解碼（該 proc 共 1,450
   條、unknown 指令 357 條多為錯位後果，非 357 種未知
   opcode）。根因未證（operand 長度誤計或內嵌資料皆可能），
   定位見 `probe_timebill.log`，留整合/後續輪查 handler 證據。
4. unknown 181 集中兩支 VB3：ADDER30 108、WINLABEL 71
   （另 MP1 VB2 2）。family 12 全在 VB2：MP1 7、PROJCTIL 4、
   SYSINRT1 1。

## 1. 選樣

archive.org 池（stride 以 v34 後 sorted unused 清單計）：
zip9192（1991–1992）未用全取 205、zip9294 stride 4/10
（264，網路錯誤 55 筆同批次 retry 後剩 2）、zip9596
stride 1/10（197）；前三批 pool 僅 VB1 4／VB2 3（<7），
於選樣／量測前追加 descvbx 未用全取 33 與 win3coll
（collection:softwarelibrary_win3，1991–1994）stride 0/3
（183），共試取 882 筆候選（`candidates_*.json` 5 檔、
`fetch_*.log`；新查詢查證見 `search_pools.py/.log`，
descvbrun100/200、VBRUN200.DLL 等文字池未用皆 0）。
NE import 驗版本，URL／archive id／zip 與 exe bytes+SHA-256
全登記 `sources.json`。選樣規則量測前定案
（`make_sources.py`）：fresh hash、basename 未見、distinct
zip+basename 取最大 exe、非 installer、競品/runtime 排除、
exe≤2MB、每版依 exe bytes 排序等距取 7
（pool distinct VB1 12／VB2 11／VB3 18，`pool_check.py`）。

| 樣本 | 版 | v34 restored | desync | 來源 |
|---|---|---|---|---|
| QRUNNER | VB1 | 99/147 67.35% | 0 | QRUNNER_ZIP |
| NAGME | VB1 | 199/261 76.25% | 0 | NAGME8_ZIP |
| SANITY | VB1 | 259/444 58.33% | 0 | SANITY_ZIP |
| WA12FG | VB1 | 789/1003 78.66% | 0 | MEDLEY_SE230072 |
| SLM2 | VB1 | 1147/1410 81.35% | 0 | SLM20_ZIP |
| TIMEBILL | VB1 | 3081/3990 77.22% | **1** | MEDLEY_SE200040 |
| ANSIKEY | VB1 | 725/893 81.19% | 0 | ANSIKEY_ZIP |
| SYSINRT1 | VB2 | 23/24 95.83% | 0 | MEDLEY_SE190145 |
| SPLTMIDI | VB2 | 63/63 100% | 0 | SPLTMIDI_ZIP |
| PROJCTIL | VB2 | 242/246 98.37% | 0 | MEDLEY_SE160068 |
| MP1 | VB2 | 1008/1048 96.18% | 0 | MSGPAD20_ZIP |
| VAMPIRE | VB2 | 2213/2274 97.32% | 0 | win3_UCS2V100 |
| RUSSPAD | VB2 | 216/216 100% | 0 | MEDLEY_SE180047 |
| ORIENT | VB2 | 1906/1906 100% | 0 | MysteriesOfTheOrient |
| DLAUNCH | VB3 | 21/21 100% | 0 | DLAUNCH1_ZIP |
| SSCONFIG | VB3 | 162/162 100% | 0 | SNDSHF_ZIP |
| IPMGR | VB3 | 437/439 99.54% | 0 | IPMGR_10_ZIP |
| LSORTWN3 | VB3 | 968/969 99.9% | 0 | LS351W_ZIP |
| ADDER30 | VB3 | 1451/1529 94.9% | 0 | ADDER30_ZIP |
| WINLABEL | VB3 | 3109/3195 97.31% | 0 | WLAB1B_ZIP |
| phonebas | VB3 | 3655/3657 99.95% | 0 | PHONEB21_ZIP |
| **合計** | | **21,773/23,897 91.11%** | **1** | 表單 154／控制項 2,595／perr 5 |

樣本存放 `work_v35/e_blind/samples/<archive_id>/`（zip 原檔
＋`extracted/`，含未選候選，約 627MB，不打包不上傳）。

## 2. 量化明細（`blind_before.json/.log`，measure_blind.py）

敘述 reason（全 21）：comment_only 1,826、unknown 181、
partial_unrestored 23、underflow:array_idx 22、family 12、
underflow:binop 12、spurious_literal 11、
bare_residual_unconsumed 11、bare_array_fragment 6、
exit_ambiguous 3、其餘 ≤2。
分版：VB1 comment_only 1,826＋partial 23（unknown/family
reason 皆 0）；VB2 underflow:array_idx 22（全 MP1）、
family 12、bare_residual 11（全 VAMPIRE）、
spurious_literal 10（MP1）、unknown 2（MP1 0x22E4 x2）；
VB3 unknown 179、underflow:binop 12（ADDER30）、
DISPATCH_29_GUESS 2、RECORD_COPY_GUESS 2。

指令層普查（`probe_blind.py/.json/.log`，與敘述 reason
口徑不同、勿混加）：unknown 指令 VB1 357（全 TIMEBILL
desync 錯位段）、VB2 2（0x22E4）、VB3 179
（ADDER30 108：0x2C65 x33、0x629E x20、0x31B6 x14、
0x20 x8、0x1A x7…；WINLABEL 71：0x7223 x19、0x724F/0x1/
0x11A/0x73A7 各 x7、0x2F2C x6、0x6FB3 x5…，0x7223/0x73A7
與 v34 ESUNITS 殘 unknown 同族）；family 指令 VB1 845
（FAMILY mnemonic 多已渲染、敘述 reason 為 0，TIMEBILL
佔 794 含錯位段）、VB2 12（MP1 0x3148 LOAD/STORE_FAMILY
x6、PROJCTIL 0x0F8A ARRAY_FAMILY x4、SYSINRT1 0x3951
ARITH/CMP_FAMILY x1、MP1 0x0F25 ARRAY_FAMILY x1）、VB3 0。

## 3. 給整合／後續

- 本 21 支併入語料後為 416 支；整合 quant 請加
  `v35blind21` 組（sources.json 格式與歷輪相同：
  name/exe_path/vb_version）。
- 優先序建議（證據未查、不硬命名）：TIMEBILL desync 根因
  （VB1，影響整段錯位）、ADDER30 unknown 108 與 WINLABEL
  0x7223 族 71（VB3）、MP1 underflow:array_idx 22＋
  family 7（VB2）。
- 來源池尚餘：win3coll stride 1–2/3（VB1/VB2 密度高）、
  zip9294 stride 5–9/10、zip9596 stride 2–9/10、zip97_98
  未用 354、ziplower9194 未用 3,722（僅搜尋未取樣）。
  候選網路錯誤殘：descvbx 12、win3coll 13、zip9596 12、
  zip9294_4s10 2（已登記於 candidates_*.json）。
