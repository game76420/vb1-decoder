# VB1/VB2/VB3 萬用解碼器（Python 版，第三十五輪）

Visual Basic 1.0/2.0/3.0（VBRUN100/200/300）p-code 靜態解碼器／
反編譯器，純 Python 標準函式庫，不依賴 pip 套件。
**只做靜態分析，絕不執行原版 exe/dll。**

## 第三十五輪（2026-12-31）：繼續加強不如競品項目

五路研究（`work_v35/a_tail|b_sig|c_ide|d_form|e_blind/report.md`）
整合為 v35，整合報告 `work_v35/integrate_report.md`。語料擴至
**416 支**（新盲測 21 支），全 416 支 restored
**641,307/679,673＝94.36%**、desync 0；全 395 支
94.45→**94.47%**（+130、逐支退步 0、改善 27 支）；主 31 支 VB2
**99.80%**/VB3 **99.97%**；新盲測 v34 本體 91.11%（desync 1）
→**91.27%**（desync 0，TIMEBILL 根因修復見下）。

- **敘述長尾**：unknown 130→**0**、family 38→**0**（全 395
  口徑）；OBJECT_ASSIGN 方向翻正（文字修正、計數不變）。
- **TIMEBILL desync 修復**：VB1 條件分支鏈（Double/Currency/
  Variant 真跳等 20 入口）handler 證據 oplen=2 補齊，全 416
  支 desync 0。
- **完整簽名**：參數描述子掃描 v2＋呼叫端標記嚴格升級，
  證實 94.73→**96.36%**（4,074/4,228、未完整 223→154）、
  含推定 **97.92%** 分開計。
- **Declare**：證實 46.32% 天花板再確認（727 支無呼叫點）；
  含轉移推定 100→**99.93%**（剩 1 支，推定衝突揭露、非證實
  退步，推定分開計）；Alias 格式未存再查證。
- **IDE 證據**：匯出 256 支、strict 159 種
  **1,892,499/1,892,527**（整合後實測，失敗 28 為原版值保留）；
  **IDE 實開未測明標**。WinLite 新假設全否證，維持僅偵測；
  VB5/VB6 轉介＋VB4/.NET 區分。
- **表單**：九維度等權證實 88.81→**88.88%**（保守 88.83%
  並列不擇高）。

### 競品對照（VB Source Code Recovery 宣稱，未實測；口徑不同明講）

| 項目 | 競品宣稱 | 本工具 v35 | 判定 |
|---|---|---|---|
| 價格/授權 | US$149 起付費 | 免費開源 MIT | 領先 |
| 繁中 GUI＋表單預覽 | 未宣稱 | 有（Win3.1 外觀預覽） | 領先 |
| 量化語料 | 其樣本口徑 | 416 支公開量化、desync 0 | 領先（口徑不同） |
| AI 使用說明/證據分級 | 復原報告 | 有，證實/推定/未解逐項明標 | 領先 |
| UPX/PKLite/Shrinker 解包/DLL·OCX/散裝.FRM/掃描 | 有 | 有（WinLite 僅偵測） | 做到 |
| VB5/VB6 | 一支搞定 VB1–VB6 | 辨識＋轉介 VB6 反編譯器（非整合）、VB4/.NET 區分 | 部分 |
| 事件簽名 | 真名＋簽名全對宣稱 | 名 99.9%、完整證實 96.36%（含推定 97.92% 分開計） | 接近，未超越 |
| Declare 簽名 | 56/58 宣稱 | 型別證實 46.32%（含轉移推定 99.93% 分開計） | 部分→接近 |
| 專案匯出 IDE 可開 | VB3/VB6 直接開宣稱 | strict 1,892,499/1,892,527，IDE 實開未測 | 部分，未證實 |
| 敘述還原率 | 98.1% 宣稱 | 嚴格 94.36%（416 支）／94.47%（395 支）／可執行 99.52%（v33 量測，分母口徑不同）；VB2 99.42%/VB3 99.46%（416 支） | 差距（不可直接比） |
| VB1 真名 | 識別字 99.5% 宣稱 | 程序名 99.80% | 接近（口徑不同） |

不宣稱超越未實測的競品數字；差距項逐輪攻。

## 第三十四輪（2026-12-31）：繼續加強不如競品項目

五路研究（`work_v34/a_statement|b_sig_declare|c_ide_ne|d_blind|e_form/report.md`）
整合為 v34，整合報告 `work_v34/integrate_report.md`。語料擴至
**395 支**（新盲測 21 支），全 395 支 restored
**619,356/655,763＝94.45%**、desync 0；全 374 支
94.37→**94.44%**（+441、逐支退步 0）；主 31 支 VB2
**99.80%**/VB3 **99.97%**；新盲測 v33 本體 91.25→**94.58%**。

- **敘述長尾**：call_indirect 93→**0**、partial 235→88、
  family 105→37、unknown 81→30（全 374 口徑）。
- **完整簽名**：heap 模板參數描述子掃描，證實
  94.63→**94.73%**、含推定 **97.80%** 分開計。
- **Declare**：剩 2 支本體 MUSCLE.VBX 靜態反組譯結案，
  含轉移推定 99.87→**100%**（推定分開計）；證實 46.32%
  為天花板查證，不灌分。
- **IDE 證據**：匯出 235 支、strict 157 種
  **1,464,706/1,464,727**、真 designer 檔逐欄對照；
  **IDE 實開未測明標**。WinLite 新假設全否證，維持僅偵測。
- **表單**：九維度等權證實 **88.81%**（保守 88.19% 並列）。

### 競品對照（VB Source Code Recovery 宣稱，未實測；口徑不同明講）

| 項目 | 競品宣稱 | 本工具 v34 | 判定 |
|---|---|---|---|
| 價格/授權 | US$149 起付費 | 免費開源 MIT | 領先 |
| 繁中 GUI＋表單預覽 | 未宣稱 | 有（Win3.1 外觀預覽） | 領先 |
| 量化語料 | 其樣本口徑 | 395 支公開量化、desync 0 | 領先（口徑不同） |
| AI 使用說明/證據分級 | 復原報告 | 有，證實/推定/未解逐項明標 | 領先 |
| UPX/PKLite/Shrinker 解包/DLL·OCX/散裝.FRM/掃描 | 有 | 有（WinLite 僅偵測） | 做到 |
| VB5/VB6 | 一支搞定 VB1–VB6 | 辨識＋轉介 VB6 反編譯器（非整合） | 部分 |
| 事件簽名 | 真名＋簽名全對宣稱 | 名 99.9%、完整證實 94.73%（含推定 97.80% 分開計） | 接近，未超越 |
| Declare 簽名 | 56/58 宣稱 | 型別證實 46.32%（含轉移推定 100% 分開計） | 部分→接近 |
| 專案匯出 IDE 可開 | VB3/VB6 直接開宣稱 | strict 1,464,706/1,464,727，IDE 實開未測 | 部分，未證實 |
| 敘述還原率 | 98.1% 宣稱 | 嚴格 94.45%／可執行 99.52%（v33 量測，分母口徑不同） | 差距（不可直接比） |
| VB1 真名 | 識別字 99.5% 宣稱 | 程序名 99.80% | 接近（口徑不同） |

不宣稱超越未實測的競品數字；差距項逐輪攻。

## 第三十三輪（2026-12-30）：加強不如競品的項目

四路研究（`work_v33/a_statement|b_sig_declare|c_ide_ne|d_blind/report.md`）
整合為 v33，整合報告 `work_v33/integrate_report.md`。語料擴至
**374 支**（新盲測 21 支），全 374 支 restored
**588,191/623,274＝94.37%**、desync 0；全 353 支
94.35→**94.45%**（+3,537）；主 31 支 VB2 **99.80%**/VB3
**99.94%**；新盲測 v32 本體 91.49→**91.82%**（desync 0）。

- **敘述率雙口徑**：嚴格口徑不變為標題數字；可執行口徑
  （分母僅扣編譯器標記，真未還原註解仍計）**99.52%**，
  VB1 可執行 **99.73%**（標記佔 VB1 分母 18.07%）。
  與競品宣稱 98.1% 雙口徑並列對照，分母定義未知、
  不宣稱超越。長尾 expr_operand_lost 277→113、
  underflow:array_idx 181→32、VB1 partial 319→230。
- **完整簽名**：VB2/VB3 表單定義 0x80 型漏收根因修復
  （59 張），證實 90.96→**94.63%**、含推定 **97.09%**
  分開計。
- **Declare**：新增第三方 DLL 本體反組譯 F 轉移層
  （推定分開計），證實 46.32% 不變、含推定
  99.13→**99.87%**（剩 2 支）。
- **IDE 證據**：匯出 214 支、strict 150 種
  **1,271,123/1,271,142**；**IDE 實開未測明標**。
- **VB5/VB6 轉介**：辨識後明示可用張書維 VB6 反編譯器
  https://github.com/game76420/vb6-decompiler（不整合核心）。
- **WinLite**：新假設全否證，維持僅偵測。

### 競品對照（VB Source Code Recovery 宣稱，未實測；口徑不同明講）

| 項目 | 競品宣稱 | 本工具 v33 | 判定 |
|---|---|---|---|
| 價格/授權 | US$149 起付費 | 免費開源 MIT | 領先 |
| 繁中 GUI＋表單預覽 | 未宣稱 | 有（Win3.1 外觀預覽） | 領先 |
| 量化語料 | 其樣本口徑 | 374 支公開量化、desync 0 | 領先（口徑不同） |
| AI 使用說明/證據分級 | 復原報告 | 有，證實/推定/未解逐項明標 | 領先 |
| UPX/PKLite/Shrinker 解包/DLL·OCX/散裝.FRM/掃描 | 有 | 有（WinLite 僅偵測） | 做到 |
| VB5/VB6 | 一支搞定 VB1–VB6 | 辨識＋轉介 VB6 反編譯器（非整合） | 部分 |
| 事件簽名 | 真名＋簽名全對宣稱 | 名 99.9%、完整證實 94.63%（含推定 97.09% 分開計） | 接近，未超越 |
| Declare 簽名 | 56/58 宣稱 | 型別證實 46.32%（含轉移推定 99.87% 分開計） | 部分→接近 |
| 專案匯出 IDE 可開 | VB3/VB6 直接開宣稱 | strict 1,271,123/1,271,142，IDE 實開未測 | 部分，未證實 |
| 敘述還原率 | 98.1% 宣稱 | 嚴格 94.37%／可執行 99.52%（分母口徑不同） | 差距（不可直接比） |
| VB1 真名 | 識別字 99.5% 宣稱 | 程序名 99.80% | 接近（口徑不同） |

不宣稱超越未實測的競品數字；差距項逐輪攻。

## 第三十二輪（2026-12-30）：原則一樣，各項超越競品

五路研究（`work_v32/a_expr|b_sig_declare|c_ide_ne|d_form|e_blind/report.md`）
整合為 v32，整合報告 `work_v32/integrate_report.md`。語料擴至
**353 支**（新盲測 21 支），全 353 支 restored
**568,444/602,494＝94.35%**、desync 0；全 332 支
94.40→**94.54%**（+833，2 支誠實降級明列）；主 31 支 VB2
**99.77%**/VB3 **99.91%**；
新盲測 v31 本體 91.47%→**91.57%**（desync 0）。

- **敘述長尾**：expr_operand_lost 693→253、unknown
  208→108、family 201→114、call_indirect 102→7
  （全 332 口徑，堆疊模型根因 handler 證實）。
- **完整簽名/Declare**：簽名證實 90.96% 不變（不灌分），
  證實＋任一推定 92.65→**93.80%** 分開計；Declare
  型別證實 46.32%、含轉移推定 99.06→**99.13%**
  分開計（剩 14→13 支）。
- **IDE/WinLite**：匯出擴至 193 支、strict 143 種
  **1,170,144/1,170,156**（剩 12 項原版值保留明列）；
  **IDE 實開未測明標**。WinLite 假設否證、維持僅偵測。
- **表單**：九維度新鏡像 88.00→**88.23%**（保守口徑
  88.00% 並列不擇高）；重疊 2,057、溢出 4.99% 不變。
- **盲測**：新 21 支 desync 0、unknown 5→0、family 33→0。

### 競品對照（VB Source Code Recovery 宣稱，未實測；口徑不同明講）

| 項目 | 競品宣稱 | 本工具 v32 | 判定 |
|---|---|---|---|
| 價格/授權 | US$149 起付費 | 免費開源 MIT | 領先 |
| 繁中 GUI＋表單預覽 | 未宣稱 | 有（Win3.1 外觀預覽） | 領先 |
| 量化語料 | 其樣本口徑 | 353 支公開量化、desync 0 | 領先（口徑不同） |
| AI 使用說明/證據分級 | 復原報告 | 有，證實/推定/未解逐項明標 | 領先 |
| UPX/PKLite/Shrinker 解包/DLL·OCX/散裝.FRM/掃描 | 有 | 有（WinLite 僅偵測） | 做到 |
| 事件簽名 | 真名＋簽名全對宣稱 | 名 99.9%、完整證實 90.96%（含推定 93.80% 分開計） | 接近，未超越 |
| Declare 簽名 | 56/58 宣稱 | 型別證實 46.32%（含轉移推定 99.13% 分開計） | 部分→接近 |
| 專案匯出 IDE 可開 | VB3/VB6 直接開宣稱 | strict 1,170,144/1,170,156，IDE 實開未測 | 部分，未證實 |
| 敘述還原率 | 98.1% 宣稱 | 全語料 94.35%（分母口徑不同；VB2 99.28%/VB3 99.43%） | 差距（不可直接比） |
| VB1 真名 | 識別字 99.5% 宣稱 | 程序名 99.80% | 接近（口徑不同） |

不宣稱超越未實測的競品數字；差距項逐輪攻。

## 第三十一輪（2026-12-30）：原則一樣，各項超越競品

五路研究（`work_v31/a_vb1|b_sig_declare|c_ide_ne|d_form|e_blind/report.md`）
整合為 v31，整合報告 `work_v31/integrate_report.md`。語料擴至
**332 支**（新盲測 21 支），全 332 支 restored
**531,358/562,889＝94.40%**、desync 0；全 311 支
94.47→**94.63%**（+874、逐支無退步）；主 31 支 VB2
**99.75%**/VB3 **99.91%**；
新盲測 v30 本體 89.90%→**90.31%**（desync 0）。

- **VB1/call_indirect**：call_indirect_unresolved **956→102**
  （入口鏈變體 token、模組鏈 w29、鏈首 w15 三根因證實）；
  VB1 分版 80.36% 不變，差距組成定案：缺口 25,306 =
  comment_only 25,055（編譯器標記敘述）+ partial 251，
  可執行寬鬆口徑 99.76%；未改分母灌分。
- **完整簽名/Declare**：簽名證實 90.94→**90.96%**
  （3,846/4,228，推定層分開計）；Declare 型別證實
  43.51% 不變、含轉移推定 98.66→**99.06%** 分開計
  （剩 20→14 支）；Alias 格式未存維持。
- **IDE/WinLite**：匯出擴至 172 支、strict 137 種
  **789,416/789,426**（剩 10 項原版 TabIndex 值保留明列）；
  **IDE 實開未測明標**。WinLite 明文 reloc 表定位、
  token 試解負結果（疑加密），維持僅偵測。
- **表單**：九維度新鏡像 87.79→**88.00%**（保守口徑
  87.79% 並列不擇高）；重疊 2,057、溢出 4.99% 不變；
  z-order 維持推定。
- **盲測**：新 21 支 desync 0、unknown 92→0、family 28→0。

### 競品對照（VB Source Code Recovery 宣稱，未實測；口徑不同明講）

| 項目 | 競品宣稱 | 本工具 v31 | 判定 |
|---|---|---|---|
| 價格/授權 | US$149 起付費 | 免費開源 MIT | 領先 |
| 繁中 GUI＋表單預覽 | 未宣稱 | 有（Win3.1 外觀預覽） | 領先 |
| 量化語料 | 其樣本口徑 | 332 支公開量化、desync 0 | 領先（口徑不同） |
| AI 使用說明/證據分級 | 復原報告 | 有，證實/推定/未解逐項明標 | 領先 |
| UPX/PKLite/Shrinker 解包/DLL·OCX/散裝.FRM/掃描 | 有 | 有（WinLite 僅偵測） | 做到 |
| 事件簽名 | 真名＋簽名全對宣稱 | 名 99.9%、完整證實 90.96%（推定層分開計） | 接近，未超越 |
| Declare 簽名 | 56/58 宣稱 | 型別證實 43.51%（含轉移推定 99.06% 分開計） | 部分→接近 |
| 專案匯出 IDE 可開 | VB3/VB6 直接開宣稱 | strict 789,416/789,426，IDE 實開未測 | 部分，未證實 |
| 敘述還原率 | 98.1% 宣稱 | 全語料 94.40%（分母口徑不同；VB2 99.03%/VB3 99.31%） | 差距（不可直接比） |
| VB1 真名 | 識別字 99.5% 宣稱 | 程序名 99.80% | 接近（口徑不同） |

不宣稱超越未實測的競品數字；差距項逐輪攻。

## 第三十輪（2026-12-30）：各項朝超越競品

五路研究（`work_v30/a_tail|b_sig_declare|c_ide_ne|d_form|e_blind/report.md`）
整合為 v30，整合報告 `work_v30/integrate_report.md`。語料擴至
**311 支**（新盲測 21 支），全 311 支 restored
**502,869/532,310＝94.47%**、desync 0；全 290 支
93.78→**94.43%**（+3,158、逐支無退步）；主 31 支 VB2
**99.68%**/VB3 **99.91%**；新盲測 v29 本體 93.11%→**94.90%**。

- **敘述長尾**：VB3 LOAD_GLOBAL_VARIANT_REF 誤標更正
  （call_arg 760→1）、陣列元素 C 家族、oplen 四處修正，
  269 支單路 +2,177；推定定案明標不計證實。
- **完整簽名/Declare**：簽名證實 90.94% 不變（不灌分），
  事件形狀推定層 +31（含推定層 92.62% 分開計）；Declare
  型別證實 43.51%、含轉移推定 97.5→**98.66%** 分開計
  （皆未完整 37→20 支）；Alias 格式未存再查佐證。
- **IDE/NE packer**：**Shrinker 真樣本 1→3 支**全解包
  （資源尾段佈局修正）；VBX 前綴假影去 8 項；匯出擴至
  151 支、strict 127 種 **655,450/655,459**；WinLite 仍
  僅偵測；**IDE 實開未測明標**。
- **表單**：九維度新鏡像 86.76→**87.79%**（保守口徑
  86.76% 並列不擇高）；TextBox/ComboBox Text 真缺陷
  修正；重疊 2,057、溢出 4.99% 不變；z-order 推定。
- **盲測**：新 21 支 unknown 286→3、family 235→8。

### 競品對照（VB Source Code Recovery 宣稱，未實測；口徑不同明講）

| 項目 | 競品宣稱 | 本工具 v30 | 判定 |
|---|---|---|---|
| 價格/授權 | US$149 起付費 | 免費開源 MIT | 領先 |
| 繁中 GUI＋表單預覽 | 無 | 有，九維度 87.79% | 領先 |
| UPX 自動解包 | 有 | PE/DOS/PKLite/Shrinker 等 | 做到 |
| 事件真名＋簽名全對 | 宣稱全對 | 名 99.9%、簽名證實 90.94% | 接近 |
| 匯出 IDE 直接開 | 宣稱可開 | strict 655,450/655,459、實開未測 | 部分 |
| 敘述發出 98.1% | 宣稱 | 全311 94.47%（VB2 98.91/VB3 99.04、口徑不同） | 差距 |
| Declare 56/58 | 宣稱 | 型別證實 43.51%、含推定 98.66% | 部分→接近 |
| DLL/OCX、散裝 .FRM | 有 | VBX 95/101、OCX 17/17、.FRM 28/28 | 做到 |

## 第二十九輪（2026-12-30）：各項朝超越競品

五路研究（`work_v29/a_tail|b_sig_declare|c_ide_ne|d_form|e_blind/report.md`）
整合為 v29，整合報告 `work_v29/integrate_report.md`。語料擴至
**290 支**（新盲測 21 支），全 290 支 restored
**457,231/487,541＝93.78%**、desync 0；全 269 支
93.73→**93.82%**；主 31 支 VB2 **99.65%**/VB3 **99.73%**；
新盲測 v28 本體 91.20%（desync 2）→**92.78%**（desync 0）。

- **Tier B 長尾**：14 類定案（LODS_OP_GUESS 246→3），269 支
  +430 句（A +385、E token +45）、逐支無退步；exec 對齊
  口徑 98.50%（269 支，439,602/446,287）僅供
  對照，競品 98.1% 分母定義未知，**不宣稱超越**。
- **完整簽名/Declare**：簽名證實 90.94% 不變（不灌分），
  呼叫端標記推定層 +29 分開計；Declare 型別完整證實
  43.4→**43.5%**，含轉移推定 95.2→**97.5%** 分開計
  （外部宣告知識未實測明標）；Alias 格式未存維持。
- **IDE/NE packer**：**Shrinker NE segment 解包完成**
  （真樣本 4 segment 精確消耗，raw DEFLATE 證實）；WinLite
  僅偵測；匯出 MAK 8.3 檔名修正、strict 擴至 109 支
  **435,778/435,789**（剩 11 項原版證據值不改）；
  **IDE 實開未測明標**。
- **表單**：九維度新鏡像 85.78→**86.76%**（保守口徑
  85.78% 並列不擇高）；重疊 2,057、溢出 4.99% 不變
  （設計疊放/裁切主體）；z-order 維持推定。
- **盲測**：新 21 支 desync 2→0、unknown 111→2。

### 競品對照（VB Source Code Recovery 宣稱，未實測；口徑不同明講）

| 項目 | 競品宣稱 | 本工具 v29 | 判定 |
|---|---|---|---|
| 價格/授權 | US$149 起付費 | 免費開源 MIT | 領先 |
| 繁中 GUI＋表單預覽 | 未宣稱 | 有（Win3.1 外觀預覽） | 領先 |
| 量化語料 | 其樣本口徑 | 290 支公開量化、desync 0 | 領先（口徑不同） |
| AI 使用說明/證據分級 | 復原報告 | 有，證實/推定/未解逐項明標 | 領先 |
| UPX/PKLite/Shrinker 解包/DLL·OCX/散裝.FRM/掃描 | 有 | 有（WinLite 僅偵測） | 做到 |
| 事件簽名 | 真名＋簽名全對宣稱 | 名 99.9%、完整證實 90.94%（推定層分開計） | 接近，未超越 |
| Declare 簽名 | 56/58 宣稱 | 型別完整證實 43.5%（含轉移推定 97.5% 分開計） | 部分→接近 |
| 專案匯出 IDE 可開 | VB3/VB6 直接開宣稱 | strict 435,778/435,789，IDE 實開未測 | 部分，未證實 |
| 敘述還原率 | 98.1% 宣稱 | 全語料 93.78%（分母口徑不同） | 差距（不可直接比） |
| VB1 真名 | 識別字 99.5% 宣稱 | 程序名 99.80% | 接近（口徑不同） |

不宣稱超越未實測的競品數字；差距項逐輪攻。

## 第二十八輪（2026-12-30）：原則一樣，朝超越競品

五路研究（`work_v28/a_sig|b_declare|c_ide|d_tail_form|e_blind/report.md`）
整合為 v28，整合報告 `work_v28/integrate_report.md`。語料擴至
**269 支**（新盲測 21 支），全 269 支 restored
**439,172/468,529＝93.73%**、desync 0；全 248 支
93.63→**93.76%**；主 31 支 VB2 **99.65%**/VB3 **99.71%**；
新盲測 v27 本體 93.00%→**93.36%**（desync 0）。

- **完整簽名**：heap 模板參數描述子新證據，證實
  81.08→**90.94%**（3,845/4,228；含推定 91.56% 分開計）。
- **Declare**：寬度唯一解 **99.3%**（無解 0）；型別完整證實層
  43.4% 不變，轉移推定分開計後 **95.2%**（D 標準宣告擴表，
  外部知識未實測明標）；Alias 格式未存維持。
- **IDE/NE packer**：PKLite NE segment 解包完成（3 真樣本
  18 segment 精確消耗）；匯出 cp950 編碼修正、strict
  **278,097/278,098**；**IDE 實開未測明標**。
- **長尾/表單**：Tier B 19 類定案 +541 句；九維度新鏡像
  82.74→**85.78%**（保守口徑 82.74% 並列不擇高）。

### 競品對照（VB Source Code Recovery 宣稱，未實測；口徑不同明講）

| 項目 | 競品宣稱 | 本工具 v28 | 判定 |
|---|---|---|---|
| 價格/授權 | US$149 起付費 | 免費開源 MIT | 領先 |
| 繁中 GUI＋表單預覽 | 未宣稱 | 有（Win3.1 外觀預覽） | 領先 |
| 量化語料 | 其樣本口徑 | 269 支公開量化、desync 0 | 領先（口徑不同） |
| AI 使用說明/證據分級 | 復原報告 | 有，證實/推定/未解逐項明標 | 領先 |
| UPX/PKLite 解包/DLL·OCX/散裝.FRM/掃描 | 有 | 有 | 做到 |
| 事件簽名 | 真名＋簽名全對宣稱 | 名 99.9%、完整證實 90.94%（含推定 91.56%） | 接近，未超越 |
| Declare 簽名 | 56/58 宣稱 | 型別完整證實 43.4%（含轉移推定 95.2% 分開計） | 部分 |
| 專案匯出 IDE 可開 | VB3/VB6 直接開宣稱 | strict 278,097/278,098，IDE 實開未測 | 部分，未證實 |
| 敘述還原率 | 98.1% 宣稱 | 全語料 93.73%（分母口徑不同） | 差距（不可直接比） |
| VB1 真名 | 識別字 99.5% 宣稱 | 程序名 99.80% | 接近（口徑不同） |

不宣稱超越未實測的競品數字；差距項逐輪攻。

## 第二十七輪（2026-12-30）：四項優先＋朝超越競品

五路研究（`work_v27/a_sig|b_declare|c_ide|d_tail_form|e_blind/report.md`）
整合為 v27，整合報告 `work_v27/integrate_report.md`。語料擴至
**248 支**（新盲測 21 支），全 248 支 restored
**411,061/439,011＝93.63%**、desync 0；全 227 支
93.46→**93.72%**；主 31 支 VB2 **99.49%**/VB3 **99.68%**；
新盲測 v26 本體 91.69%→**92.05%**（desync 0）。

- **完整簽名**：證實 81.01→**81.08%**（3,428/4,228），新推定層
  +103（含推定 83.51%，推定準確率約 83% 明標、分開計）。
- **Declare**：寬度唯一解 98.4→**98.6%**；型別完整 38.6→**43.4%**
  （含零引數 71 拆列，舊口徑 577）；轉移推定分開計後
  **69.4%**；Alias 格式未存經逐位元組核算證實，不捏造。
- **IDE 可開證據**：修 7 類匯出格式偏差（Shortcut 文字 token、
  BAS 首行 Attribute、FRX $ 前綴、VBP 欄位等），往返擴大
  67 支、strict 檢查 233,974/233,975；**IDE 實開未測明標**。
- **長尾/表單**：Tier B 16 類定案 +1,084 句；九維度新鏡像
  71.84→**82.74%**（保守口徑維持 71.84%，兩口徑並列不擇高）。

### 競品對照（VB Source Code Recovery 宣稱，未實測；口徑不同明講）

| 項目 | 競品宣稱 | 本工具 v27 | 判定 |
|---|---|---|---|
| 價格/授權 | US$149 起付費 | 免費開源 MIT | 領先 |
| 繁中 GUI＋表單預覽 | 未宣稱 | 有（Win3.1 外觀預覽） | 領先 |
| 量化語料 | 其樣本口徑 | 248 支公開量化、desync 0 | 領先（口徑不同） |
| AI 使用說明/證據分級 | 復原報告 | 有，證實/推定/未解逐項明標 | 領先 |
| UPX 解包/DLL·OCX/散裝.FRM/掃描 | 有 | 有 | 做到 |
| 事件簽名 | 真名＋簽名全對宣稱 | 名 99.9%、完整證實 81.08%（含推定 83.51%） | 接近，未超越 |
| Declare 簽名 | 56/58 宣稱 | 型別完整 43.4%（含轉移推定 69.4%） | 差距 |
| 專案匯出 IDE 可開 | VB3/VB6 直接開宣稱 | 往返/strict 檢查通過，IDE 實開未測 | 部分，未證實 |
| 敘述還原率 | 98.1% 宣稱 | 全語料 93.63%（分母口徑不同） | 差距（不可直接比） |
| VB1 真名 | 識別字 99.5% 宣稱 | 程序名 99.80% | 接近（口徑不同） |

不宣稱超越未實測的競品數字；差距項逐輪攻。

## 第二十六輪（2026-12-30）：繼續提升

五路研究（`work_v26/a_stmt|b_declare|c_form|d_pack|e_blind/report.md`）
整合為 v26，整合報告 `work_v26/integrate_report.md`。語料擴至
**227 支**（新盲測 21 支），全 227 支 restored
**389,440/416,701＝93.46%**、desync 0；全 206 支
92.87→**93.42%**；主 31 支 VB2 **99.34%**/VB3 **99.67%**；
新盲測 v25 本體 93.39%（desync 1）→**94.16%**（desync 0）。

- **敘述長尾**：數學/Long/Currency handler 定案、seg3 描述子
  歸屬，call_unresolved 661→0；完整簽名 80.35→**81.01%**。
- **Declare/VBX**：呼叫點寬度唯一解 **98.4%**、型別完整含
  推定 **38.6%**（轉移推定分開計 45.8%）；VBX EV 未解 43→27。
- **表單**：caption 缺存空字串、Font3D/Flood；九維度保守
  composite **60.45%**（新鏡像分級 71.82%，兩口徑並列）。
- **封裝/匯出**：OPTLOADER NE 真樣本解包 2/2、PKLite/
  Shrinker NE 偵測證實；匯出嚴格檢查 145,925/145,925；
  IDE 實開未測明標。

競品對照與領先項（免費開源 MIT、繁中 GUI＋表單預覽、227 支
量化、AI 使用說明）見整合報告；不宣稱超越未實測競品。

## 第二十五輪（2026-12-30）：提高解讀率

五路研究（`work_v25/a_stmt|b_declare|c_form|d_pack|e_blind/report.md`）
整合為 v25，整合報告 `work_v25/integrate_report.md`。語料擴至
**206 支**（新盲測 21 支），全 206 支 restored
**365,901/394,002＝92.87%**、desync 0；全 185 支
91.50→**92.61%**；主 31 支 VB2 **99.09%**/VB3 **99.66%**；
新盲測 v24 本體 92.53%（desync 1）→**94.96%**（desync 0）。

- **敘述長尾**：CALL_FRAME 模型 bug 修復、多族 dispatch/handler
  定案，family 453→25（main_blind）；完整簽名維持 80.35%
  （普查證據不足不灌分）。
- **Declare/屬性/VBX**：VB2/3 逐引數型別完整（含推定）35.1%、
  嚴格 20.6%；屬性真名率 92.73%、定案率 99.98%；VBX
  Enabled/Visible 未解 79→43。
- **表單**：九維度等權證實 57.74%（92 支同鏡像）、覆蓋
  99.91%；重疊 2,062 分類完、溢出 3.54%；z-order 維持推定。
- **封裝/匯出**：PackWin LZ 證實解包、NE 偵測重寫、UPX
  2.03/1.25 自製封裝解包 33/33；匯出重複屬性 574→0、嚴格
  檢查 141,334/141,334；IDE 實開未測明標。

競品對照與領先項（免費開源 MIT、繁中 GUI＋表單預覽、206 支
量化、AI 使用說明）見整合報告；不宣稱超越未實測競品。

## 第二十四輪（2026-12-29）：繼續提高各項解讀率

五路研究（`work_v24/a_stmt|b_declare|c_form|d_pack|e_blind/report.md`）
整合為 v24，整合報告 `work_v24/integrate_report.md`。語料擴至
**185 支**（新盲測 19 支），全 185 支 restored
**321,179/350,999＝91.50%**、desync 0；全 166 支
89.63→**91.06%**；主 31 支 VB2 **98.64%**/VB3 **99.44%**。

- **敘述長尾**：多族 GUESS/unknown 定案，expr_operand_lost
  −1,032；完整簽名維持 80.3%（證據不足不灌分）。
- **Declare**：VB2/VB3 對應鍵破解，對應 1,494/1,494、核心
  簽名證實 48.1%（v23 計 0）；屬性真名率 92.65%（定案率
  99.40%）；VBX Enabled/Visible 未解 115→79。
- **表單**：字型槽漏讀 293→2；九維度等權證實 55.90%
  （92 支同口徑）、覆蓋 99.91%；z-order 維持推定。
- **封裝/散裝**：DOS packer（LZEXE/EXEPACK/PKLITE）解包
  7/7、UPX 3.91/3.96 48/48、KWAJ/SZDD 解壓、散裝 .FRM
  VB1/VB2/VB3 真檔往返 28/28；NE packer 僅偵測明標。
- **匯出**：往返 46/46＝1.0（雙檢查器）、真名匯出 94.79%；
  IDE 實開未測明標。

競品對照與領先項（免費開源 MIT、繁中 GUI＋表單預覽、185 支
量化、AI 使用說明）見整合報告；不宣稱超越未實測競品。

## 第二十三輪（2026-12-29）：朝超越競品進步（UPX/事件簽名/匯出/Declare/真名）

五路研究（`work_v23/a_upx|b_event|c_export|d_declare|e_vb1_blind/report.md`）
整合為 v23，整合報告 `work_v23/integrate_report.md`。語料擴至
**166 支**（新盲測 19 支），全 166 支 restored
**277,091/309,162＝89.63%**、desync 0；全 147 支 89.53→89.58%；
主 31 支不退步（VB2 97.50%/VB3 98.94%）。

- **UPX 靜態解包**（`--unpack-upx`、`--scan` 自動解包辨識 VB5/VB6）：
  38 真封裝樣本 38/38、與 `upx -d` 逐位元組相同 37/37；
  packer 偵測擴 16 種（僅偵測明標）。
- **事件簽名**：ff 模型更正（事件總數+描述子陣列），事件名證實
  99.9%、簽名 kind 證實 97.9%、完整簽名 80.3%。
- **專案匯出 IDE 化**：FRX 標準序列化、MAK/VBP 引用行、屬性
  真名率 83.50→92.47%、往返一致率 1.0；IDE 實開未測明標。
- **Declare/DLL**：VB1 完整簽名 449/489（91.8%，Alias 36/36）；
  VBX 直餵解碼 95/101、OCX type library 17/17；間接未解 324→165。
- **VB1 真名**程序名 99.80%（48 支）；散裝 .FRM 真檔驗證修好。

競品對照與領先項（免費開源 MIT、繁中 GUI＋表單預覽、166 支
量化、AI 使用說明）見整合報告；不宣稱超越未實測競品。

## 第二十二輪（2026-12-29）：全功能準確度/完整度＋競品功能面

五路研究（`work_v22/a_desync_tierb|b_form|c_blind|d_semantic|e_export/report.md`）
整合為 v22（第二十二輪），整合報告 `work_v22/integrate_report.md`。
語料由 126 支擴至 **147 支**（新增盲測 21 支 VB1/VB2/VB3 各 7，
archive.org 真樣本、NE import 驗版本；樣本只靜態分析、不打包、
不上傳）。輕量包 `vb1-decoder-v22-輕量.zip`、完整包
`vb1-decoder-v22.zip`（含歷輪研究證據）。

### 量化對照（v21 → v22；口徑變化明標）

| 組 | v21 | v22 | desync |
|---|---|---|---|
| 全 126 支 restored | 212,090/235,488＝90.06% | 212,157/237,519＝**89.32%**（分子 +67） | 4→**0** |
| 主 31 支 | 92.79% | 42,068/46,538＝**90.39%** | 0 |
| 主 31 VB2/VB3 | 96.70% / 98.75% | **97.50% / 98.94%** | 0 |
| 主 31 VB1 | 85.43% | 79.33%（epilogue 口徑收緊 −1,206，加回逐位等於 v21） | 0 |
| 新盲測 21 支 | 87.57%（v21 本體） | **51,747/57,236＝90.41%** | 5→**0** |
| 全 147 支 | — | **263,904/294,755＝89.53%** | 0 |

百分比表面下降非退步：VB1 程序尾清理（0x3FD6）改 comment-only
不計 restored（全 126 支 −4,272），且 desync/FOR_LONG operand
修正使分母露出 +2,031；舊口徑換算全 126 支 91.12%（推導，
兩口徑並列不擇高）。Tier B GUESS occ 8,828→4,674；表單重疊
2,090→2,062、文字溢出 3.56%→3.51%、VBX Enabled/Visible 未解
274→112；語意抽查 VB2+VB3 n=210 加權 99.85%（CI 97.4–99.9）。

### 競品功能面（對照 VB Source Code Recovery 宣稱，宣稱未實測）

新增：專案匯出（VB2/VB3 `.MAK`+文字 `.FRM`+`.FRX`+`.BAS`；
VB1 VB6 `.vbp/.frm/.frx/.bas`；CLI `--export-project`，GUI
「匯出專案…」鈕）、散裝二進位 `.FRM` 轉文字（`--frm-to-text`）、
格式掃描（`--scan`，138/138）、復原報告（真值/生成/遺失逐項，
遺失 0）。差距明標：IDE 可開未實測（FRX 原始 payload、無
VBX Reference）、UPX 僅偵測未解包、DLL/OCX 僅辨識不解碼、
VB3 事件簽名未還原、敘述還原率低於競品宣稱 98.1%（分母口徑
不同）。未給 runtime 時匯出/解碼會警告程序未解碼，不靜默成功。

## 第二十＋二十一輪（2026-12-29）：長尾/表單/語意/盲測整合＋126 支語料

四路研究（`work_v20/a_longtail|b_form|c_semantic|d_blind/report.md`）
整合為 v21（第二十一輪），整合報告 `work_v21/integrate_report.md`。
語料由 92 支擴至 **126 支**（新增盲測 34 支：VB1 12/VB2 12/VB3 10，
archive.org 真樣本、NE import 驗版本；樣本只靜態分析、不打包、
不上傳）。輕量包 `vb1-decoder-v21-輕量.zip`（核心+GUI+啟動檔+
說明+LICENSE）、完整包 `vb1-decoder-v21.zip`（含歷輪研究證據）。
LICENSE 原文（MIT，著作權人 game76420）補入兩包與 repo。

### 量化對照（同口徑，v19 → v21）

| 組 | v19 | v21 | desync |
|---|---|---|---|
| 全 92 支 restored | 149,522/169,802＝88.06% | **164,422/180,769＝90.96%** | 30→**4** |
| 主 31 支 | 43,179/46,528＝92.80% | 43,175/46,532＝92.79% | 0→0 |
| 主 31 VB2 | 96.51% | **6,651/6,878＝96.70%** | 0 |
| 主 31 VB3 | 98.85% | 19,632/19,881＝98.75% | 0 |
| 主 31 VB1 | 85.43% | 85.43%（不變） | 0 |
| 新盲測 34 支 | 43,587/52,051＝83.74% | **47,668/54,719＝87.11%** | 13→**0** |
| 全 126 支 | — | **212,090/235,488＝90.06%** | 4 |

分母變大是 operand 長度修正使失步段重新同步、露出原未計敘述
（A 路全 92 支分母 +8,417），非灌水；主 31 支百分比微降是
C 路守衛誠實降級（口徑變嚴），逐支與 C 報告副本驗證吻合。
partial reason：family 7,037→221、unknown 6,263→178（A 路，
全 92 支）；整合後全 126 支 unknown 913、family 759（含盲測
新露出）。

### 攻下（證據）

- A 長尾：operand 長度根因（VB3 索引屬性/間接呼叫、VB2
  TextWidth/TextHeight、陣列元素 operand 等）、dispatch id
  定案（UBound/LCase$/Kill/Name As/ChDrive/Erase/Open Len/
  Mid$ 省略長度）、陣列/desc 尾形、kind 入口收斂、跨版同
  token（handler head 相似才採）。Tier B 推定明標不計 restored。
- B 表單：VB1 剩 3 張零控制項表單破解（結束標記 `FF04<u32>`
  零 mark 形），VB1 循序 225/228→**228/228**；VBX
  Enabled/Visible 未對映 26 類→1 類（TxtWnd 無 VBX 檔）；
  GUI 隱藏祖先子孫真 bug 修復（285 個），重疊對
  3,218→**2,090**（再排除祖孫口徑假象剩 881，互動-互動
  候選 60）；文字溢出換行感知 3.67%→**3.56%**（92 支）。
  九維度全 92 支等權證實/覆蓋 48.60/99.91→**48.61/99.91**。
- C 語意：Single 常數 bits 誤讀修正（fild word 常數表，
  37 句字面值更正）、運算元遺失守衛、Exit 歧義守衛補洞；
  整合時補 DUP_SELECT 豁免（合法 dup 非遺失）。
- D 盲測：新 VBX 屬性文法（ctCHECK/ctTIPS/SpinButton/
  MListBox/BL3DPush 等對齊求解+位元組判讀）、token operand
  override（ARG_FRAME 家族等，身分未定標 GUESS 不計 restored）。
- 第二十一輪追加：字族度量對映擴充（Helv/Chicago/System/
  Wingdings/Impact 窄字族/MS Serif/Tms Rmn/Corsiva 等依解析
  字型名選度量接近字族，替代為推定）；VBX 外觀分支
  （ctCHECK 核取、SpinButton 上下箭頭、MListBox 清單、
  BL3DPush 按鈕、ctTIPS 提示、CGroupBox 群組框等，類別語意
  推定、caption/幾何/顏色為解析值）；疊頁預設頁探索：全語料
  偽 Basic 無 `.Visible` 指派行（屬性名為身分名），無證據
  不猜，維持設計時 Visible=False 全隱藏。
- 全 126 支表單：1,068 表單、23,762 控制項、有幾何 16,739；
  重疊（新口徑）2,938、排除祖孫 1,449；文字溢出換行感知
  312/9,547＝3.27%、單行 1,250/9,547＝13.09%。

### 語意抽查擴大（第二十一輪，seed 20270111）

VB2+VB3 分層配額三倍：**n=210**（VB2 108、VB3 102），
加權可接受 **99.66%**（VB2 100%、VB3 99.55%），未加權
209/210，Wilson 95% CI **97.4–99.9%**。唯一錯誤
`E_EXPR_OPERAND_LOST_RESID1`（Crossword ElseIf Sgn 運算元
遺失，resid=1 守衛漏網，列未解）。對照第二十輪 n=70
98.5%（CI 92.3–100%），母體口徑已變（守衛降級），
不宣稱顯著進步；此為 restored 子集身分名可接受口徑，
不是語意正確率。VB1 n=36 雙軌：舊母體 74.73%、新母體
87.48%（exit 層 0/4 小樣本波動，Return/Exit 已知未解）。

### 測試與仍未解

回歸 test_decoder **252 PASS**、test_samples **215 PASS**、
test_gui（Xvfb）**86 PASS**，0 FAIL。截圖 49–54（VB1/VB2/
FontMonster 修後/偽 Basic/HebrewCalendar VBX/WinCraps
零控制項表單，逐張分開；Xvfb 無視窗管理員標題列不入鏡，
標題程式驗證 v21）。
仍未解：Tier B 推定 2,503 occ（Print Tab/Spc、Currency
方向、dispatch 身分等）；desync 剩 4（全 126 支）；
resid=1 運算元遺失形狀；VB1 Return/Exit 種類；TxtWnd
Enabled/Visible；MMControl/CommonDialog 版本變體衝突
（待版本感知型別表）；z-order 全域序推定；執行期疊頁
預設頁不猜；VB2/VB3 程序/變數真名不在 exe；Windows
真機 GUI 未測（見先看我.txt 驗證步驟）。

## 第十九輪（2026-12-29）：VB1 容器樹破解＋偽 Basic 殘留歸零＋輕量包

三路並行（A 視覺/B 偽 Basic/C 輕量包與文件），整合報告
`work_v19/integrate_report.md`，分路報告 `work_v19/report_a.md`、
`work_v19/report_b.md`、`work_v19/light_package_manifest.md`。
**本輪只做本地交付，未上傳 GitHub／展示頁，待指示再傳。**
新增輕量使用者包 `vb1-decoder-v19-輕量.zip`（約 0.30 MB，
核心+GUI+啟動檔+說明 6 檔）；完整包 `vb1-decoder-v19.zip`
含歷輪研究證據。README 新增「給 AI 的使用說明」節（見「用法」
節之後）。

### A：VB1 容器樹與 VBX Visible/Enabled（92 支、760 表單）

- VB1 表單記錄文法破解：與 VB2/VB3 同構的容器樹序列化
  `FF <mark>+ <len u24> <flag> <payload>`，mark 序列表首子/
  同層/彈出/選單區；連帶修正表單區大小 u32+9（舊 u16 截斷
  使 >64KB 表單大圖片後控制項遺失）與記錄長度 u24。
  29 支 VB1、228 表單循序解析 3,411 筆，225/228 走到結束
  標記；新找到約 +290 個控制項（總數 16,250→16,540）；
  子座標相對父容器 491/493 落在父內。循序未走完者退回舊
  掃描並明標 tree_source，不硬套。
- 量化：非父子重疊對 4,393→3,218（−1,175；VB1 子集約
  533→57）；有父容器 3,008→3,520；staging 隱藏 173→218
  （子控制項正確跟隨表單外父容器，屬正確行為）。
- VBX Visible/Enabled：靜態解析 58 支 VBX 的 MODEL pprops
  （索引＝prop id、負值＝共通屬性碼）定出 20 類別槽位
  （如 SS* Enabled 8/Visible 9、MhCardDeck 6/7），儲存值
  只有 0 從無 255，證實稀疏序列化（0=False、缺席+解析
  成功=預設 True 推定）。Visible=False 隱藏 787→945
  （VBX 1→125）。PictureClip/CSFORM/vsInForm MODEL 無此
  屬性明標；無 MODEL 證據類別（CommonDialog、ClfFld100、
  TxtWnd、CurTimeCtl、StatusBar、MhSpread、MHChart 等）
  維持未解。執行期切換疊放不猜預設頁。
- 文字溢出：第十七輪單行口徑 971/6,394=15.18%→
  971/6,432=15.10%（分子不變，不宣稱改口徑修掉）；
  換行感知口徑 237/6,394=3.71%→236/6,432=3.67%，
  15.2% 主體是量測模型對換行 Label 的高估。GUI 字族改依
  度量接近選族、`_wrap_clip` 改字詞換行。
- z-order：runtime/VBX MODEL 無 ZOrder 設計時屬性（是
  method 非序列化屬性）；同父同層記錄序與父先於子有結構
  證據，全域記錄序維持推定明標。
- 九維度等權證實/覆蓋：全 92 支 48.42/99.91→
  **48.60/99.91**；主 31 支 48.15/100→**48.26/100**；
  主 31 VB1 49.29→49.75。截圖 46（VB1 PrefList 修前）/
  47（修後，控制項 15/21→19/25）、48（輕量包實跑，標題 v19）。

### B：偽 Basic 殘留（主 31 支）

- bare 殘留根因：EXPR_MARK（VB3 0x49CE/VB2 0x4824）handler
  純 NEXT 無事件計數遞減，卻被當敘述邊界誤切運算式；
  移除後 bare_residual_unconsumed 301→0、not_rendered 59→0。
- unknown 108→0：26 個 token 逐 handler 定案（Resume/
  Resume Next、Error$、Mid$ 指派、FCMP_GE/LE、VARIANT_NOT
  等）＋三處 operand 長度 bug；證據不足者（393E/7570）
  只分類 explicit 不計 restored。
- Tier B 升級：InStr（舊 GET_PROP_FIELD_GUESS 三 token）、
  Asc、Timer（舊誤名 RND_FN_GUESS）、Randomize（舊誤名
  DOEVENTS_GUESS）、VARIANT_OP_GUESS 分拆比較/乘法。
- restored 主 31：43,700/47,682=91.65%→
  **43,179/46,528=92.80%**（VB2 6,634/6,874=96.51%、
  VB3 19,653/19,881=98.85%、VB1 85.43% 不變）。
  **分母 −1,154 全數來自 EXPR_MARK 誤切分合併的誠實修正，
  restored 句數淨降 −521，百分比上升不宣稱為純增益**；
  同分母真增益（unknown+Tier B 建模）主 31 +167 句、
  全 92 支 +2,179 句（85.90%→88.06%）。desync 全組不變
  （主 31 為 0、全 92 為 30）。test_samples 十支下限已依
  新分母實測調整並註明口徑（百分比皆上升，非退步）。

### C：輕量包與文件

- 輕量包 6 檔（vb1_decoder.py、vb1_gui.py、啟動GUI.bat、
  先看我.txt、README.md、GUI_README.md），約 0.30 MB，
  約為完整包 1/56；不帶截圖/研究報告/測試/樣本/runtime。
  打包腳本 `work_v19/make_light_package.py` 檢查版號三處
  一致才打包。**LICENSE 缺檔**：公開 repo 宣稱 MIT 但目錄
  無原文，本輪未自行新增，待張書維確認後放入。
- 「給 AI 的使用說明」節併入 README（CLI/GUI 跑法、輸出
  判讀、證據分級、還原率口徑、硬邊界）；GitHub 展示頁/
  Release 稿備於 `work_v19/github_release_draft.md`，
  數字已更新 v19，未上傳待指示。

### 測試與仍未解

回歸 test_decoder/test_samples/test_gui（Xvfb）全 PASS
（數字見整合報告）；decoder/GUI 共用 `_fp_*` 函式逐字一致。
仍未解：3 張 VB1 表單無循序記錄起點（JREABOUT、aboutfrm、
CSChange Form1）；LabStats Spread 子幾何疑似損壞 1 例；
無 MODEL 證據 VBX 類別 Enabled/Visible；執行期切換疊放
預設頁不猜；z-order 全域序推定；換行感知溢出約 3.7%；
全 92 支 unknown 6,263、family 7,037 長尾；print 家族/
OBJECT_ASSIGN/TABLE_DISPATCH 等 Tier B 推定；
VB2/VB3 程序/變數真名不在 exe；Windows 真機 GUI 未測。

## 第十八輪（2026-12-29）：「完全沒變」查證＋防開到舊版

張書維指著第十六輪 FontMonster 截圖 39 說「這個完全沒變」。
查證：v17 zip 全新解壓實跑，MainForm/PrintFrm 截圖與交付
42/43 逐位元組相同（SHA-256 一致），預覽區與截圖 39 有
24.8% 像素不同，預設乾淨模式、預設選 MainForm 皆正確，
zip 內 GUI 與開發目錄一致——第十七輪修正確實在包內。
但交付有三個會讓人開到舊版/看不出差別的缺陷，本輪修：
(1) 視窗標題無版號，開到舊版不自知——標題與狀態列顯示
v18（第十八輪）；(2) 包內有 9 份 vb1_gui.py（8 份舊版在
work_vXX）——v18 包移除巢狀舊程式副本，根目錄只留一份入口；
(3) 無雙擊啟動檔與開啟說明——新增根目錄「啟動GUI.bat」與
「先看我.txt」（解壓到全新資料夾、勿覆蓋舊版、標題驗版號）。
查證報告 `work_v18/verify_report.md`，截圖 44（v18 預設
MainForm，標題含 v18）、45（v18 PrintFrm）。
**本輪只做本地交付，未上傳 GitHub／展示頁，待指示再傳。**

## 第十七輪（2026-12-29）：GUI 表單預覽視覺還原品質

張書維看 FontMonster 截圖回報還原很差。先承認：九維度數字
量的是屬性解析覆蓋，不是畫出來像不像。主因五項全修：
(1) 容器相對座標被當絕對座標（記錄串流是容器樹序列化，
mark1 首子/mark3 同層/02 彈出；FontMonster 556/624 控制項
需偏移）——樹重建 parent/depth、geometry_abs 累加繪製；
(2) 字型像素當 point 傳 tkinter 放大 1.333 倍——改負數像素、
預設 8.25pt 隨縮放、按鈕單行裁切、Label 換行垂直裁切；
(3) 除錯標記混雜——乾淨/除錯雙模式（預設乾淨：Visible=False
與表單外停放不繪、caption 缺失畫空白、去虛線名稱小標）；
(4) 表單 caption fallback 假值 40 例刪除，缺席明標未儲存，
標題不重複名稱；(5) Win3.1 原生外觀（標題置中三角鈕、
白底選單、Frame 黑框、CheckBox 對角 X、捲軸按鈕滑塊）。
量化（全 92 支）：重疊對 13,975→7,023、文字溢出率
32.5%→15.2%（估計）、九維度等權 48.32→48.42 不退步、
主 31 不變。整合報告 `work_v17/integrate_report.md`。
測試 test_decoder 246、test_samples 215、test_gui 86 全 PASS。
截圖 40–43（43 PrintFrm 修後，修前 39）。
**本輪只做本地交付，未上傳 GitHub／展示頁，待指示再傳。**

## 第十六輪（2026-12-29）：範例檔案大幅擴大＋預覽正確率精進

張書維指示「繼續再做一輪，範例檔案多一點」。新增全新盲測
35 支（VB1 12、VB2 10、VB3 13，遊戲+應用+工具混，archive.org
真樣本、NE import 驗證、來源/hash 登記於
`work_v16/blind_vb{1,2,3}/sources.json`），另非全新 9 支分開計；
總語料 92 支。先以第十五輪本體盲測、再修通用缺口；口徑升 v4
（caption-bearing 擴充 Label3D/Mh3dButn/CGroupBox，基線同分母
重跑）。整合報告 `work_v16/integrate_report.md`、量化
`work_v16/stats_v16.json`。樣本只靜態分析不執行、不打包。
**本輪只做本地交付，未上傳 GitHub／展示頁，待指示再傳。**

修前→修後（證實%）：v16 全新 35 支等權 41.26→48.12、座標
79.35→98.43、caption 65.95→74.53、顏色 63.03→78.04；
主 31 支逐維度不變（等權 48.15、座標 99.75、caption 76.47、
顏色 70.86、圖片模式 86.56）；全 92 支等權 43.56→48.32。
偽 Basic restored：全新 35 支 61326/72792＝84.25%、desync
7/5274；主 31 支 91.65%、desync 0 不退步。

攻下：對齊求解型別表（13,680 串流，blocked 1,868→殘餘約
127 種；Menu prop12、TextBox prop37/38、SSPanel prop35/36/37
等全走完證據，負分/單例不採用）；caption 槽擴充
Label3D/Mh3dButn prop11、CGroupBox prop0、MhThreed prop33 等
＋seq-partial 推定採用；Spin/MDIChild geom8 找回、CSFORM
表單級不硬造幾何、Elastic 容器框小標、PictureBox 名稱小標；
VideoSoft blob11 完全吻合才跳過。仍未解：z-order/字族/邊框
推定、VBX Enabled/Visible 無名稱對映、default-name 三義、
表單 caption 缺失、SSRibbon/Label3D pic 長度不一致、
CGroupBox ff00 後幾何、Windows 真機 GUI 未測。
測試：test_decoder ALL PASS、test_samples ALL PASS、
test_gui（Xvfb）86 PASS/0 FAIL。截圖 37–39 新樣本表單預覽。

## 第十五輪（2026-12-29）：GUI 預覽正確率精進（幾何錨定證實/顏色預設證實/caption 循序錨定/字型樣式與 Enabled/Visible/圖片殘餘/新盲測）

研究證據：`work_v15/{caption,color,fontstate,picresid,geom,blind}/report.md`；
整合量化 `work_v15/stats_v15.json`、報告
`work_v15/integrate_report.md`、修後量測 `work_v15/preview_v15.json`
（量測鏡像升 v3：分母/headline 九維度同 v1/v2，分級改讀
幾何錨定證據、caption seq 錨定、顏色預設證實、字型樣式、
Enabled/Visible、選單狀態、DragIcon inset）。
樣本與 runtime 只靜態分析、絕不執行。
**本輪只做本地交付，未上傳 GitHub／展示頁，待指示再傳。**

### 修前修後對照（主 31 支，證實/推定/未解）

| 維度 | 分母 | 第十四輪 | 第十五輪 |
|---|---:|---|---|
| 座標 | 2758 | 0/2758/0 | 2751/7/0（99.75% 證實） |
| 尺寸 | 2758 | 0/2758/0 | 2751/7/0（99.75%） |
| caption | 1653 | 1176/477/0（71.14%） | 1264/389/0（76.47%） |
| 顏色 | 2931 | 1237/1694/0（42.20%） | 2077/854/0（70.86%） |
| 字型 | 1928 | 0/1928/0 | 0/1928/0（樣式解析證實 581，字族替代計推定） |
| 邊框樣式 | 2655 | 0/2655/0 | 0/2655/0（解析使用 577，全推定） |
| z-order | 2758 | 0/2758/0 | 0/2758/0（無顯式 z 欄，維持推定） |
| 圖片模式 | 387 | 335/50/2（86.56%） | 335/52/0（86.56%，覆蓋 100%） |
| 選單呈現 | 667 | 0/667/0 | 0/667/0（Visible/Enabled 已解析，見子指標） |

等權證實 22.21%→48.15%、等權覆蓋 99.94%→100%。
盲測 8 支：座標證實 0→97.03%、caption 84.47%→87.93%、
顏色 27.22%→71.99%、圖片模式 77.68%→78.57%（覆蓋
100%）、等權證實 21.04%→48.06%。
子指標（主 31）：caption 解析 1176/405/72→1264/388/1；
顏色解析 1294/27/1610→2449/16/466（儲存+預設證實分帶）；
字型樣式解析（新）581/0/1347；Visible 解析
0/57/3368→329/2733/363；Enabled 0/667/2758→103/2901/421；
選單 Visible 9/658/0、Enabled 8/659/0（stored 證實+
預設推定）；表單幾何 0/173/0→172/1/0；圖片繪出
385→387/387。runtime caption 主 31 不變（字面 99/119、
全部 1051/1074 證實），盲測全部 157/19/85→181/19/61。

### 攻下什麼（證據）

- **E 幾何錨定證實**：循序文法本含幾何屬性槽（geom8/
  geom16/Line prop3–6），舊掃描 marker 即 prop id；文法
  全走完＋錨定同意＋pid 唯一＋出現一次＋非 ff02 擴充
  才計證實，門檻不放寬。候選次佳邊距逐實例保存
  （主異值邊距中位 7）；真錯誤修正 2 例（GOLF
  MhCardDeck 掃描誤選錨定覆寫、HMETER ff02+geom3 找回
  幾何）。z-order 無顯式欄不晉級；Frame 內 267 例統計
  判別儲存值為表單座標，現畫法不偏移正確。
- **B 顏色預設證實**：三支 runtime 屬性描述子表定位
  （12B 記錄、default 欄以 Enabled=-1 等驗證），
  BackColor 預設 COLOR_WINDOW、Fore/Border
  COLOR_WINDOWTEXT、Fill 0，三版同值；稀疏序列化證明
  缺席＝預設。舊未解析 1610 切分：預設未儲存 1144、
  無顏色屬性 301（分母適用性瑕疵明標）、VBX 預設未知
  165，無「有值被丟棄」者。五類底色預設塗色語意未證
  不套繪、render 計推定；Shape 槽位更正
  2=Back/3=Border/15=Fill；文法殘餘 29→6。
- **A caption 循序錨定**：SSPanel caption 槽=prop15
  （非 prop11）、SSCommand 新版 prop22、vbx-0b 64 全數
  升級證實、假 ff00 空 caption 扣除（主 8/盲 3）、
  非 ASCII caption 回收；default-name 三義不可分維持
  推定精確分帶；SimpleLauncher 選單 ff08 Shortcut 解出。
- **C 字型樣式/Enabled/Visible**：runtime 類別 propmap
  index＝串流 prop id，逐類 Enabled/Visible id 定案
  （stored 證實、缺存預設推定、VBX 未解）；字型 flag
  低 nibble=粗/斜/底線/刪除線定案（LOGFONT 佈局證據），
  高 nibble 保留位元不判讀；選單 Visible=prop02、
  Enabled=prop05，預覽隱藏/灰化反映。
- **D 圖片殘餘**：MhCardDeck 真牌背 148/148（同目錄
  MHCARDS.DLL 靜態提取圖集，缺檔近似明標）；
  DragIcon 未繪 2→0（inset 徽章推定）；WMF 盲測
  partial 清除（SaveDC/RestoreDC、Escape MFCOMMENT、
  Pie）並擴充文字/region/ROP；PictureClip 目前格
  定案為 runtime 屬性維持推定；SSRibbon AutoSize 證實。
- **F 新盲測 9 支**（VB1/VB2/VB3 各 3、148 表單，
  第十四輪本體量測）：覆蓋 98.72%，缺口集中無幾何
  VBX 三類 10 例＋DragIcon 7 張；證實率落差為組成
  效應（VBX 重、表單 Icon fit），標準類別三組一致，
  非過擬合。樣本未打包。

### 測試與仍未解

測試：test_decoder **245 PASS**、test_gui Xvfb **86 PASS**、
test_samples **215 PASS**（VB2 restored 94.45%、VB3
96.62% 不退步）。截圖 `gui_screenshots/34–36`（VB1/VB2/
VB3 表單預覽，選單下拉展開、Visible=False 虛框可見）。
仍未解：z-order 全域序推定、字型字族替代與邊框全
推定、VBX Enabled/Visible 與顏色預設（MhCardDeck 133
為主）、五類底色預設塗色語意、default-name 三義、
runtime 全域物件 G、PictureClip 目前格標註推定、
表單 Icon fit 推定 74 例、新盲測無幾何 VBX 三類與
caption-bearing 集擴充（Label3D 等）、Windows 真機
GUI 未測。
第十五輪打包 `vb1-decoder-v15.zip`（本地，未上傳 GitHub）。

---

## 第十四輪（2026-12-29）：GUI 表單預覽正確率（圖片模式/caption 描述子/外觀循序解析/選單列與 VBX/量化口徑）

研究證據：`work_v14/{picmode,caption,appearance,vbx_menu}/report.md`、
口徑與基線 `work_v14/preview_metric.md`＋`baseline_preview.json`；
整合量化 `work_v14/stats_v14.json`、報告
`work_v14/integrate_report.md`、修後量測 `work_v14/preview_v14.json`。
樣本與 runtime 只靜態分析、絕不執行。
**本輪只做本地交付，未上傳 GitHub／展示頁，待指示再傳。**

### 口徑（先分母、後分級）

E 口徑：主 31 支＋盲測 8 支，每維度先定義適用實例（分母），
再切證實/推定/未解三桶（合計＝分母）；近似（硬編 palette/
字型/邊框、VBX kind、選單狀態推定）永不計證實；掃描式還原
（幾何 marker、表單 head）計推定。第十三輪基線以 v13 本體
釘版量測；本輪繪製分支改動，量測鏡像升 v2（分母/headline
九維度不變，分級定義見 `preview_metric.md` §7）。
覆蓋率＝（證實＋推定）/分母，與證實率分開讀；複合分數僅供
同口徑輪次對照，逐維度數字為準，不宣稱單一「預覽正確率」。

### 修前修後對照（主 31 支，證實/推定/未解）

| 維度 | 分母 | 第十三輪 | 第十四輪 |
|---|---:|---|---|
| 座標 | 2758 | 0/2725/33 | 0/2758/0 |
| 尺寸 | 2758 | 0/2725/33 | 0/2758/0 |
| caption | 1653 | 564/1089/0（34.12% 證實） | 1176/477/0（71.14%） |
| 顏色 | 2931 | 0/2898/33 | 1237/1694/0（42.20%） |
| 字型 | 1928 | 0/1928/0 | 0/1928/0（解析字型使用 581，字族替代計推定） |
| 邊框樣式 | 2655 | 0/2622/33 | 0/2655/0（解析使用 576，全推定） |
| z-order | 2758 | 0/2725/33 | 0/2758/0 |
| 圖片模式 | 387 | 155/230/2（40.05%） | 335/50/2（86.56%） |
| 選單呈現 | 667 | 0/0/667 | 0/667/0（選單列+下拉，狀態推定） |

等權證實 8.24%→22.21%、等權覆蓋 88.17%→99.94%。
盲測 8 支：座標覆蓋 97.61%→99.90%、顏色證實 0→27.22%、
圖片模式證實 35.14%→77.68%（分母 111→112，新辨識 WMF
partial）、選單呈現未解 100%→0。子指標：runtime caption
字面對映 99/119 證實（VB2 37/49、VB3 62/70）、全部
prop_00 1051/1074 證實；顏色解析 1294 證實/27 推定/1610
未解；字型名稱+大小解析證實 581/1928；選單 caption
538 證實/129 推定/0 未解（分隔線 88 計推定）。

### 攻下什麼（證據）

- **A 圖片模式**：Image Stretch 旗標證實（有圖 107/107，
  修前等比 fit 畫錯 9）；表單 Picture 定案不平鋪裁切；
  PictureClip Rows/Cols 7/7 格尺寸互證（目前格推定）；
  MhCardDeck CardBack 序號推定（真牌面在 DLL 未解）；
  WMF 真樣本解碼繪入（partial 明標仍繪）、GIF/JPEG
  合成解碼（非 VB1–3 原生明標）；幾何假候選修正 12 例。
- **B caption 描述子**：id2 heap 三元組
  `[0x40xx][0x8000+idx][0]` 證實鏈，字面對映 VB2
  嚴格 5/49→證實 37/49、VB3 分母修正 113→70 後
  62/70；設計/runtime caption 分欄不覆蓋。
- **C2 外觀循序解析**：屬性串流文法 3547/3576（99.2%）
  走完（基線 1176）；字型結構更正（名稱後無 NUL）；
  顏色（Back 1177 證實+30 推定、Fore 400、Border 24）、
  字型名稱+大小 605、邊框 701（推定）、Label 對齊 496
  證實、TabIndex 2257；Line 零寬高 33 支補繪、
  MhInvisible 虛框明標。預覽依解析屬性繪色/字型/對齊/邊框。
- **D 選單/VBX**：選單 667 項文法全解析（caption
  667/667、階層 pop 演算法、父選單 120/120、Checked
  21、Shortcut 79、分隔線 88、停用推定 8），預覽新增
  選單列+點按下拉；VBX 368 實例 16 類近似繪製
  （364 有幾何，近似明標）；陣列實例視覺 792/792 逐實例。
  SSPanel 底色讀 appearance 與 color03 同義不疊加。

### 測試與仍未解

測試：test_decoder **204 PASS**、test_gui Xvfb **81 PASS**、
test_samples **215 PASS**（VB2 restored 94.45%、VB3
96.62% 不退步）。截圖 `gui_screenshots/31–33`（VB1/VB2/
VB3 表單預覽，選單下拉展開）。
仍未解：幾何/z-order 證實率 0（掃描/記錄序推定）、
caption 解析未解 72（SSPanel 等）、runtime 全域物件
G 未解、顏色未解析 1610（多為預設未儲存）、字型樣式
flag 高位元與字族替代、邊框全推定、Enabled/Visible
多數未指派、選單 Visible 未解、PictureClip 目前格、
MhCardDeck 真牌面、DragIcon 2 未繪、WMF 子集、
Windows 真機 GUI 未測。
第十四輪打包 `vb1-decoder-v14.zip`（本地，未上傳 GitHub）。

---

## 第十三輪（2026-12-29）：bare 根因/盲測覆蓋/表單圖片繪製/Tier B 定案/VB1 口徑收緊

研究證據：`work_v13/{bare,blind,form,tierb,audit}/report.md`；
整合量化 `work_v13/stats_v13.json`、報告
`work_v13/integrate_report.md`。樣本與 runtime 只靜態分析、
絕不執行；第十二輪備份在 `work_v13/backup_v12/`。
**本輪只做本地交付，未上傳 GitHub／展示頁，待指示再傳。**

- **A bare 根因**：1,095 句中 1,089 句是 store handler 被誤名
  LOAD/PUSH（kind0c/0f/0x12），修正後副本 +1,085。
- **B 盲測**：PIM 59.46%→**97.30%**、Bubble 80.32%→**94.45%**、
  Calendar 83.12%→**96.33%**；新盲測 4 支 88.2–91.9%。
  PIM call_unresolved 23→0（seg3 w13 鏈分段）。
- **C 表單圖片**：span **387/387** 解碼繪入預覽（BMP/ICO
  純標準庫）；座標 VB1 889/889、VB2/VB3 100%。
- **D Tier B**：AppActivate/RGB/Dir$/Command$/UCase$ 等定案，
  desc_???? 75→7 行，Select 測試 **769/769**，BOS F2 整合。
- **E 抽查/VB1 口徑**：第十二輪輸出可接受 **95.1%**（n=70）；
  守衛 R1–R9 整合；VB1 註解 2,881 行不計 restored，寬鬆
  100%→**85.43%**（分母不變，legacy 保留），Strict-A
  72.60%、可執行 91.52% 不變。

量化：VB2/VB3 restored 26,045/27,909（93.32%）→
**26,808/27,909（96.06%）**，淨增 +763，分母不變、主語料
失步 0。VB2 6,844→**6,839/7,241（94.45%，E 守衛誠實降級
微降）**；VB3 19,201→**19,969/20,668（96.62%）**。
partial 前列：bare 301、unknown 108、comment_only 101。
測試：test_decoder **165 PASS**、test_samples **215 PASS**、
test_gui Xvfb **67 PASS**。截圖 `gui_screenshots/26–30`。
仍未解：bare 301、caption heap 對映、Picture 平鋪/Stretch、
Exit 歧義、盲測 desync 各 1、Windows 真機 GUI 未測。
第十三輪打包 `vb1-decoder-v13.zip`（本地，未上傳 GitHub）。

---

## 第十二輪（2026-12-29）：盲測覆蓋/Tier B 身分定案/表單記錄鏈/Select-Do 結構化/抽查守衛

研究證據：`work_v12/{blind,tierb_graphics,form_preview,structure,
audit}/report.md`；整合量化 `work_v12/stats_v12.json`、報告
`work_v12/integrate_report.md`。樣本與 runtime 只靜態分析、
絕不執行；第十一輪備份在 `work_v12/backup_v11/`。
**本輪只做本地交付，未上傳 GitHub／展示頁，待指示再傳。**

### 攻下什麼

- **A 盲測非遊戲覆蓋**：PIM 51.35%→**59.46%**、Subliminal
  50.57%→**93.18%**、Bubble Chart 70.13%→**80.32%**、Calendar
  Master 73.98%→**83.12%**（通用規則：Line 無 color、id31 字串
  指派、日期 kind 族中性名、Err、Print dispatch、Mid$ 兩引數；
  Tier B 明標不計 restored）。
- **B Tier B 身分定案（副本 +332）**：NE FARADDR chain 還原
  FAR_STUB 目標，Shell/SendKeys/InputBox/MsgBox/Timer/DoEvents、
  LoadPicture、Val、QBColor、Circle 半徑 Tier A；LODS/DESC
  定案子集。**BOS 不啟用**（+15 但分母 +33 全 bare 碎片）。
- **C 表單記錄鏈根因**：記錄 len u24、flag 0x80 陣列元素、
  選單記錄、VBX `ff<len><類別名>` 四處誤讀修正。視覺座標
  VB2 **878/878=100%**、VB3 **991/991=100%**（具名全有記錄，
  空名槽另計）、VB1 886/889；表單幾何 173/173。外觀近似、
  圖片未繪、outside_form 另標，與座標分開計。
- **D 結構化**：Select 測試 713→**765/769**（Case Range/Is、
  join goto 三型）、Do 區塊 **22**、Exit For/Do 分類、kind46
  註記；剩 4 FPU 範圍與程序尾歧義明標。
- **E 語意抽查（第十一輪輸出）**：VB2+VB3 加權可接受
  **95.2%**（n=70，seed 20270101，配對 seed 亦 95.2%）、VB1
  **80.1%**（n=36）；小樣本點估計、CI 寬，不宣稱顯著進步。
  守衛整合：MARK-only 虛構字面值降 16、bare 未渲染降 21、
  `?` 占位守衛（命中 0）。

### 量化（31 支，第十一→第十二）

VB2/VB3 restored **25,681/27,909（92.02%）→ 26,045/27,909
（93.32%）**，淨增 +364，分母不變、失步全 0。VB2
6,694→**6,844/7,241（94.52%）**；VB3 18,987→**19,201/20,668
（92.90%）**。逐支 19 升 1 降（ICICLE −1 為 E 守衛誠實降級）。
完成度 VB2 96.7–99.7%、VB3 94.7–99.9%。VB1 三口徑不變：
寬鬆 100%、Strict-A 72.60%、可執行 91.52%。partial 前列：
bare_residual_unconsumed 1,095、unknown 186、family 48；
FAR_STUB/LODS/VAL GUESS 事件全消。

### 仍未解 / 部分修

BOS 入口變體、Tier B 殘餘（AppActivate/PACK_RGB/dispatch
長尾）、desc_???? 63 行、PIM call_unresolved、Select 剩 4、
Exit 程序尾歧義、表單圖片繪製/VBX 外觀/caption runtime 對映、
VB1 註解行計 restored、第十二輪語意抽查、GUI Windows 真機未測。

### 回歸與測試

`test_decoder.py` **162 PASS**（新增第十二輪 8 項）；
`test_samples.py` **215 PASS**（下限第十二輪實測）；
`test_gui.py` Xvfb **67 PASS**。截圖 `gui_screenshots/21–25`
（表單預覽三版＋偽 Basic VB2/VB3）。第十二輪打包
`vb1-decoder-v12.zip`（本地交付，未上傳 GitHub）。

---

## 第十一輪（2026-12-29）：長尾第二期/圖形 Print Tier A/間接全命中/bare 誠實降級/表單預覽

研究證據：`work_v11/{longtail,underflow_tierb,indirect_structure,
audit_blind,form_preview}/report.md`；整合量化
`work_v11/stats_v11.json`、報告 `work_v11/integrate_report.md`。
樣本與 runtime 只靜態分析、絕不執行；第十輪備份在
`work_v11/backup_v10/`。**本輪只做本地交付，未上傳 GitHub／展示頁，
待指示再傳。**

### 攻下什麼

- **A 長尾第二期（+1,007 句）**：Tier A 定案 148 token 建模
  （Int/Fix、Open/Close、Precision、field/assign ref、method VT28
  等）；Tier B 192 token 明標 explicit、不計 restored。BOS 入口
  變體 4 token 未啟用（改變分母，模擬約 +15），留待下輪。
- **B underflow/Tier B 升級（+837）**：For/Next Variant 變數還原
  （`INIT_LOCAL_DESC` push）、Select 整數左值 `select_expr` 身分名、
  typed 陣列多 pop 修正；**圖形/Print frame Tier A**（Line/PSet/
  Print 渲染物件方法；組成含 `desc_????` 顏色 276、`frame_words`
  隱含物件 62 句身分名口徑，拆分揭露；**Circle 排除 restored**，
  半徑未建模明標）；`Str$` Tier A。smart/no rollback 不整合（灌水）。
- **C 間接/結構（+208）**：間接呼叫 **44/255→255/255 全命中**
  （id2 byte-packed 奇數 offset 過濾 bug＋w7 放寬，後者推定明標）；
  Select 鏈 43→**93**、結構化測試 444→**713**（多值 Case/前綴
  截斷/dual 推回左值）；LoopCond 定案（Loop While/Until 極性）；
  結構化 If 86.11%→**89.54%**，保留分支 1,052→**769**。
- **D 抽查修法（bare 誠實降級 −1,089）**：bare 殘留未被下一敘述
  消費時回溯降 partial，**降級 1,089 句**（口徑變嚴非退步）；
  字串字面值引數不遺失；VB1 `VARIANT_CMP_NE` 誤名更正（渲染 `=`
  本有 handler 證據）；VB1 Exit 落點證據裁決＋不可區分明標規則。
  語意抽查（第十輪輸出）VB2+VB3 **89.3%**、VB1 **81.1%**；
  第十一輪輸出待下輪同 seed 重跑。
- **E 表單預覽**：GUI 新增表單預覽分頁（Canvas 照 twips 座標畫
  表單/控制項、caption/class 明標推定）；decoder patch 併入共用
  串流解析（report.json 幾何與 GUI 一致，VB1 報告新增 `forms`），
  回歸 ±0。覆蓋：表單幾何 **173/173**；控制項座標 VB1 70.4%
  （扣 Menu/Timer **99.3%**）、VB2 38.0%、VB3 64.1%（分母含無
  記錄控制項，為下限；外觀近似非像素還原）。
- **盲測 4 支重跑**：PIM 49.55%→**51.35%**、Subliminal
  39.77%→**50.57%**、Bubble Chart 67.98%→**70.13%**、Calendar
  Master 68.81%→**73.98%** 且**失步 1→0**（VB3 `0x0CC8`
  DUP_SELECT 未登錄，連帶 `0x0D2F`/`0x440D` 查證；分母
  808→1,007 為正確切分）。

### 量化（31 支，第十→第十一）

VB2/VB3 restored **24,718/27,907（88.57%）→ 25,681/27,909
（92.02%）**，淨增 +963（真增益 +2,052 − bare 誠實降級 1,089；
分母 +2 為 kind46 operand 對齊）。VB2 6,076→**6,694/7,241
（92.45%）**；VB3 18,642→**18,987/20,668（91.87%）**。下降 4 支
（BOGLE/SWATM/BCRYP/CLOCKSOL）全由 bare 降級造成，A/B/C 段逐支
無退步、失步全 0。完成度 VB2 95.4–99.4%、VB3 94.3–99.9%。
VB1 三口徑不變：寬鬆 100%、Strict-A 72.60%、可執行 91.52%。
partial 前列：bare_residual_unconsumed 1,089、FAR_STUB_GUESS 227、
unknown 211（第十輪 2,391）、family 54（第十輪 1,030）。

### 仍未解 / 部分修

BOS 入口變體、Tier B 身分（FAR_STUB/Val/LODS/MsgBox 等）、
`desc_????` 顏色、`frame_words`、Circle 半徑、Select 殘餘、
Do Until 區塊、Exit 身分、VBX/無記錄控制項幾何、盲測非遊戲類
unknown、VB1 註解行計 restored、第十一輪語意抽查、GUI Windows
真機未測。

### 回歸與測試

`test_decoder.py` **154 PASS**（新增第十一輪迴歸 14 項）；
`test_samples.py` **215 PASS**（下限第十一輪實測，bare 降級明標）；
`test_gui.py` Xvfb **65 PASS**。截圖 `gui_screenshots/16–20`
（表單預覽三版＋偽 Basic VB2/VB3）。第十一輪打包
`vb1-decoder-v11.zip`（本地交付，未上傳 GitHub）。

---

## 第十輪（2026-12-29）：長尾 Tier A/結構化第二期/Format$ 定案/間接呼叫真模組鏈

研究證據：`work_v10/indirect/report.md`、`work_v10/structure/report.md`、
`work_v10/longtail/report.md`、`work_v10/format_method/report.md`；
整合量化 `work_v10/stats_v10.json`、報告 `work_v10/integrate_report.md`。
樣本與 runtime 只靜態分析、絕不執行；第九輪備份在 `work_v10/backup_v9/`。
**本輪只做本地交付，未上傳 GitHub／展示頁，待指示再傳。**

### 攻下什麼

- **長尾 Tier A**：VB2 50 種、VB3 51 種 token handler 定案建模
  （IF_FALSE_VARIANT/INT、整數比較/乘除 Mod、Long 運算、字串比較、
  Variant 除/串接、描述子 Variant/String/Single 載入存入、typed
  陣列存入、陣列元素變體、PUSH_DOUBLE inline、Rnd、coerce 寬度、
  Declare frame VB2 整族、索引屬性變體、On Error/Break/arg frame）。
  三個 operand 長度 bug 修正：VB3 `0D57` Select 字串 dispatch 應 4、
  `1DA2/1F41` BRANCH_ABS 應 2；VB2 `1A64` For Setup Int 6→4。
- **誤名修正**：VB3 `1E08` 是 Next Variant（原 SELECT_CASE，140 次
  誤呈）、VB2 `332E/3331` 是 Variant ElseIf/If（原 CASE_BRANCH）、
  VB3 `0D4D` 是 Select 雙目標 dispatch（原誤渲染無條件 GoTo 丟真目標）、
  `0DA1` 等是 End Select 清理（原 STACK_CLEANUP2 pop2 誤彈）。
- **結構化第二期**（呈現層，不灌 restored）：Select Case 鏈
  **43 鏈、444 測試**結構化（真運算式沿 dup 傳遞，缺失時
  `select_expr` 明標；Case 多值合併、Case Else 41 鏈）；
  For 配對 **494**（第九輪 140，含 Variant/Long/Step 顯式）；
  While/DoWhile **25/25** 配對；Loop 尾條件 kind46/48/4c 明標推定
  （While/Until 未定案）；Exit kind 0x3c 明標推定。結構化 If
  3,081/3,578（86.11%，第九輪 82.16%）；保留分支 1,799→1,052。
- **Format$ 定案**：使用者 Format$ 不是 dispatch stub，而是多指令
  handler（VB2 `6A1C`、VB3 `7766`）尾呼叫 dispatch id50；擴充語料
  28 支 83 次、格式字串證據（`hh:mm:ss` 等）。渲染
  `Format$(value, format)` Tier A。
- **間接呼叫**：真模組描述子鏈（seg3 offset72、w15/w13 累計對應
  code seg，含跨 seg 模組）+ 泛化 id2 模板 `[md][size][0][30]`，
  命中 **39→44/255**（KINGCORN 24/24 全命中）；211 次所屬模組無
  模板，heap 填入機制未定位，明標未解不猜。
- **method 推定名擴充**（Tier B 註解）：id3=RemoveItem、id12=Clear
  強推定（與 AddItem 同物件三件組）；真名仍無 runtime 名表，不證實。
- **語意抽查**（第九輪輸出，seed 20261230，同分層方法）：
  VB2+VB3 加權可接受 **88.9%**（85.6%）、VB1 78.4%（75.6%）；
  小樣本、收集池子集限制明標，不宣稱顯著進步。

### 量化（31 支，第九→第十）

VB2/VB3 restored **23,127/27,750（83.34%）→ 24,718/27,907
（88.57%）**，淨增 +1,591 句。分母 +157：operand 長度修正使
BOS/標籤不再被吞、敘述切分更正確（口徑變化明標，逐支見整合報告）。
VB2 5,463→**6,076/7,241（83.91%）**（第九輪 76.95%）；
VB3 17,664→**18,642/20,666（90.21%）**（第九輪 85.54%）。
20 支逐支 restored 全上升、失步全 0。完成度 VB2 90.4–98.5%、
VB3 90.9–99.8%。VB1 三口徑不變：寬鬆 100%、Strict-A 72.60%、
可執行 91.52%。

### 仍未解 / 部分修

間接呼叫 211 次（無模板模組 heap 填入未定位）、Select 非嚴格鏈
（325 測試保留，含 partial/左值不一致）、LoopCond kind 命名、
method 真名、Tier B 身分（Print/MsgBox/Int/圖形/Str$，待裁決是否
升級）、VB2 family/VB3 unknown 殘餘長尾（多為 kind 入口變體，
建議整族歸納）、underflow 連鎖殘餘、GUI Windows 真機未測。

### 回歸與測試

`test_decoder.py` 新增第十輪迴歸（Format$/PUSH_DOUBLE/Select/For
Variant/operand override）ALL PASS；`test_samples.py` 下限更新
第十輪實測；`test_gui.py` 邏輯 PASS（UI 無顯示環境 SKIP）。
第十輪打包 `vb1-decoder-v10.zip`（本地交付，未上傳 GitHub）。

---

## 第九輪（2026-12-28）：method/間接呼叫/結構化/VB1 Strict-A

研究證據：`work_v9/methods/report.md`、`work_v9/structure/report.md`、
`work_v9/vb1tighten/report.md`；整合量化 `work_v9/stats_v9.json`、
報告 `work_v9/integrate_report.md`。樣本與 runtime 只靜態分析、
絕不執行；第八輪備份在 `work_v9/backup_v8/`。

### 攻下什麼

- **Tier A**：dispatch 字串族定案（id19=`Left$`、id24=`Right$`、
  id38=`String$(n,string)`，連同 Space$/String$(n,code)/LTrim$/
  RTrim$/Len）；Variant Or/Xor/Eqv/Imp 與比較族入 binop，VB3
  `4468`/VB2 `42C6` 更正為 Variant `=`（舊 CBool 渲染錯誤）；
  Declare frame 整族 identity + `6819` ADJ_SP；method 引數模型
  （width 追蹤、引數區/省略槽/return 槽、`CALL_FRAME` 不 pop
  method、`4875/4A23` vtable30）；間接呼叫 RCDATA id2 模板命中
  **39/255** 渲染真名計 restored，未命中 `indirect_<seg>_<slot>`
  身分渲染不計 restored；索引屬性彈 index/obj；呼叫引數依 nargs
  自堆疊頂收集；Select dispatch 雙目標分支。
- **Tier B 明標不計 restored**：method 推定名只作註解、Str$、
  圖形 frame 中性狀態機渲染（Line/PSet 語意未定案）。
- **結構化第一期**：`_vb23_pseudo_proc` 內 hammock If/Else/ElseIf
  + Label 保留 + For Integer 配對縮排；stats 新增
  `structured_if/retained_branch/label_defs/for_paired` 等。
  restored 計數不因結構化灌水。Else/End If marker 口徑改變，
  marker 類數字不可與第八輪直接比較。Select/Do/While/For 註解
  外殼為第二期，未轉換者保留 GoTo+Label 並標原因。
- **VB1 修正**：LOF_FN 渲染、Const 字串補引號、End Select 誤置
  改 Select dispatch 清理註解。

### VB1 三口徑（重要：口徑變嚴非退步）

VB1 保留寬鬆口徑欄位供迴歸連續性，新增 Strict-A 同分母與
Strict-A 可執行分母，進 stats/report/GUI。11 支合計：寬鬆
**19,773/19,773（100%）**；Strict-A 同分母
**14,356/19,773（72.60%）**；可執行分母
**14,356/15,686（91.52%）**。Strict-A 低於 100% 是因為註解行、
Return/Exit 歧義、明標推測與 placeholder 不再全計 restored，
或自可執行分母排除，**不是解碼退步**。研究基線 Strict-A
14,371/19,773（72.68%）；第九輪少 15 句來自 End Select 誤置
修正，屬誠實口徑。身分名敘述 928 句只追蹤、不降級。

### 量化（31 支，第八→第九）

VB2/VB3 20 支 restored **22,803/27,750（82.17%）→
23,127/27,750（83.34%）**，淨增 +324；VB2 5,397→5,463
（76.95%），VB3 17,406→17,664（85.54%）。失步全 0。
逐支 18 支上升或持平；FS.EXE -4、CARDWAR2.EXE -2 為堆疊
模型修正後暴露未知 token/underflow 的誠實降級（完成度 FS
維持 91.3%、CARDWAR2 95.8%→95.7%），量化見整合報告。
結構化 If **2,745/3,341 part（82.16%）**（VB2 69.38%、
VB3 86.43%），保留分支 1,799、Label 722、For 配對 140。
partial 主因仍為 VB3 unknown 與 VB2 family 長尾；圖形/Str$
以 Tier B 明標 partial，間接未命中 216。

### 仍未解 / 部分修

Select 真運算式與 Case 值、For 變數/界限、Do/While、Variant
For、bare_expr 延續/遺失區分、ACCORD 一處 Left$ underflow、
Format$ id50（無樣本 token 只登記）、method 真名/Str$/圖形
語意 Tier B、VB2 family 與 VB3 unknown 長尾。`select_expr`
身分名與 bare_expr 殘留只註記不標 partial，決策與取捨見
整合報告。

### 回歸與測試

`test_decoder.py` 新增第九輪迴歸 ALL PASS；`test_samples.py`
215 PASS（完成度/restored 下限更新第九輪實測，VB1 新增
Strict-A 雙下限）；`test_gui.py` 39 PASS / 0 FAIL（UI 無顯示
環境 SKIP）。第九輪打包 `vb1-decoder-v9.zip` 並同步 GitHub
repo 與展示頁（下載 bytes/SHA-256 見展示頁與 repo README）。

---

## 第八輪（2026-12-28）：偽 Basic 還原率深挖

研究證據：`work_v8/partial/report.md`（partial 根因分類）、
`work_v8/handlers/report.md`（handler/dispatch id 定案）、
`work_v8/structure/report.md`（結構量化/VB1 稽核/人工抽查）。
樣本與 runtime 只靜態分析、絕不執行；第七輪備份在
`work_v8/backup_v7/`。

### partial 根因盤點（20 支，第七輪基線）

20 支（16+盲測 GOLF/CARDWAR2/CLOCKSOL/TTT）敘述 27,750、
restored 20,484、partial 7,266。含根因敘述前列：unknown
4,261（58.6%，VB3 主因）、family 1,701（VB2 主因，佔其
partial 82.4%）、explicit 合計 1,833、underflow 536、
間接呼叫未對應 253。另誠實盤點「計 restored 但語意缺漏」：
variant_op placeholder 221 敘述、method 引數未知 189、
For/Select 註解 473、If…GoTo 結構未還原 2,766。

### 攻下什麼（Tier A，handler 證實）

- **runtime dispatch id 系統**（新發現）：handler call dispatch
  helper 後描述子 byte `b` 決定函數 id=b+1，VB2/VB3 共用 id
  表。證實 id32=字串串接 `&`、id6=`Chr$`、id10=`Mid$`。
- **Variant 運算子表定案**：VB3 `40DF`=`+`、`416A`=`-`、
  `4160`=`*`；VB2 `3F56`=`+`、`3FD0`=`-`（舊名
  VARIANT_TYPE_CHECK 為誤名）。placeholder 消除。
- **真 bug 修正**：VB3 BOOL_CMP `448C` 應為 `<=`（舊渲染
  `>` 錯）；SET_PROP operand 屬性 id 被丟棄（賦值呈一般
  賦值）已修 `obj.prop_xx = val`；FOR_NEXT_STORE 渲染假
  目標 `@0x4775` 改真目標 ops[1]；Select Case 呈運算式。
- **參照載入族**：VB3 `4CA8` LOAD_PROP_REF（571 次，盲測
  partial 主因）、`4EB0` 索引屬性、`4A7F/3200/2CC4/2CF0/
  31C2`、VB2 `2A87/2A81` 全域載入、`321B/3164`。
- **For Integer**：VB3 `1A7E` For 設定 pop3 渲染
  `For var = start To limit`、`1C8A` Next。
- **Single 常數/運算/比較**：`37D8`=10、`379A`=2、
  fmulp/fdivrp、Single `>`/`<`（jcc 證實）；VB2 fld1、
  faddp、NOT、整數 `>=`、陣列載入變體、dup 分支、堆疊清理。
- Tier B（堆疊證實、身分推定：Declare frame 族、圖形
  frame、Print、Str$/Space$/Left$/Len 等）**不計 restored**，
  避免推定灌水；清單見 handlers 報告。

口徑變化一處：新 LOAD/STORE 標籤入描述子分母（Accordion
250→380，身分對應全滿），完成度其餘口徑同第七輪。

### 量化（restored 第七→第八輪）

已知 16 支：VB2 4,917/6,949（70.8%）→ **5,278/6,949
（75.9%）**；VB3 14,799/19,051（77.7%）→ **16,103/19,051
（84.5%）**。含盲測 20 支：VB2 5,035/7,099→5,397/7,099
（76.0%）、VB3 15,449/20,651→17,406/20,651（84.3%）。
完成度 VB2 90.1–98.0%、VB3 86.9–99.5%（逐支見
`work_v8/stats_v8.json`）；盲測 CLOCKSOL 87.8%→99.1%、
CARDWAR2 88.2%→95.8%、TTT 91.1%→95.4%、GOLF 96.5%→96.6%。
失步全 0。VB1 11 支全 100.0% 不退步（19,773/19,773
restored，partial 0；但結構稽核指出註解行/推測/placeholder
仍計 restored，口徑寬鬆，見 structure 報告 §2）。

人工抽查（分層隨機 seed 20261228，第七輪基線）：VB2/VB3
restored 70 句正確 0、身分名可接受 30、錯誤 40，加權
可接受 41.2%；VB1 36 句加權可接受 67.9%。第八輪修掉其中
SET_PROP/BOOL_CMP/variant_op 類錯誤，抽查未重跑，不宣稱
新正確率。

### 仍未解

method 引數個數與 vtable 方法名、間接呼叫靜態目標、
Declare frame/圖形 frame 整族建模、runtime id19/24/38/50
與轉換族對應、Variant Or/Xor/Eqv/Imp 入口、VB2 family
長尾（284 相異）、結構化 If/Case/Do 還原（現 If…GoTo
2,766 敘述）、VB1 restored 口徑收緊。

### 回歸與測試

`test_decoder.py` 新增第八輪迴歸全 PASS；`test_samples.py`
下限更新第八輪實測並登記 CLOCKSOL；`test_gui.py` 全 PASS。
GUI 截圖 `gui_screenshots/10_gui_vb3_v8.png`（偽 Basic 分頁）、
`11_gui_vb2_v8.png`。

---

## 第七輪（2026-12-28）：描述子身分/真呼叫/事件命名/偽 Basic 角色修正

研究證據：`work_v7/descriptor/report.md`（seg3/operand/表單/事件）、
`work_v7/calls/report.md`（真呼叫/Declare）、
`work_v7/pseudo/report.md`（偽 Basic 角色/堆疊）、
`work_v7/blind/report.md`（新樣本盲測）。樣本與 runtime 只靜態
分析、絕不執行；第六輪備份在 `work_v7/backup_v6/`。

### 口徑修正（重要：第七輪完成度不可與第六輪直接比大小）

完成度七元件權重不變（程序切分 .15／token 對齊 .20／語意命名
.15／型別 BOS .10／描述子對應 .15／呼叫 Declare .10／偽 Basic
.15），但兩個元件的**定義**依 handler 證據修正：

1. **描述子/符號對應**：第六輪計「operand 對到變數真名」恆 0。
   第七輪計**身分對應**（operand 分類到穩定身分：heap offset
   `(segment, offset)`、屬性 ID `0xC000+n`、控制項索引
   `0x8000+index`、小方法 ID），合計 34,958/35,093 = 99.62%；
   **真名對應另報** 163/35,093 = 0.46%（僅 VB2 控制項索引且
   模組↔表單經事件投票證實者）。身分名（`var_seg4_00a0`、
   `prop_08`）不是原變數名，變數名本體仍不在 exe 內。
2. **呼叫/Declare**：第六輪 VB3 分母 10,161 是**誤分類**——
   CALL_DESC4 家族 `{00CC,006A,0609,050F,0481,024A,0425,007E}`
   經 handler 反組譯證實是**陣列元素存取**（operand=[維度,
   描述子]），不是程序呼叫。第七輪分母改真呼叫家族
   VB2 `{55F6,55F9,55C0}`、VB3 `{62DD,62E0,62A7}`，分子計
   直呼叫描述子對應（程序+外部 Declare），間接呼叫（operand
   為模組資料區 slot、執行期填入）計未對應：
   VB2 442/568 = 77.8%（數字同第六輪、意義不同：126 全是間接）、
   VB3 1,082/1,211 = 89.3%（直 919 程序+163 外部+0 其他；
   取代第六輪 0/10,161）。陣列存取另計（VB3 合計 10,203 次
   含 00E0），不混入呼叫。
3. **偽 Basic 分母**：VB3 真呼叫 token 第六輪誤標
   `STMT_MARK_DESC`，僅含該 token 的敘述被排除在分母外；
   第七輪改標 CALL_PROC 後計入，VB3 敘述分母
   18,277 → 19,051（更嚴格），restored
   3,079 → 14,799（77.68%）。VB2 分母不變 6,949，
   restored 1,463 → 4,917（70.76%）。

因此第七輪完成度跳升主要來自口徑修正（描述子身分、呼叫分母）
與偽 Basic 角色修正，不代表原名還原率跳升：**程序名/變數名
直接還原仍 0%**。

### 16 支樣本：第六輪 → 第七輪逐支對照

| 樣本 | 版 | 第六輪 | 第七輪 | 程序 | token | 精確語意 | 家族 | 描述子身分（真名） | 真呼叫對應 | 偽 Basic |
|---|---|---:|---:|---|---:|---:|---:|---|---|---|
| Hangem | VB2 | 70.7% | **97.1%** | 28/28 | 5,947 | 95.3% | 251 | 884/884（真名 0） | 0/0 | 968/1,176 |
| Ball Climber | VB2 | 72.5% | **92.0%** | 10/10 | 1,532 | 85.5% | 178 | 269/269（真名 0） | 10/10 | 104/210 |
| Four Seasons | VB2 | 71.2% | **90.4%** | 84/84 | 7,334 | 91.2% | 533 | 1,980/2,061（真名 0） | 130/197 | 766/1,188 |
| Double Match | VB2 | 72.5% | **91.6%** | 89/89 | 5,451 | 87.7% | 627 | 1,355/1,390（真名 14） | 129/144 | 498/910 |
| Neural Ned | VB2 | 69.9% | **94.7%** | 73/73 | 9,503 | 96.0% | 355 | 2,949/2,959（真名 39） | 46/60 | 1,326/1,640 |
| Zanti! | VB2 | 73.4% | **95.3%** | 38/38 | 3,822 | 92.5% | 276 | 1,174/1,174（真名 103） | 23/23 | 412/570 |
| King's Corners | VB2 | 72.1% | **93.5%** | 61/61 | 5,297 | 93.2% | 344 | 1,377/1,386（真名 7） | 86/110 | 722/985 |
| Icicle Solitaire | VB2 | 69.8% | **89.2%** | 27/27 | 1,815 | 88.1% | 212 | 406/406（真名 0） | 18/24 | 121/270 |
| Cyberspace Crossword | VB3 | 60.6% | **95.8%** | 141/141 | 60,353 | 95.4% | 0 | 8,142/8,142（真名 0） | 184/189 | 7,170/9,125 |
| Bogle | VB3 | 60.4% | **90.4%** | 62/62 | 12,812 | 94.1% | 0 | 2,600/2,600（真名 0） | 18/18 | 441/1,025 |
| Noisy Video Poker | VB3 | 61.0% | **88.3%** | 63/63 | 7,801 | 92.3% | 0 | 1,242/1,242（真名 0） | 121/190 | 563/1,043 |
| Game of the Amazons | VB3 | 59.8% | **90.9%** | 32/32 | 4,402 | 84.4% | 0 | 809/809（真名 0） | 33/33 | 375/681 |
| Accordion Solitaire | VB3 | 59.9% | **82.0%** | 29/29 | 1,736 | 82.0% | 0 | 250/250（真名 0） | 31/60 | 78/257 |
| SWATM | VB3 | 63.8% | **93.3%** | 68/68 | 10,544 | 96.0% | 0 | 2,930/2,930（真名 0） | 81/107 | 1,085/1,443 |
| WinTriv | VB3 | 72.9% | **96.3%** | 27/27 | 1,240 | 95.8% | 0 | 398/398（真名 0） | 9/9 | 182/228 |
| BCRYP | VB3 | 64.6% | **98.9%** | 242/242 | 30,967 | 99.2% | 0 | 8,193/8,193（真名 0） | 605/605 | 4,905/5,249 |

合計：VB2 程序 410/410、token 40,701、精確語意 92.50%、含家族
99.32%、描述子身分 10,394/10,529、真名 163、真呼叫 442/568、
偽 Basic 4,917/6,949、失步 0；VB3 程序 664/664、token 129,855、
精確語意 95.49%、描述子身分 24,564/24,564、真名 0、
真呼叫 1,082/1,211、偽 Basic 14,799/19,051、失步 0。
事件參照 382 筆（占程序 382/1,074），其中 209 筆組出
「控制項真名_事件推定名」（VB2 79、VB3 130），其餘推定序號明標。
表單 88：caption 85/88、幾何 78/88、控制項記錄 854/1,522
（count 含陣列元素/選單/VBX；記錄中 caption 367、幾何 618、
font 385）。Declare 池函式 VB2 27、VB3 37，與 seg3 外部描述子
逐支相等；池記錄 link 非零 17 筆全數等於外部描述子 w23
（其中函式 12 筆可對名，DLL 記錄 5 筆）。

### 攻下什麼（證據）

- **seg3 佈局定案**：8B header + 64B 模組描述子 + 56B 程序表，
  NE 重定位 offset = 程序表首筆+38（16/16）；修正第六輪 VB3
  記錄起點晚 36B。模組↔表單改事件參照投票（證實），無票模組
  標全域/BAS 推定。
- **operand 分類**：heap offset 27,367、prop_id 6,990、
  control_index 543（僅 VB2）、method_id 58、special 135；
  handler 定址證據見 descriptor 報告 §2.1。
- **事件/表單**：控制項記錄鏈與 `ff<event> <desc+1>` 事件參照
  格式定案；表單 caption/幾何、控制項 caption/幾何/font 抽出。
- **真呼叫/Declare**：直/間接 handler 同構證據；Declare 池
  `[len][name][link u16][00]` 格式定案（哨兵 link 0x48 不再
  併入名尾，如 FillRect）；外部描述子判準與數量逐支相等。
- **偽 Basic 角色修正**：陣列 load/store 方向（00CC store）、
  屬性 get/set/resolve 方向（kind 0x11/0x12，第六輪 VB3
  STORE_DESC_B 賦值方向反）、字串存入、VB2 比較方向
  （CMP_LE/GE 舊標籤實為 GT/LT）、PUSH_0B/0C/-1B、
  CALL 不彈 nargs（引數框 arg 參照）、跨 BOS 持久堆疊+
  partial 回滾（resync）、Variant/Select/For/Dim/method
  保守角色、Else/End If 標記。階段 4 家族/未知推定分類
  （原型 81/84%）**不計 restored**，避免推定灌水；runtime
  函數身分未定案者維持 partial。

### 新樣本盲測

VB2 GOLF.EXE（slgolf10）96.5%、VB3 BENWARE CARDWAR2 88.2% /
CLOCKSOL 87.8% / TTT 91.1%，程序切分與失步皆 100%/0；
VB3 盲測偽 Basic 較低（未知 token 較多）。來源/hash/排除候選
見 `work_v7/blind/report.md`；樣本 exe 不打包、不上傳。

### 誠實邊界 / 仍未解

- 程序名/變數名本體不在 exe（直接還原 0%）；事件名
  （Click/Timer 等）為推定，參照到哪個程序才是證實；
  選單控制項名、表單本體事件（Load/Resize 等）參照未解。
- 屬性 ID（0xC000+n）→屬性名、小方法 ID→方法名未定案；
  heap 物件 offset→控制項真名（VB3 主要路徑）未對應，
  故 VB3 真名率 0。
- 間接呼叫 slot→描述子對應表未找到（255 次）；Declare
  逐參數型別/Alias、描述子→函式名（link=0 者）未驗證。
- 偽 Basic restored 為堆疊平衡+handler 角色口徑：Variant
  運算子（`variant_op` placeholder）、method 引數、For 標頭
  細節仍有推定/缺漏明標；家族/未知 token 與 runtime 函數
  身分未逐一定案。完成度是公式口徑，不宣稱逐字原始碼還原。

### 回歸與測試

- VB1 11 樣本全 100.0%，`work_audit/run11.py` 輸出與
  `after11_rattler.json` 逐項相同。
- `test_decoder.py` 新增第七輪迴歸（陣列非呼叫、屬性方向、
  比較方向、事件命名、Declare 池、表單 caption/幾何）全 PASS；
  `test_samples.py` 登記 VB1 11 + VB2/VB3 16 + 盲測 3 + 非 VB 4，
  下限更新第七輪實測；`test_gui.py` 邏輯+Xvfb UI 全 PASS。
- GUI 新增「表單/Declare」分頁（caption/幾何/控制項記錄/事件
  參照/Declare 清單/呼叫摘要），總覽顯示身分/真名與真呼叫，
  程序樹顯示事件名；截圖 `gui_screenshots/08_gui_vb2_v7.png`、
  `09_gui_vb3_v7.png`。

---

## 第六輪（2026-12-28）：整合 VB2/VB3 支援

研究證據：`work_v6/architecture.md`（架構/擴充點）、
`work_v6/vb2_format.md`、`work_v6/vb3_format.md`（容器/描述子/
p-code 格式與原型）、`work_v6/blind/report.md`（16 支真樣本盲測）。
樣本與 runtime 只靜態分析、絕不執行；版本一律 NE import 實測。

### 支援版本

| 版本 | NE import | runtime | 容器 | 語意表 | 樣本實測 |
|---|---|---|---|---|---|
| VB1 | VBRUN100 | vbrun100.dll | 模組在 RCDATA、程序表頭鏈、符號池 | 517 條精確 | 11 支完成度全 100.0% |
| VB2 | VBRUN200 | vbrun200.dll | seg3 描述子 + seg4 起 code segment；表單 RCDATA `FF CC 2B 00` id3 起成對 | 139 條精確 + 家族分類 | 8 支 69.8–73.4% |
| VB3 | VBRUN300 | vbrun300.dll | 同 VB2 骨架；表單 RCDATA `FF CC 2C 00` id4 起成對（id 跳過 3、id0 幻影項） | 136 條精確（原型 127 + BOS/ENDPROC 定案） | 8 支 59.8–72.9% |

版本偵測前移：先由 NE import 判定版本，再自動找 exe 同目錄對應
runtime 並驗證其常駐名配對（配錯版不使用、報告明示；VB2/VB3 無
runtime 時 token 層未解碼、完成度歸零，不冒充）。CLI 新增
`--vb-version auto/1/2/3`（預設 auto）；`--module` 對 VB2/VB3 為
segment 編號。報告新增 `vb_version`/`supported`/`runtime_warning`
等鍵，`is_vb1` 保留相容。非 VBRUN100/200/300 短路回傳完成度 0。

### 16 支樣本：盲測 0% → 第六輪完成度

盲測為整合前現版解碼器（正確拒絕、模組辨識 0、完成度全 0.0%）。
完成度七元件權重同 VB1（程序切分 .15／token 對齊 .20／語意命名
.15／型別 BOS .10／描述子對應 .15／呼叫 Declare .10／偽 Basic
.15），分母定義見下節；精確/家族語意分開統計。

| 樣本 | 版 | 盲測 | 第六輪 | 程序 | token | 精確語意 | 家族 | 描述子對應 | 呼叫對應 | 偽 Basic |
|---|---|---:|---:|---|---:|---:|---:|---|---|---|
| Hangem | VB2 | 0.0% | **70.7%** | 28/28 | 5,947 | 95.3% | 251 | 0/884 | 0/0 | 77/1,176 |
| Ball Climber | VB2 | 0.0% | **72.5%** | 10/10 | 1,532 | 85.5% | 178 | 0/269 | 10/10 | 41/210 |
| Four Seasons | VB2 | 0.0% | **71.2%** | 84/84 | 7,334 | 91.2% | 533 | 0/2,061 | 130/197 | 390/1,188 |
| Double Match | VB2 | 0.0% | **72.5%** | 89/89 | 5,451 | 87.7% | 627 | 0/1,390 | 129/144 | 225/910 |
| Neural Ned | VB2 | 0.0% | **69.9%** | 73/73 | 9,503 | 96.0% | 355 | 0/2,959 | 46/60 | 245/1,640 |
| Zanti! | VB2 | 0.0% | **73.4%** | 38/38 | 3,822 | 92.5% | 276 | 0/1,174 | 23/23 | 149/570 |
| King's Corners | VB2 | 0.0% | **72.1%** | 61/61 | 5,297 | 93.2% | 344 | 0/1,386 | 86/110 | 294/985 |
| Icicle Solitaire | VB2 | 0.0% | **69.8%** | 27/27 | 1,815 | 88.1% | 212 | 0/406 | 18/24 | 42/270 |
| Cyberspace Crossword | VB3 | 0.0% | **60.6%** | 141/141 | 60,353 | 95.4% | 0 | 0/8,142 | 0/7,725 | 761/9,048 |
| Bogle | VB3 | 0.0% | **60.4%** | 62/62 | 12,812 | 94.1% | 0 | 0/2,600 | 0/965 | 100/1,009 |
| Noisy Video Poker | VB3 | 0.0% | **61.0%** | 63/63 | 7,801 | 92.0% | 0 | 0/1,242 | 0/134 | 150/1,010 |
| Game of the Amazons | VB3 | 0.0% | **59.8%** | 32/32 | 4,402 | 84.4% | 0 | 0/809 | 0/201 | 95/664 |
| Accordion Solitaire | VB3 | 0.0% | **59.9%** | 29/29 | 1,736 | 82.0% | 0 | 0/250 | 0/30 | 42/245 |
| SWATM | VB3 | 0.0% | **63.8%** | 68/68 | 10,544 | 96.0% | 0 | 0/2,930 | 0/305 | 419/1,438 |
| WinTriv | VB3 | 0.0% | **72.9%** | 27/27 | 1,240 | 95.5% | 0 | 0/398 | 0/0 | 52/219 |
| BCRYP | VB3 | 0.0% | **64.6%** | 242/242 | 30,967 | 99.2% | 0 | 0/8,193 | 0/801 | 1,460/4,644 |

合計：VB2 程序 410/410、token 40,701、精確語意 92.50%、含家族
99.32%、失步 0、表單 44、控制項名 473/684（非空/含空名）；
VB3 程序 664/664、token 129,855（含 ENDPROC 對，原型口徑
128,527 不含）、精確語意 95.46%、失步 0、表單 44、控制項名
817/838。**程序名直接還原 VB2 0/410、VB3 0/664（0%）**。

### 完成度分母定義（VB2/VB3）

1. **程序切分**：ENDPROC 對（`0E5E 0E5B`）對齊程序 / 全部程序。
2. **token 對齊解碼**：失步 0 時 1.0，否則（程序−失步段）/程序。
3. **token 語意命名**：已知（精確+家族）/ 全部 token；精確與家族
   另分開報（VB3 無家族分類，已知=精確）。
4. **型別/BOS 分類**：BOS 描述子區（VB2 `4700–4827`、VB3
   `4800–49D0`）與型別標記 token 中，精確標籤者 / 該區 token。
5. **描述子/符號對應**：LOAD/STORE/PROP 描述子 operand 已命名 /
   該類 operand。VB2/VB3 無符號池、operand 無法對應變數名，
   分子恆 0；表單/控制項名另列，不混入分母灌水。
6. **呼叫/Declare**：呼叫目標已對應 / 呼叫 token（VB2 CALL_PROC
   家族、VB3 CALL_DESC4 家族）。VB2 operand[1] 對到 seg3 程序
   描述子者計「推定名對應」（442/568）；VB3 描述子未對應到程序
   計 0（0/10,161）；Declare 記錄在 id2 未解析、只列字串不計分。
   分母為 0 時該元件 1.0（同 VB1 `ratio` 口徑，Hangem/WinTriv）。
7. **偽 Basic 還原**：restored / 敘述（BOS 切分，排除僅
   epilogue/cleanup/mark 敘述）；含未知/家族 token、呼叫記錄、
   屬性分派或堆疊不平衡者明標 `partial`，不計 restored。

### 格式差異（VB1 → VB2/VB3）

- 容器根本改變：VB1 模組全在 RCDATA（含符號池+程序表頭鏈）；
  VB2/VB3 align_shift=8、seg1 stub/seg2 data/seg3 描述子/
  seg4 起每模組一 code segment，表單定義與名稱清單在 RCDATA
  成對出現（名稱清單總數=表單 count+1，88/88 表單驗證）。
- seg3 程序描述子 56B/筆：VB2 以 w20=`0FFD` 掃描分組、w12=程序
  起始；VB3 以 seg3 重定位定錨模組表、+16=程序起始。兩版程序
  群組與 ENDPROC 切分逐一吻合（410/410、664/664）。
- p-code 仍 direct-threaded（token=runtime interpreter handler
  offset，NEXT `26 AD FF E0`），但 token 編號空間三版全不同，
  語意表/operand override/BOS 集合必須分版；operand 長度以
  handler SI 推進模擬推導（VB2 模擬器依原型、VB3 沿用 VB1
  模擬器+override），inline 字串記錄 VB2 `3714`/VB3 `389A`。
- 偽 Basic 以 token 角色映射共用堆疊渲染器（push/load/store/
  二元運算/分支/呼叫），做不到的敘述明標 partial（VB2 restored
  21.1%、VB3 16.8%），不套 VB1 集合、不假裝逐字原始碼。

### 誠實邊界 / 未解（VB2/VB3）

- **程序名/變數名本體不在 exe 內**（seg3 無字串、id2 無程序名），
  直接還原 0%；顯示名為「模組標籤_Proc序號」推定，模組↔表單
  僅在 code segment 數與表單數相等時依順序推定並明標，
  事件名（`_Click` 等）未重建。
- 描述子對應元件 0%（load/store operand 無名可對）；VB3 呼叫
  對應 0%（CALL_DESC4 描述子→程序未解）；Declare 記錄格式
  （id2）未解，只列 DLL/函數名字串。
- 表單定義屬性/控制項記錄完整格式、id2 全域表欄位、模組↔表單
  對應鍵（field9/module descriptor 欄位）未解；VB2 未知家族
  token 與 VB3 語意表外 token（出現量約 4.5%）未逐一定案，
  部分標籤為推定（格式報告逐項標明）。
- 完成度約 60–73% 主要被描述子/呼叫命名（權重 .25）與偽 Basic
  partial 拉低，是誠實口徑，不宣稱與 VB1 100.0% 同等還原。

### 回歸與測試

- VB1 11 樣本回歸守住全 100.0%：`work_audit/run11.py` 輸出與
  `after11_rattler.json` 逐項相同（completion/token/精確語意/
  slot/call/偽 Basic/失步）。
- `test_samples.py` 登記 VB1 11 支（含第五輪新 6 支）+ VB2/VB3
  16 支 + 非 VB 4 支，樣本不在 repo 時 SKIP 明示；
  `test_decoder.py` 新增版本偵測/VB2/VB3/配錯 runtime 檢查；
  `test_gui.py` 新增版本判定、modules fallback 回歸與
  VB2/VB3 GUI 邏輯（Xvfb UI 全 PASS）。
- GUI（`vb1_gui.py`）：選檔即判版本、自動找對應 runtime、總覽/
  程序樹/偽 Basic/符號表對 VB2/VB3 可用；截圖見
  `gui_screenshots/04_gui_vb2.png`、`05_gui_vb3.png`。

---
## 稽核修正（2026-12-27，推磚到底檢驗案例）

以《老鼠復仇記》獨立重製實測 bug（磚推到底應推不動、卻消失）稽核
解碼器，發現偽 Basic 兩類系統性錯誤，token 切分/operand 長度無誤：

1. **Else 本體漏標**：If/ElseIf 假跳目標為 Else 本體時未輸出 `Else`
   行，Else 本體看似前一分支延續。rodent `FPushBlock` 其他 ch 的
   `Else: Exit Do @4faa` 因此被誤讀為落到 Wend。已修正（假跳目標 +
   前一敘述 Branch 跳過 Else 本體判定），rodent 偽 Basic 新增 14 處
   Else、148 行變更。
2. **Integer 比較方向全錯**：依 vbrun100 seg2 handler 逐式定案
   （堆疊 a,b，cmp 計算 a-b）：2d37 `=`、2d34 `=`、2d4a `<>`、
   2d5d `<=`、2d70 `>=`、2d83 `>`、2d96 `<`。舊表（CMP_GE=2d4a 等）
   與實際不符，已更名修正；同類 placeholder 一併修正：349d Variant
   `=`、3008 Double `>`、2f4c `^` 次方。
3. 11 樣本回歸：完成度/token/slot/call/偽 Basic 計數與修正前
   逐項相同（全 100.0%、失步 0），`test_decoder.py` 新增 Else 與
   比較方向迴歸檢查。殘餘風險：偽 Basic 仍有 `(?` 缺運算元
   （rodent 3 行）、`prop_`/`field_` 未定名、巢狀 If 本體敘述
   渲染不完整（如 FPushBlock HOLE 分支 FldDraw 未呈現），判讀
   邊界條件時須對照 token 層分支目標。

## 稽核修正第三批（2026-12-27，Rattler Race 檢驗案例）

Rattler 解碼完成度 100% 但偽 Basic 渲染多錯（token 對齊正確），
逐類對照 vbrun100 handler/原始 bytes 定位根因並修正：

1. **單行 If…Else 吞/錯置**：整句 `cond IF_FALSE then BRANCH else`
   交通用渲染，兩分支運算元同堆疊，Else 賦值覆蓋 Then（WormSetLen
   只呈 Else、MoveSnakeAtWorm 方向名反轉、NewApples ElseIf 鏈塌縮、
   擦尾 ch 反轉）。改為敘述層解析 If/ElseIf/Else 鏈分段渲染。
   kind49 IF token（2987/296c/2949）非 ElseIf 專屬，ElseIf 改以
   敘述首 Branch 結構判定（SizeField `If visible Then fVis = 1`
   不再誤呈 ElseIf 吞本體）。
2. **守衛 If 遺失**：`cond IF_FALSE EXIT_BRANCH` 整句被 proc 層
   「含 Exit token 即覆寫 Exit Do」吞掉條件。Exit 改依跳躍目標
   判定種類（Return→Exit Sub/Function、跳出 For/While/Do→對應
   Exit），整句覆寫只限單一 Exit token。鍵盤/滑鼠 mode 守衛、
   出口 X 條件、Timer `Rnd < 0.4/0.1` 皆還原。標籤目標等於
   BOS offset 時 stmt_at 差一敘述致 Else 漏標，一併修正
   （容忍 BOS 與首 token 差 ≤4 bytes）。
3. **賦值遺失**：Declare 呼叫清理 token（41d6/15d4）提前回傳
   吞掉後接 STORE（GetPrivateProfileInt 賦值）；3977 為 Declare
   控制項引數框標記非方法，舊提前回傳吞 FldGet 回傳賦值與
   Recurse ch。皆移除提前回傳，交賦值/呼叫渲染。
4. **runtime 函數呼叫（0ba3/0cd5）**：handler 以
   `mask & 0xfff` 為函數 id、高 nibble 為回傳型別。舊版把回傳槽
   呈運算元，MsgBox 呈比較式（`szAppCaptionC <> 2`）。改哨兵
   消費 + id 對照（11 樣本上下文定案）：1 Beep、2 DoEvents、
   3 InputBox、4 LoadPicture、5/6 MsgBox、8 SendKeys，
   未知 id 呈 `RuntimeFn_<id>`。
5. **Rnd/Sgn/Abs/Mod/Asc**：1652=Rnd 無參、1658=Rnd(arg)
   （handler call 48f9 thunk；舊列 IDENTITY 致呈 `1#`）、
   2df7=Sgn（pop/cdq/neg/adc dx,dx；舊呈 TO_BOOL/消失）、
   2d22=Abs 一元（舊列二元 `-` 吞運算元，Form_Unload Movement
   寫入引數遺失）、2d06/2cfa=Mod（舊呈 `-`/消失）、
   2e2d=Long `*`、46f7=Len(Variant)、46c5=Asc。
6. **Dim/For/2D 陣列**：Dim 敘述以跳過宣告的 Branch 開頭被誤標
   `Else: Dim` 且只呈第一個宣告；改全宣告渲染（含 0805 全域
   陣列 `2*維度`、372b+3742 型、型別碼取 372b）。For 標頭堆疊
   `[變數,起,終(,步進)]` 舊呈 `For var@-22 = i To 0 To 3`，
   改取變數名。陣列讀 operand[0]=維度數，2D 須彈兩索引；
   01cf 為 2D 陣列存入左值（舊當讀取，左值遺失）。
7. **限定控制項與引數順序**：37dd[Form] 37d2[field] =
   `Form1.field`，舊版 field 另推一格，BitBlt/Line 引數錯位；
   改 37d2 彈基底組成限定名。BitBlt/Outline Line 引數還原。
8. **slot 定名與常數表**：描述子 type 0xc8（全域陣列）漏列，
   mpdirdx/mpdirdy/mpdirCW/mpdirCCW/mpdirB 呈 `slot_`；補表。
   常數表改取首次賦值（初始化），執行期賦值不覆寫：
   mpmodetimer 由錯誤 `[90,0,0,90,20,4,10,90,5000]` 修正為
   `[90,0,0,90,90,0,10,90,5000]`。
9. **回歸量化**：11 樣本完成度/token/精確語意/slot/call/偽
   Basic 計數與修正前基準逐項完全相同（全 100.0%、失步 0，
   `work_audit/after11_rattler.json`）；`test_decoder.py` 新增
   Rattler 迴歸檢查 19 項全 PASS（rodent Else/比較方向抽查
   不回退，FPushBlock Else 本體出口改呈 Exit While，見殘餘）；
   `test_samples.py`、GUI 邏輯測試（19 項）PASS；
   `sample_output/` 以 rodent 重產。
10. **殘餘風險（未修/歧義）**：①迴圈尾緊鄰 Return 時 Exit
    While/Do 與 Exit Function/Sub 編譯目標相同不可區分
    （rodent FPushBlock 全呈 Exit While，語意等價但原始碼
    寫法未知）；使用者 GoTo 跳出迴圈與 Exit For/While 同形。
    ②冒號續句（`: Exit Sub`）未歸組進單行 If，資訊保留但
    需人工判讀；Else 本體縮排偶不齊。③Method_38（推測
    SetFocus）、kind24 Show/SetFocus（Show/Hide 不可區分）、
    `prop_`/`field_` 未定名維持。④限定名呈 `Form1.field`
    （原碼可能只寫 field）。⑤偽 Basic 100% 為公式/樣本口徑，
    不宣稱逐字原始碼還原；DECL Currency/Variant 推定同前。

## 第五輪（2026-12-27）：全 11 樣本完成度 100.0% + 繁中 GUI

研究證據：`work_v5/semantics/report.md`、`work_v5/pseudo/report.md`、
`work_v5/pseudo2/report.md`、`work_v5/newsamples/report.md`、
`work_v5/vbdial/report.md`。完成度算法與前輪一致（同權重）；
精確/家族/generic 語意分開統計。**100.0% 指已測 11 支樣本與
已定義七元件範圍內**，不宣稱所有 VB1 程式絕對 100%（見未解）。

| 樣本 | 完成度 四→五輪 | 精確語意 | 家族/generic/未知 | slot | 呼叫 | 偽 Basic | 失步 |
|---|---|---:|---|---|---|---|---:|
| rodent | 99.3→**100.0%** | 100% | 0/0/0 | 1355/1355 | 141/141 | 1097/1097 | 0 |
| Rattler | 99.9→**100.0%** | 100% | 0/0/0 | 1507/1507 | 148/148 | 1145/1145 | 0 |
| Jigsawed | 99.0→**100.0%** | 100% | 0/0/0 | 1465/1465 | 118/118 | 1266/1266 | 0 |
| Rockford | 99.6→**100.0%** | 100% | 0/0/0 | 2827/2827 | 143/143 | 3588/3588 | 0 |
| Filer | 99.4→**100.0%** | 100% | 0/0/0 | 333/333 | 29/29 | 663/663 | 0 |
| BBRRW（新） | 盲測99.9→**100.0%** | 100% | 0/0/0 | 1132/1132 | 109/109 | 2995/2995 | 0 |
| FONTER（新） | 盲測99.5→**100.0%** | 100% | 0/0/0 | 110/110 | 0/0 | 279/279 | 0 |
| GAPS（新） | 盲測99.6→**100.0%** | 100% | 0/0/0 | 1766/1766 | 82/82 | 3216/3216 | 0 |
| SOTCALC（新） | 盲測99.8→**100.0%** | 100% | 0/0/0 | 455/455 | 17/17 | 905/905 | 0 |
| VBDIAL（新） | 盲測95.0→**100.0%** | 100% | 0/0/0 | 1558/1558 | 218/218 | 2792/2792 | 0 |
| WINWIS（新） | 盲測99.9→**100.0%** | 100% | 0/0/0 | 1358/1358 | 79/79 | 1827/1827 | 0 |

新樣本 6 支來源 discmaster.textfiles.com（URL/hash 見
`work_v5/newsamples/sources.json`），NE import 皆 VBRUN100；
排除非 VB1 三支不冒充。舊 5 樣本不回歸；非 VB1 四支正確拒絕。
測試：rodent 回歸 60 項、多樣本、GUI 邏輯 19 + Xvfb UI 30 全 PASS。

攻下：未知 21 次與家族/generic 全歸零（thunk id 表解出、新增
115+約80 條精確語意、operand 修正）；偽 Basic partial 52+172 句
全還原（Select/Case Else 歸組、Do/While、GoSub/Return、End/
Randomize/Resume、Dim 陣列 type 0xc8 命名、area 通式取代投票、
控制項/屬性描述子命名、0x9A=Const 證實）；新樣本失敗案例
（GAPS Select Case Variant 239 unknown 根因、VBDIAL slot type
0x0a 與全域表 k=15 必含候選、call 218/218）。

誠實邊界：DECL 372d/3736 Currency/Variant 順序 11 樣本
（約 10.9 萬 token）零實例，維持 372d=Variant、3736=Currency
推定（信心約 65%）；約 50 條 VB 名稱為推測標明；restored 行仍有
`(? = …)` 缺運算元與 `prop_xxxx`/`field_xx` 未定名、1 句 UDT
型別名未定——100.0 為公式口徑，不冒充逐字原始碼還原。

### 繁體中文 GUI（vb1_gui.py）

`python3 vb1_gui.py [VB1程式.exe]` 開啟 tkinter/ttk 全繁中介面
（與 `vb1_decoder.py` 同目錄，純標準函式庫）：開啟 exe 自動找
同目錄 vbrun100.dll、背景解碼、總覽（完成度大字與七元件進度條）、
模組/程序樹、偽 Basic、常數表、符號表、搜尋標記、匯出三檔
（report.txt/pseudo_basic.txt/report.json）。詳細說明見
`GUI_README.md`，截圖在 `gui_screenshots/`（總覽/偽 Basic/常數表）。

---
## 第四輪（2026-12-27）：命名層通式 + 精確語意 + 結構縮排

研究證據：`work_v4/naming/report.md`、`work_v4/semantics/report.md`。
完成度算法與第三輪一致（同權重）；slot 分母因 LOAD/STORE token 集
補齊而擴大（更嚴格），精確/家族/generic 語意分開統計不灌水。

| 樣本 | 完成度 三→四輪 | 精確語意 | 家族 | generic | 未知 token | slot 命名 | 呼叫命名 | 偽 Basic | 失步 |
|---|---|---:|---:|---:|---:|---|---|---:|---:|
| rodent | 97.9→**99.3%** | 99.2% | 0.6% | 0.2% | 0 | 1355/1355 | 141/141 | 95.5% | 0 |
| Rattler | 92.6→**99.9%** | 99.4% | 0.5% | 0.1% | 0 | 1507/1507 | 148/148 | 99.2% | 0 |
| Jigsawed | 89.5→**99.0%** | 98.8% | 0.9% | 0.3% | 2 | 1465/1465 | 118/118 | 93.6% | 0 |
| Rockford | 85.7→**99.6%** | 99.2% | 0.6% | 0.1% | 12 | 2827/2827 | 143/143 | 97.4% | 0 |
| Filer | 79.9→**99.4%** | 98.4% | 1.2% | 0.2% | 7 | 333/333 | 29/29 | 95.9% | 0 |

攻下：
- **程序名通式**：全域模組 46B 程序描述子表 `record=glob[desc+15:+46]`，
  +40=程序名 symoff、+12=desc 自我參照；自動發現不硬編碼。
  修正第三輪池順序系統性錯位（如 rodent desc112 真 AppSize、
  desc250 真 Form_Load，舊 Form_Load 輪轉校正方向錯誤）。
- **slot 通式**：`slot=描述子記錄 offset-area_start`，表單
  area=u16@blob+5+9、BAS area=0、全域投票；symbase 聯合評分。
  5 樣本 slot/呼叫命名皆 100%（擴大後分母）。
- **精確語意**：家族 token 逐一 handler 反組譯新增 119 條、
  operand 修正 9 條、BOS frame 8–80 補齊。
- **偽 Basic**：If/For/Select 結構縮排、For 標頭、Exit Do/Loop、
  On Error、DoEvents、標記敘述明示渲染。

仍未解：DECL 372d/3736 Currency/Variant 順序（5 樣本零實例，
維持 372d=Variant、3736=Currency 推定標明）；殘餘家族/generic
token（多低頻 runtime，thunk id 表未全解）；Select 整體歸組/
Case Else、Do While/Until 尾條件未分；全域模組 area 公式
（投票）；控制項/屬性描述子命名；圖形/檔案敘述 id 對應推測。

---
## 第三輪萬用程度（5 支真 VB1 樣本實測，2026-12-26）

樣本來源與 hash 見 `work_v3/samples_report.md`；handler 研究見
`work_v3/handler_research.md`。非 VB1 樣本（PIPE/STONES/WORDZAP/
TUTSTOMB，原生碼）正確判定非 VBRUN100、完成度 0，不冒充。

| 樣本 | 模組 | 程序切分 | token | 精確語意 | 家族分類 | slot 命名 | 呼叫命名 | 偽 Basic | 失步 | 完成度 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| rodent | 4 | 58/58 | 6,649 | 98.1% | 1.9% | 98.6% | 141/141 | 87.1% | 0 | **97.9%** |
| Rattler | 6 | 81/81 | 6,816 | 97.2% | 2.5% | 94.3% | 74/148 | 92.5% | 0 | **92.6%** |
| Jigsawed | 6 | 85/85 | 8,581 | 92.4% | 7.3% | 63.6% | 106/118 | 85.2% | 0 | **89.5%** |
| Rockford | 8 | 213/213 | 20,762 | 78.9% | 20.5% | 40.0% | 110/143 | 84.7% | 0 | **85.7%** |
| Filer | 4 | 77/77 | 3,237 | 81.7% | 17.9% | 21.9% | 11/29 | 88.3% | 0 | **79.9%** |

結論：**核心解碼萬用**（5 支 514 程序切分 100%、失步 0、token 對齊
全對）；命名層（slot/呼叫）多模組專案仍有落差，完成度 80–98%。
完成度加權算法同第二輪；語意命名含家族分類，精確/家族已分開統計
（report.json `semantic_precise`/`semantic_family`），不灌水。

第三輪去 rodent 化：Declare 名稱表硬編碼刪除（改 a1 錨點＋公開池
順序推導）、程序名輪轉/49 程序假設刪除（錨點投票 offset＋逐模組
程序名池錨點對齊）、RCDATA id 假設刪除（模組/專案自動判定）、
單一 GLB 假設刪除（多非表單模組合併）、CORE_PROCS 刪除；
slot 平移校準、程序鏈最長鏈選擇＋b=a-8 放寬（大模組）、
handler operand 18 項修正、標籤目標公式（operand-4）整合、
Declare 型別全表（3=Single、4=Double 定案，7=Variant 推定）。

仍未解：DECL 372d/3736 Currency/Variant 順序、標籤外控制結構
縮排完整還原、slot 校準為啟發式（命中最大化，非逐名證據）、
Rockford/Filer 呼叫與 slot 命名落差、家族分類 token 精確語意。

用法與格式說明見下（第二輪內容，數字以本節為準）。

---
## 用法

```bash
python3 vb1_decoder.py <exe> [--runtime vbrun100/200/300.dll] \
                             [--vb-version auto/1/2/3] \
                             [--module N] [--proc 名稱] [--out 目錄]
python3 vb1_gui.py [VB程式.exe]  # 繁中 GUI（VB1/VB2/VB3）
python3 test_decoder.py   # rodent + 版本偵測/VB2/VB3 回歸測試
python3 test_samples.py   # VB1 11 + VB2/VB3 16 + 非 VB 4 樣本測試
python3 test_gui.py       # GUI 邏輯測試（xvfb-run 含 UI）
```

- `--runtime`：對應版 runtime 路徑；未給時依 NE import 版本自動找
  exe 同目錄的 vbrun100/200/300.dll，並驗證常駐名配對（配錯不使用）。
  handler operand 長度由模擬器推導，需要 runtime；VB1 找不到時以
  內建表解碼並明示覆蓋率降低，VB2/VB3 無 runtime 時 token 層
  未解碼、完成度歸零。
- `--module N`：VB1 為 RCDATA id，VB2/VB3 為 segment 編號。
- `--out 目錄`：寫 `report.txt`、`report.json`（完整指令清單）、
  `pseudo_basic.txt`（全部程序偽 Basic 還原）。

## 給 AI 的使用說明

你（AI agent）拿到本工具時，先讀本節再動手。本工具是
VB1/VB2/VB3（VBRUN100/200/300）p-code **靜態**解碼器，
純 Python 標準函式庫，不需 pip 安裝。**絕不執行被解碼的
exe/dll**，只讀檔案位元組解析；也不要為了驗證去執行
原版程式或 runtime。

### 怎麼跑

```bash
# CLI（建議 AI 使用：輸出可程式化判讀）
python3 vb1_decoder.py <程式.exe> --out <輸出目錄>
python3 vb1_decoder.py <程式.exe> --runtime <vbrun200.dll> --out <輸出目錄>
python3 vb1_decoder.py <程式.exe> --module N        # VB1=RCDATA id，VB2/VB3=segment
python3 vb1_decoder.py <程式.exe> --proc <關鍵字>    # 符號表過濾
python3 vb1_decoder.py --help

# GUI（給人看；AI 無顯示環境時不要硬開）
python3 vb1_gui.py [程式.exe]
```

- 版本由 NE import 自動判定（`--vb-version auto/1/2/3`
  可覆寫）。非 VB1/2/3 程式會明示不支援、完成度 0%，
  不要把 fallback 模組清單當解碼成功。
- runtime：未給 `--runtime` 時自動找 exe 同目錄對應版
  vbrun100/200/300.dll 並驗證常駐名，配錯版不使用。
  VB2/VB3 無 runtime 時 token 層未解碼、完成度歸零——
  這是缺檔，不是程式壞掉，先向使用者要對應 runtime。
  VB1 無 runtime 以內建表解碼，覆蓋率可能降低，報告會明示。
- Windows 使用者：解壓到全新資料夾（勿覆蓋舊版），雙擊
  `啟動GUI.bat`，確認視窗標題含目前版號（如 v21（第二十一輪））；
  標題無版號或版號舊，就是開到舊版，先排除再談功能問題。
- 輕量包只有根目錄 `vb1_decoder.py`+`vb1_gui.py` 兩支
  程式；全包的 `work_vXX/` 是研究報告，不是程式入口，
  不要執行或 import 裡面的舊副本。

### 怎麼讀輸出

`--out` 產出三檔（GUI「匯出報告」同格式）：

- `report.txt`：人讀總覽。先看 VB 版本、完成度與各元件
  權重（程序切分/token 對齊/語意命名/型別分類/描述子
  對應/呼叫 Declare/偽 Basic），再看逐模組程序清單與
  失步（desync）數；desync 不為 0 時該程序後段不可信。
- `report.json`：機讀完整報告。常用鍵：`vb_version`、
  `supported`、`runtime_warning`、`modules`、`totals`
  （procs/tokens/desyncs/pseudo_statements/
  pseudo_restored）、`completion`（percent+components）。
  AI 判讀以 json 數字為準，不要只憑 txt 印象轉述。
- `pseudo_basic.txt`：全部程序的偽 Basic 還原。逐行有
  `@offset` 可回溯 p-code 位置；還原不了的敘述逐行標
  `partial`/token，**不要自行補完語意**，引用時保留標記。

GUI 分頁對應：總覽報告、模組/程序樹（點程序跳偽
Basic）、偽 Basic、表單/Declare（VB2/VB3）、表單預覽、
常數表、符號表、原始 JSON；搜尋框在目前文字分頁找字。

### 表單預覽怎麼讀

- 預設「乾淨」模式：照解析出的座標/尺寸（twips，
  15 twips=1px）與容器樹絕對座標繪製 Win3.1 外觀，
  Visible=False 與表單外停放控制項不繪（下方註記數量）、
  caption 缺失畫空白。預設選 MainForm/Form1。
- 「除錯標記」模式才顯示虛線框、控制項名小標、隱藏與
  表單外控制項——除錯標記不是原版外觀，不要拿除錯截圖
  向使用者宣稱還原效果。
- caption 空白或標題註記「caption 未儲存」是設計值未存
  或 runtime 指派，屬正常，不代表解析失敗；不要拿控制項
  名冒充 caption。缺座標的控制項（選單/Timer/部分 VBX）
  列在缺漏清單，不會亂畫。
- 預覽是近似外觀：字族以本機字型替代（MS Sans Serif
  無本機字型）、邊框/z-order/選單呈現為推定；疊頁面板
  （選項頁切換）可能重疊顯示。引用預覽結論時分開講
  「座標/caption 解析」與「畫出來像不像」。

### 證據分級（引用數字時必須分開）

- **證實**：有格式/串流/runtime 描述子等直接證據者。
  例：九維度預覽量測中座標/尺寸/caption/顏色/圖片模式
  的證實桶；偽 Basic restored（堆疊平衡+handler 角色
  口徑，partial 不計）。
- **推定**：明標的近似或身分名。例：字型字族替代、
  邊框樣式、z-order、選單呈現（九維度證實 0%、全推定
  覆蓋）；`method_<id>`、`indirect_<seg>_<slot>`、
  `ctl_<idx>` 等身分名；Tier B 語意只作註解、不計
  restored。推定不可轉述為原版事實。
- **未解**：明列未解清單者（見 README 各輪「仍未解」），
  例：TxtWnd Enabled/Visible 槽（語料無 VBX 檔）、
  MMControl/CommonDialog 版本變體衝突、表單 caption 設計值
  三義、default-name 三義。未解就說未解，
  不要用常識補規則。

覆蓋率＝（證實+推定）/分母，與證實率是兩回事；引用時
兩者分開給，不要只報覆蓋率當正確率。

### 還原率的樣本口徑（不要外推）

- 偽 Basic restored 主語料（VB2/VB3 20 支，第二十一輪）：
  VB2 6,651/6,878＝96.70%、VB3 19,632/19,881＝98.75%
  （主 31 支含 VB1 為 92.79%；守衛降級使口徑變嚴，
  百分比微降非退步）。這是該語料的敘述還原率，不是
  「任意 VB 程式還原率」；全 126 支語料 90.06%
  （212,090/235,488，desync 4），第二十輪新盲測 34 支
  87.11%（大型應用較低），引用時註明語料。語意抽查
  （n=210，seed 20270111）加權可接受 99.66%、Wilson
  95% CI 97.4–99.9%，是 restored 子集身分名口徑，
  不是語意正確率。
- 表單預覽九維度（全 92 支語料）：等權證實 48.61%、
  等權覆蓋 99.91%（第二十一輪）；主 31 支證實 48.26%、
  覆蓋 100%。全 126 支表單 1,068 張、控制項 23,762。等權是九維度平均，逐維度數字為準
  （字型/邊框/z-order/選單證實 0% 拉低平均），不要宣稱
  單一「預覽正確率 99.91%」。
- VB1 另有寬鬆/Strict-A 兩口徑，數字低是口徑變嚴，
  不是退步；跨輪比較須同口徑、同分母。

### 硬邊界

- **VB2/VB3 程序名/變數名真名不在 exe 內**，無法直接
  還原；畫面上的程序顯示名是「模組+序號」推定，事件名
  （控制項_事件）亦為推定。不要向使用者宣稱還原出真名，
  也不要拿推定名當搜尋原版原始碼的依據。VB1 有符號池，
  名稱還原情形不同，兩者不要混講。
- 只靜態分析：不執行樣本、不載入 runtime 執行、不繞過
  任何授權；樣本與 runtime 不隨工具散布。
- 完成度百分比是本工具的加權覆蓋指標，不是與原版
  原始碼的相似度；不要宣稱「100% 還原」。
- Windows 真機 GUI（字型/主題/雙擊啟動）尚未實測，
  Xvfb 截圖為模擬環境；使用者回報畫面異常時，先請他
  截圖含視窗標題列確認版號，再判讀。
- 改程式前先跑回歸：`python3 test_decoder.py`、
  `python3 test_samples.py`、`python3 test_gui.py`
  （需樣本語料與顯示環境者會 SKIP，SKIP 不是 PASS，
  回報時分開計）。

## VB1 格式（靜態反組譯歸納，證據見研究文件）

### NE 外殼與模組
- 16-bit NE；專案模組（.FRM/.GLB）放在 RCDATA，id1 = 專案資訊。
- 表單模組以 `23 CC` 開頭，+14 處表單名。

### 程序表頭鏈（精確切分，不靠重同步）
```
[init 表頭 8B][init code][13B 表頭][code][13B 表頭][code]…[fd]
init 表頭 = ff ff | a u16 | 00 00 | 18 00
程序表頭  = 00 | desc u16 | f3 u16 | ff u16 | a u16 | b u16 | 18 00
code 長度 = a-4，尾 4 bytes 為 ENDPROC token 對 5e13 5b13；b = a-6
```
rodent 四模組 58 程序（含 init）全對齊、fd 終止。init 表頭候選可能
出現在描述子表內，須以「走訪 fd 終止 + ENDPROC 全對齊」篩選。
程序開頭 BOS 群後 PROCENTRY（`3f82` Sub / `3f7f` Function）內嵌
參數記錄 `[n][desc][kind][nparam][參數 8B×nparam]`，n=6+8×nparam。

### 符號池與描述子
- 符號記錄 `[len][name][hash u16][flag u8]`（第一輪錯位一 byte 已修正）。
- 描述子的 symoff 相對 symbase；symbase 以評分搜尋自動發現
  （描述子樣式記錄命中符號記錄數；Form1 0x1a8a 評分 250 vs 次名 70，
  GLB 0x10e1、LEVEL 0x202）。
- 全域描述子鏈變長記錄 `[symoff][field2][words][type][value]`，
  type c9 陣列 24B、a1 函式不配置 slot；資料 slot 自 0x74 累加。
  描述子區鏡像 slot = globals_end_slot + (off - desc_area_start)。
  Form1 slot 命名率 88.0%，未命名多為無名暫存/屬性描述子。

### p-code（direct-threaded）
- token = vbrun100 interpreter segment 內 handler 位址；
  operand 長度由 handler 前綴 SI 推進模擬推導（純標準函式庫
  x86-16 指令長度解碼 + 前綴模擬，與 capstone 版對 Form1 515 個
  相異 token 判定 100% 吻合）。分支/CALL 等少數 token 以證據表修正
  （CALL `3d76` operand=[nargs,desc]、If/Branch 標籤描述子 1 word）。
- 0x3500–0x37FF 是描述字表：`mov ax,imm` 鏈，imm 低 byte=kind、
  高 byte=參數，位址本身編碼資訊。BOS frame 0/4/16/20/32/36/48/52、
  冒號分隔 `365e`、DECL 型別（373f Integer、373c String、3730 Long、
  3733 Single、3739 Double）、Const `3747/374a`、Dim `3728/372b`、
  Declare `3721`。
- 呼叫 desc 步距 46 網格；程序名由 GLB 公開符號順序 + a1 描述子
  交叉驗證；Declare 14 條結構化還原（推進量 total+4，參數名由
  GLB 符號池還原，型別碼 0=Any/1=Integer/2=Long/5=Currency/
  6=String/8=ctl）。

### 常數表（描述子命名，完整索引，未賦值為預設 0）
mpitime=[2000,1000,500,275,180]、mplvlmin=[5,4,5,2,3,4]、
mplvlck=[3,3,6,2,4,4]、mplvldk=[3,3,4,2,3,3]、
mplvlpery=[100,90,87,100,50,50]、mpkeydir/mpkeydir2/mpdirdx/mpdirdy、
mptypech=[16,17]、mpmodetime（mode 索引，含未賦值 0）全還原，
與使用者 GitHub 版參數逐項吻合（對照非證據，值來自 p-code 賦值敘述）。

### 偽 Basic
BOS/冒號切敘述、堆疊模擬運算式、store 定左值、CALL 查 desc 網格、
If/For/Branch 識別。核心程序（AppInit、LevelDraw、GuyMove、
BadMoveKat、t_timer、ModeSet 等）可讀還原；還原不了逐行標 token。

## 稽核修正紀錄（以《老鼠復仇記》為檢驗案例）

第一批（推磚到底，2026-12-27）：Else 本體漏標（FPushBlock 其他
ch 的 Exit Do 被誤讀為落到 Wend）、Integer 比較方向全錯
（2d37/2d34 `=`、2d4a `<>`、2d5d `<=`、2d70 `>=`、2d83 `>`、
2d96 `<`）、349d Variant `=`、3008 Double `>`、2f4c `^`。

第二批（時鐘座標，2026-12-27）：限定屬性 operand 是屬性名
symoff（left/top/width/height/cxChar…），舊版輸出 prop_xxxx
使 AppSize 置中公式不可讀，已用 symmap 解析；Sin/Cos
（2f59/2f65 fsin/fcos）誤列 IDENTITY；Variant 運算誤列
IDENTITY——3408 `-`、33fe `*`、343f `+`（含串接）、34e9 `>`、
3526 取負、2d14 Long 整除 `\\`（thunk inline02h，信心高），
142b/1485/1571 是型別標記非值 1/2/3，1513/151b/1523 為
Variant 轉 Integer/Long/Double，1436/144a 為轉換非運算；
單行 If 本體（同 BOS 敘述 IF_FALSE 之後）舊版遺失；
38e5/3935 控制項陣列渲染；圖形座標 token 矩陣
（1b6b/1b82/1b96/1ba2/1bb2/1bd3 絕對/Step）與 Line Step、
TextHeight/TextWidth 渲染。修正後偽 Basic 可讀出
`pixTime.left = ((scalewidth - pixTime.width) \\ 2)` 等原版
座標公式，rodent prop_ 歸零。兩批修正後 11 樣本回歸
完成度/token/slot/call/偽 Basic 計數皆與修正前逐項相同
（全 100.0%、失步 0），test_decoder 含對應迴歸檢查。
殘餘：偽 Basic `(?` 缺運算元（rodent 3 行）、field_ 未定名，
判讀邊界條件仍須對照 token 層分支目標。

## 未解清單（卡點與已嘗試方法）

1. **標籤描述子 → 跳躍目標**：If/For/Branch operand 為標籤描述子，
   對應 p-code 位置的記錄格式未解（已試描述子區 8B 記錄比對、
   operand 值域分析；值為偶數遞增、重複出現）。影響偽 Basic
   控制結構縮排還原，不影響 token 解碼。
2. **DECL Currency/Variant 入口順序**（372d/3736，rodent 無實例）；
   Declare 型別碼 3/4 Single/Double 順序同理。
3. **BOS frame 逐敘述對應**（暫存框假設合理、未逐一證明）；
   3753 EXPR_MARK、366b、35c7 確切語意。
4. **Function Declare 運算式呼叫序列**（411d…3d49）描述子傳遞；
   呼叫目標本身已由 desc 網格還原，此為序列細節。
5. **表頭 f3/ff 欄位、desc 模組基底配置、符號 hash/flag** 語意；
   LEVEL 程序名僅 desc3064=Text1_KeyPress 有參數證據，其餘未猜。
6. **LEVEL/GLB 區域 slot 命名**：描述子表位置通式未解
   （Form1 公式為實測 + 自動發現，LEVEL slot 0x34/0x94 未命名）。

## 如何擴充

- token 語意：`TOKEN_SEMANTICS` dict 加 token → (助記符, 說明)；
  operand 長度由模擬器自動推導，分支類 token 加 `OPLEN_OVERRIDE`。
- 新 handler 歸納：靜態反組譯 vbrun100 segment 2 對應位址，
  看 SI 推進與堆疊行為（研究文件有方法與證據格式）。
