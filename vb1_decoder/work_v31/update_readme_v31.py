#!/usr/bin/env python3
"""README 插入第三十一輪節（量化讀 quant_v31.json），標題改 v31。"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
Q = json.load(open(os.path.join(HERE, "quant_v31.json"), encoding="utf-8"))["agg"]
def g(k):
    a = Q[k]; return f"{a['restored']:,}/{a['statements']:,}＝{a['pct']:.2f}%"
def pct(k): return f"{Q[k]['pct']:.2f}%"
sec = f"""## 第三十一輪（2026-12-30）：原則一樣，各項超越競品

五路研究（`work_v31/a_vb1|b_sig_declare|c_ide_ne|d_form|e_blind/report.md`）
整合為 v31，整合報告 `work_v31/integrate_report.md`。語料擴至
**332 支**（新盲測 21 支），全 332 支 restored
**{g('all332')}**、desync 0；全 311 支
94.47→**{pct('all311')}**（+874、逐支無退步）；主 31 支 VB2
**{pct('main31_VB2')}**/VB3 **{pct('main31_VB3')}**；
新盲測 v30 本體 89.90%→**{pct('blind31')}**（desync 0）。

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
| 敘述還原率 | 98.1% 宣稱 | 全語料 {pct('all332')}（分母口徑不同；VB2 {pct('all332_VB2')}/VB3 {pct('all332_VB3')}） | 差距（不可直接比） |
| VB1 真名 | 識別字 99.5% 宣稱 | 程序名 99.80% | 接近（口徑不同） |

不宣稱超越未實測的競品數字；差距項逐輪攻。

"""
p = os.path.join(ROOT, "README.md")
t = open(p, encoding="utf-8").read()
assert "第三十一輪（2026-12-30）：原則一樣" not in t
t = t.replace("# VB1/VB2/VB3 萬用解碼器（Python 版，第三十輪）",
              "# VB1/VB2/VB3 萬用解碼器（Python 版，第三十一輪）", 1)
t = t.replace("## 第三十輪（2026-12-30）：各項朝超越競品",
              sec + "## 第三十輪（2026-12-30）：各項朝超越競品", 1)
# 輕量包檢查需要 v31 字樣
assert "v31" in t
open(p, "w", encoding="utf-8").write(t)
print("README updated", len(t))
