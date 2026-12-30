#!/usr/bin/env python3
"""README 插入第二十九輪節（量化讀 quant_v29.json），標題改 v29。"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
Q = json.load(open(os.path.join(HERE, "quant_v29.json"), encoding="utf-8"))["agg"]
def g(k):
    a = Q[k]; return f"{a['restored']:,}/{a['statements']:,}＝{a['pct']:.2f}%"
def pct(k): return f"{Q[k]['pct']:.2f}%"
sec = f"""## 第二十九輪（2026-12-30）：各項朝超越競品

五路研究（`work_v29/a_tail|b_sig_declare|c_ide_ne|d_form|e_blind/report.md`）
整合為 v29，整合報告 `work_v29/integrate_report.md`。語料擴至
**290 支**（新盲測 21 支），全 290 支 restored
**{g('all290')}**、desync 0；全 269 支
93.73→**{pct('all269')}**；主 31 支 VB2 **{pct('main31_VB2')}**/VB3 **{pct('main31_VB3')}**；
新盲測 v28 本體 91.20%（desync 2）→**{pct('blind29')}**（desync 0）。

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
| 敘述還原率 | 98.1% 宣稱 | 全語料 {pct('all290')}（分母口徑不同） | 差距（不可直接比） |
| VB1 真名 | 識別字 99.5% 宣稱 | 程序名 99.80% | 接近（口徑不同） |

不宣稱超越未實測的競品數字；差距項逐輪攻。

"""
p = os.path.join(ROOT, "README.md")
t = open(p, encoding="utf-8").read()
assert "第二十九輪（2026-12-30）：各項朝超越競品" not in t
t = t.replace("# VB1/VB2/VB3 萬用解碼器（Python 版，第二十八輪）",
              "# VB1/VB2/VB3 萬用解碼器（Python 版，第二十九輪）", 1)
t = t.replace("## 第二十八輪（2026-12-30）：原則一樣，朝超越競品",
              sec + "## 第二十八輪（2026-12-30）：原則一樣，朝超越競品", 1)
open(p, "w", encoding="utf-8").write(t)
print("README updated", len(t))
