# VB 解碼器第三十八輪 E 路：新盲測 21 支（v37 本體量測）

日期：2026-12-31。工作目錄 `work_v38/e_blind/`。本路只做盲測
選樣與 v37 本體量測，**未改解碼器**（根目錄 `vb1_decoder.py`
SHA-256 `e9c7d2b1…a706`，與 `backup_v37_decoder.py` 相同）。
樣本/runtime 只靜態分析、絕不執行、不打包、不上傳；來源全登記
`sources.json`（selected 21、excluded 2,494 exe 項）。

## 結論先行

1. **新盲測 21 支**（VB1 7／VB2 7／VB3 7，exe SHA-256 不在
   既有 13,103 hash 盤點、basename 不在既有語料、archive ID
   不在歷輪已用 10,673 ID；21 支 zip/exe hash、NE import 版本
   已逐支複驗，`verify_selected.log` ALL OK）：
   v37 本體 restored **19,151/20,745＝92.32%**、
   **desync 1**（WFORMAT VB1，見下）、表單 107、
   控制項 1,687、parse_error 5（WFORMAT 3＋WINTRACE 2）、
   unknown（敘述 reason）**20**、family（敘述 reason）**29**、
   comment_only 1,526。
2. 分版：VB1 **74.63%**（4,481/6,004）、
   VB2 **99.50%**（11,080/11,136）、VB3 **99.58%**
   （3,590/3,605）。VB1 低分主體是 comment_only 1,521
   （既有長尾口徑，WINTRACE 一支佔 1,066）；VB2/VB3 接近
   語料水準（v37 整合 VB2 99.70%／VB3 99.83%）。
3. **desync 1 支**：WFORMAT（VB1）module `FFormat`、
   proc `FormatButton_Click`、desync_off 6155、417 指令，
   尾段全 unknown token（0xaa00/0x5109/0xd636/0x5e3f/
   0x5b13…）。指令層 unknown 181（103 種）全在此 proc，
   形態像中途錯位後整段垃圾 token，非單一新 opcode；
   敘述 reason unknown 為 0（該 proc 敘述計入 comment_only）。
   前兩批盲測 desync 0，本批出現 1，優先供整合/A 路查根因。
4. unknown（敘述）20 全在 WCUTIL（VB2）：token 0x4ed3 x20，
   ctx 固定 `PUSH_2/TAG_INT/GET_PROP_IDX → ? → CALL_PROC/
   STORE_LOCAL_VARIANT`。family（敘述）29 全在 VB2：
   ARRAY_FAMILY 25（WCANVAS 14：0x0126 x6、0x0706 x5、
   0x01e6 x3；WINTRAIL 11：0x02ef x5、0x03ac x4、0x076e x2）
   ＋WCANVAS CALL/LOCAL_FAMILY 0x5fda、LOAD/STORE_FAMILY
   0x30e0 各 1＋GD11 ARITH/CMP_FAMILY 0x37f7、
   VARIANT/STRING_RUNTIME_FAMILY 0x4247 各 1。VB3
   unknown/family 皆 0。

## 1. 選樣

VB1/VB2 密度池（win3coll／MEDLEY／zip91upper／vbdesc9194／
win3id／win3collnodate）已枯竭，先以 `search_pools.py/.log`
查新池：vbdesc9598（description:"visual basic" 1995–1998）
未用 230、zip90（identifier:*_ZIP、1990）未用 210、
vbtitle9198 未用 60（多 VB5/6 工具，未取）、win3share
未用 3、vbxdesc／descvbrun300b 未用 0；既有池剩
win3coll9598 180、zip9294b 1,501、zip9596 1,465、
zip97_98 354、ziploweronly9194b 1,266。
試取批次（stride 以 v37 後 sorted unused 計，量測前定案；
pool distinct VB1 不足 7 時於選樣／量測前追加並登記）：
vbdesc9598 全取 230、win3coll9598 全取 180、zip90 全取
210、ziploweronly9194b off0/stride3（422）、zip9294b
off0/stride3（501）（此時 pool distinct VB1 4／VB2 11／
VB3 25）→ 追加 ziploweronly9194b off1/stride3（422）
（VB1 8）→ 再追加 zip9294b off1/stride3（500）豐富 VB1
pool，共試取 2,465 筆候選（唯一 archive ID 2,464，
`candidates_*.json` 7 檔、`fetch_*.log`；網路錯誤同批次
retry 後殘 216 筆，其中 214 筆「no small zip」確定性
失敗，登記於 candidates）。
NE import 驗版本，URL／archive id／zip 與 exe
bytes+SHA-256 全登記 `sources.json`。選樣規則量測前定案
（`make_sources.py`）：fresh hash、basename 未見、distinct
zip+basename 取最大 exe、非 installer、競品/runtime 排除、
exe≤2MB、每版依 exe bytes 排序等距取 7
（pool distinct VB1 9／VB2 18／VB3 27，`pool_check3.log`）。

| 樣本 | 版 | v37 restored | desync | 來源 |
|---|---|---|---|---|
| PRINTCLP | VB1 | 12/20 60.00% | 0 | PRINTCLP_ZIP |
| CRETE | VB1 | 74/94 78.72% | 0 | CRETE_ZIP |
| WFORMAT | VB1 | 425/542 78.41% | **1** | WIZFOR_ZIP |
| WPFMFIX | VB1 | 610/763 79.95% | 0 | WPFMFIX_ZIP |
| FONTSEE | VB1 | 724/807 89.71% | 0 | FONTSEE2_ZIP |
| REMAKEMU | VB1 | 207/282 73.40% | 0 | REMAKE_ZIP |
| WINTRACE | VB1 | 2429/3496 69.48% | 0 | WINTRACE_ZIP |
| CALENDR2 | VB2 | 104/105 99.05% | 0 | CALENDRS_ZIP |
| TVSETUP | VB2 | 321/321 100% | 0 | TXTVU120_ZIP |
| WINTRAIL | VB2 | 617/628 98.25% | 0 | WTRAL111_ZIP |
| ACCPANEL | VB2 | 822/822 100% | 0 | ACCPAN_ZIP |
| WCUTIL | VB2 | 1334/1360 98.09% | 0 | WCUTIL10_ZIP |
| WCANVAS | VB2 | 2371/2383 99.50% | 0 | WCV11_ZIP |
| GD11 | VB2 | 5511/5517 99.89% | 0 | GD11_ZIP |
| DB2SQL | VB3 | 168/168 100% | 0 | DB2SQL_ZIP |
| YELOWSUB | VB3 | 172/172 100% | 0 | yelowsub |
| MMAKER | VB3 | 677/691 97.97% | 0 | MMAKER21_ZIP |
| ICONCLEN | VB3 | 300/301 99.67% | 0 | CLEN_ZIP |
| OJRACE | VB3 | 1361/1361 100% | 0 | ojrace-browser |
| 3DSTRFGT | VB3 | 568/568 100% | 0 | dk-3-dstft-2 |
| islandsw | VB3 | 344/344 100% | 0 | eftiodgame |
| **合計** | | **19,151/20,745 92.32%** | **1** | 表單 107／控制項 1,687／perr 5 |

樣本存放 `work_v38/e_blind/samples/<archive_id>/`（zip 原檔
＋`extracted/`，含未選候選，約 1.4GB，不打包不上傳）。
量測分塊執行（`run_measure_chunks.sh`/`blind_chunk_*.json`，
單次全跑曾被 SIGTERM，疑並行路線記憶體壓力；合併
`blind_before.json/.log`，與單跑同口徑）。

## 2. 量化明細（`blind_before.json/.log`，measure_blind.py）

敘述 reason（全 21，agg top20 口徑）：comment_only 1,526、
family 29、unknown 20、expr_operand_lost 11、
exit_ambiguous 7、partial_unrestored 2、bare_var_ident 2、
underflow:method_obj 1、explicit:GRAPHICS_FRAME_GUESS 1、
explicit:DISPATCH_125_GUESS 1、bare_residual_unconsumed 1。
分版：VB1 comment_only 1,521（WINTRACE 1,066、WPFMFIX
153、WFORMAT 116、FONTSEE 83、REMAKEMU 75、CRETE 20、
PRINTCLP 8）＋partial_unrestored 2（WFORMAT/WINTRACE
各 1）；VB2 family 29、unknown 20（全 WCUTIL）、
exit_ambiguous 7（GD11 4、WCUTIL 2、WCANVAS 1）、
comment_only 3、bare_var_ident 2（CALENDR2/WCUTIL）；
VB3 expr_operand_lost 11＋DISPATCH_125_GUESS 1（全
MMAKER）、comment_only 2（MMAKER）、
bare_residual_unconsumed 1（ICONCLEN）。partial 計數
（WCUTIL 26、MMAKER 14、WCANVAS 12、WINTRAIL 11 等）與
reason 計數口徑不同（partial 含已渲染但未完全還原者），
勿混加。

指令層普查（`probe_blind.py/.json/.log`，與敘述 reason
口徑不同、勿混加）：unknown 指令 VB1 181（全 WFORMAT
desync proc，103 種 token，top 0xf100 x10、0xed36/0xab36/
0xdd14 各 x6）、VB2 20（全 WCUTIL 0x4ed3）、VB3 0；
family 指令 VB1 344（WINTRACE 144、WFORMAT 140、
FONTSEE 58、REMAKEMU 2；FAMILY mnemonic 多已渲染、
敘述 reason 為 0）、VB2 29（與敘述 family 同數）、
VB3 0。desync 定位：WFORMAT `FFormat.FormatButton_Click`
desync_off 6155（417 指令）1 支，其餘 20 支 0。

## 3. 給整合／後續

- 本 21 支併入語料後為 479 支；整合 quant 請加
  `v38blind21` 組（sources.json 格式與歷輪相同：
  name/exe_path/vb_version；category 已設 `v38blind21`）。
- 優先序建議（證據未查、不硬命名）：WFORMAT desync 1
  （VB1，FormatButton_Click off 6155，unknown 指令 181；
  本批唯一 desync，先查錯位點前一指令長度）、WCUTIL
  unknown 0x4ed3 x20（VB2，GET_PROP_IDX 後固定 ctx）、
  ARRAY_FAMILY 25（VB2 WCANVAS/WINTRAIL，token
  0x0126/0x0706/0x01e6/0x02ef/0x03ac/0x076e）、MMAKER
  expr_operand_lost 11（VB3）、WINTRACE comment_only
  1,066＋parse_error 2、WFORMAT parse_error 3（VB1）。
- 來源池尚餘（扣歷輪已用與本輪試取 2,464 ID）：
  win3coll9598／vbdesc9598／zip90 枯竭（未用 0）、
  zip9294b 未用 500（off2/stride3）、ziploweronly9194b
  未用 422（off2/stride3）、ziplower9194 未用 791、
  zip9596 未用 1,456、zip97_98 未用 354、vbtitle9198
  未用 9（多 VB5/6）。VB1 pool 本輪僅 9（試取 2,465
  筆），下一批 VB1 須靠 zip9294b/ziploweronly9194b
  剩餘 stride 或新池，密度持續下降。
