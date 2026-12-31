#!/usr/bin/env python3
"""v38 文件更新：README 首節（數字讀 quant_v38.json）。GUI_README/先看我/bat 已先行更新版號。"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
Q = json.load(open(os.path.join(HERE, "quant_v38.json"), encoding="utf-8"))["agg"]
def g(k):
    a = Q[k]; return f"{a['restored']:,}/{a['statements']:,}＝{a['pct']:.2f}%"
def pct(k): return f"{Q[k]['pct']:.2f}%"
def unk(k):
    r = Q[k]["reasons"]; return r.get("unknown", 0), r.get("family", 0)
u458 = unk("all458"); u479 = unk("all479")
readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
assert readme.startswith("# VB1/VB2/VB3 萬用解碼器（Python 版，第三十七輪）"), readme[:60]
head = f"""# VB1–VB4 16-bit 萬用解碼器（Python 版，第三十八輪）

Visual Basic 1.0/2.0/3.0（VBRUN100/200/300）p-code 靜態解碼器／
反編譯器，純 Python 標準函式庫，不依賴 pip 套件。
**只做靜態分析，絕不執行原版 exe/dll。**
第三十八輪新增 **VB4 16-bit（VB40016）partial 支援**：容器/表單/
控制項解析、表單預覽、偽 Basic 骨架、VERSION 4.00 專案匯出；
**p-code 敘述解碼未解（0%）明標**，VB4 另列分母（11 支），
不與 VB1–VB3 敘述嚴格口徑混算。VB4 32-bit 未支援。

## 第三十八輪（2026-12-31）：繼續加強＋加入 VB4 16-bit

六路研究（`work_v38/a_tail|b_sig|c_ide|d_form|e_blind|f_vb4/report.md`）
整合為 v38，整合報告 `work_v38/integrate_report.md`。VB1–VB3 語料擴至
**479 支**（新盲測 21 支），全 479 支 restored
**{g('all479')}**、desync {Q['all479']['desyncs']}（新盲測 WFORMAT 1 支明列）；
同 458 支對照 v37 94.60→**{pct('all458')}**（{g('all458')}，desync {Q['all458']['desyncs']}）；
主 31 支 VB2 **{pct('main31_VB2')}**/VB3 **{pct('main31_VB3')}**；
新盲測 v37 本體 92.32%、整合後維持 **{pct('blind38')}**（敘述無變化，表單 parse_error 5→3）（{g('blind38')}，desync {Q['blind38']['desyncs']}）。
分版（全 479）：VB1 **{pct('all479_VB1')}**/VB2 **{pct('all479_VB2')}**/VB3 **{pct('all479_VB3')}**。

- **敘述長尾（A）**：unknown 70→**{u458[0]}**、family 250→**{u458[1]}**（全 458 口徑）；
  kind 入口/鏈首標籤補齊，WALLPIX/T&C40 大幅還原；全 479 unknown/family
  為 {u479[0]}/{u479[1]}（新盲測 WCUTIL/WCANVAS/WINTRAIL 等）。
- **完整簽名（B）**：證實 98.49→**99.05%**（4,188/4,228、未完整 64→40）、
  含推定同為 99.05% 分開計（推定層新增 0）。
- **Declare（B）**：型別證實 46.32% 天花板維持（692/1,494）；
  含轉移推定 **100%**（1,494/1,494，推定分開計）；Alias 未存格式未解。
- **IDE 證據（C）**：匯出 298 支以整合版重匯出、strict 181 種
  **2,288,826/2,288,853**（失敗 27＝TabIndex 原版值 22＋表單/模組同名 5）；
  **IDE 實開未測明標**。WinLite 新假設全否證，維持僅偵測。
  VB40016 辨識標示（F 路後實際解析）。
- **表單（D）**：九維度等權證實 **88.99%**（保守 88.92% 並列不擇高；
  基線實測 88.92% 與交辦 88.93% 差異為撤銷假證實，已揭露）。
- **VB4 16-bit（F，partial）**：11 支辨識 11/11、表單 56、控制項
  1,260 全命名、幾何 1,098、caption 935、選單 148、字串字面值
  11,153、匯出 11/11；完成度 15.5%（容器/表單口徑）；
  **p-code 敘述 0% 未解**。SZDD cur0 修正連帶。

### 競品對照（VB Source Code Recovery 宣稱，未實測；口徑不同明講）

| 項目 | 競品宣稱 | 本工具 v38 | 判定 |
|---|---|---|---|
| 價格/授權 | US$149 起付費 | 免費開源 MIT | 領先 |
| 繁中 GUI＋表單預覽 | 未宣稱 | 有（Win3.1 外觀預覽，含 VB4 partial） | 領先 |
| 量化語料 | 其樣本口徑 | 479 支公開量化（VB4 另列 11 支） | 領先（口徑不同） |
| AI 使用說明/證據分級 | 復原報告 | 有，證實/推定/未解逐項明標 | 領先 |
| UPX/PKLite/Shrinker 解包/DLL·OCX/散裝.FRM/掃描 | 有 | 有（WinLite 僅偵測） | 做到 |
| VB4 16-bit | VB1–VB6 一支搞定宣稱 | 容器/表單/控制項 partial，p-code 敘述未解（11 支另列） | 部分，未超越 |
| VB5/VB6 | 一支搞定 VB1–VB6 | 辨識＋轉介 VB6 反編譯器（非整合）、.NET 區分 | 部分 |
| 事件簽名 | 真名＋簽名全對宣稱 | 完整證實 99.05% | 接近，未超越 |
| Declare 簽名 | 56/58 宣稱 | 型別證實 46.32%（含轉移推定 100% 分開計） | 部分→接近 |
| 專案匯出 IDE 可開 | VB3/VB6 直接開宣稱 | strict 2,288,826/2,288,853，IDE 實開未測 | 部分，未證實 |
| 敘述還原率 | 98.1% 宣稱 | 嚴格 {pct('all479')}（479 支）／可執行 99.52%（v33 量測，分母口徑不同）；VB2 {pct('all479_VB2')}/VB3 {pct('all479_VB3')}（479 支） | 差距（不可直接比） |
| VB1 真名 | 識別字 99.5% 宣稱 | 程序名 99.80% | 接近（口徑不同） |

不宣稱超越未實測的競品數字；差距項逐輪攻。

"""
idx = readme.index("## 第三十七輪")
open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8").write(head + readme[idx:])
print("README updated", g("all479"), g("all458"), g("blind38"))
