#!/usr/bin/env python3
import re
p = "work_v35/publish_v35.py"
s = open(p, encoding="utf-8").read()
R = [
 ("work_v34/repo", "work_v35/repo"),
 ("vb1-decoder-v34.zip", "vb1-decoder-v35.zip"),
 ("vb1-decoder-v34-輕量.zip", "vb1-decoder-v35-輕量.zip"),
 ("publish_v34.log", "publish_v35.log"),
 ("upload_v34.log", "upload_v35.log"),
 ("quant_v34.log", "quant_v35.log"),
 ('"quant_v34.json"', '"quant_v35.json"'),
 ('assert Q["all395"]["samples"] == 395 and Q["all374"]["desyncs"] == 0',
  'assert Q["all416"]["samples"] == 416 and Q["all416"]["desyncs"] == 0'),
 ('os.path.join(HERE, "d_blind/sources.json")',
  'os.path.join(HERE, "e_blind/sources.json")'),
 ('assert "v33" in old', 'assert "v34" in old'),
]
for a, b in R:
    assert a in s, a
    s = s.replace(a, b)

shots = """shots = [('137_gui_formpreview_timebill_vb1_v35.png','formpreview-timebill-vb1-v35.png'),('138_gui_formpreview_slm2_vb1_v35.png','formpreview-slm2-vb1-v35.png'),('139_gui_formpreview_vampire_vb2_v35.png','formpreview-vampire-vb2-v35.png'),('140_gui_formpreview_mp1_vb2_v35.png','formpreview-mp1-vb2-v35.png'),('141_gui_formpreview_winlabel_vb3_v35.png','formpreview-winlabel-vb3-v35.png'),('142_gui_formpreview_phonebas_vb3_v35.png','formpreview-phonebas-vb3-v35.png'),('143_gui_pseudo_basic_timebill_v35.png','pseudo-basic-timebill-v35.png'),('144_gui_pseudo_basic_winlabel_v35.png','pseudo-basic-winlabel-v35.png')]"""
s = re.sub(r"shots = \[.*?\]\n", shots + "\n", s, count=1)
# 研究檔排除補 exports_integrated/pkg_integrated
s = s.replace('not d.startswith(("backup","pkg_","exports","report_cache","tools_upx"))',
              'not d.startswith(("backup","pkg_","exports","report_cache","tools_upx")) and d not in ("exports_integrated","pkg_integrated")')

# HTML 內文逐項更新
H = [
 ("萬用解碼器 v34 —", "萬用解碼器 v35 —"),
 ("395 支真樣本語料偽 Basic restored {pct('all374')}、desync 0，完整簽名證實 94.73%（含推定 97.80%）、Declare 含推定 100%、匯出 strict 檢查 1,464,727 項、敘述嚴格 94.45%／可執行 99.52%（v33 量測）（第三十四輪）",
  "416 支真樣本語料偽 Basic restored {pct('all416')}、desync 0，完整簽名證實 96.36%（含推定 97.92%）、Declare 含推定 99.93%、匯出 strict 檢查 1,892,527 項、敘述嚴格 94.36%／可執行 99.52%（v33 量測）（第三十五輪）"),
 ("第三十四輪 v34：395 支語料", "第三十五輪 v35：416 支語料"),
 ("下載輕量包 v34", "下載輕量包 v35"),
 ("下載完整包 v34", "下載完整包 v35"),
 ("<b>395 支</b><span>真樣本語料（VB1 131/VB2 130/VB3 134）</span>",
  "<b>416 支</b><span>真樣本語料（VB1 138/VB2 137/VB3 141）</span>"),
 ("<b>{pct('all395')}</b><span>全 395 支偽 Basic restored（嚴格口徑）</span>",
  "<b>{pct('all416')}</b><span>全 416 支偽 Basic restored（嚴格口徑）</span>"),
 ("<b>{pct('all374')}</b><span>全 374 支 restored（v33 94.37%）</span>",
  "<b>{pct('all395')}</b><span>全 395 支 restored（v34 94.45%）</span>"),
 ("第三十四輪call_indirect 93→0、完整簽名證實 94.73%（含推定 97.80% 分開計）",
  "第三十五輪unknown/family 130/38→0、完整簽名證實 96.36%（含推定 97.92% 分開計）、TIMEBILL desync 根因修復"),
 ("九維度等權證實 88.81%（保守口徑 88.19% 兩口徑並列不擇高）",
  "九維度等權證實 88.88%（保守口徑 88.83% 兩口徑並列不擇高）"),
 ("匯出 strict 檢查 1,464,706/1,464,727（235 支、157 種）；WinLite 新假設全否證維持僅偵測；VB5/VB6 辨識轉介 VB6 反編譯器",
  "匯出 strict 檢查 1,892,499/1,892,527（256 支、159 種）；WinLite 新假設全否證維持僅偵測；VB5/VB6 辨識轉介 VB6 反編譯器、VB4/.NET 區分"),
 ("標題含版號 v34", "標題含版號 v35"),
 ("<h2><span class=\"no\">02</span>第三十四輪畫面", "<h2><span class=\"no\">02</span>第三十五輪畫面"),
 ("萬用解碼器 v34（第三十四輪）」）。Windows", "萬用解碼器 v35（第三十五輪）」）。Windows"),
 ("量化對照（v33 → v34）", "量化對照（v34 → v35）"),
 ("完整簽名證實 94.63→94.73%、Declare 含推定 99.87→100%（剩 0）、strict 1,464,706/1,464,727（235 支、IDE 實開未測）、call_indirect 93→0",
  "完整簽名證實 94.73→96.36%、Declare 含推定 100→99.93%（剩 1 支、推定衝突揭露）、strict 1,892,499/1,892,527（256 支、IDE 實開未測）、unknown/family 130/38→0（全 395）"),
 ("<th>v33 restored</th><th>v34 restored</th>", "<th>v34 restored</th><th>v35 restored</th>"),
 ("<tr><td>全 374 支</td><td>588,191/623,274＝94.37%</td><td class=\"ok\">{g('all374')}</td><td>0</td></tr>",
  "<tr><td>全 395 支</td><td>619,356/655,763＝94.45%</td><td class=\"ok\">{g('all395')}</td><td>0</td></tr>"),
 ("<td>94.63%</td><td class=\"ok\">4,005/4,228＝94.73%（含推定 97.80% 分開計）</td>",
  "<td>94.73%</td><td class=\"ok\">4,074/4,228＝96.36%（含推定 97.92% 分開計）</td>"),
 ("<td>99.80% / 99.94%</td>", "<td>99.80% / 99.97%</td>"),
 ("<tr><td>新盲測 21 支</td><td>91.25%（v33 本體）</td><td class=\"ok\">{g('blind34')}</td><td>0</td></tr>",
  "<tr><td>新盲測 21 支</td><td>91.11%（v34 本體，desync 1）</td><td class=\"ok\">{g('blind35')}</td><td>0</td></tr>"),
 ("<tr><td>全 395 支</td><td>—</td><td class=\"ok\">{g('all395')}</td><td>0</td></tr>",
  "<tr><td>全 416 支</td><td>—</td><td class=\"ok\">{g('all416')}</td><td>0</td></tr>"),
 ("<h2><span class=\"no\">04</span>395 支樣本語料</h2>",
  "<h2><span class=\"no\">04</span>416 支樣本語料</h2>"),
 ("主語料 31 支＋歷輪盲測 343 支（合計 374）＋第三十四輪新盲測 21 支（VB1 7/VB2 7/VB3 7）＝395 支",
  "主語料 31 支＋歷輪盲測 364 支（合計 395）＋第三十五輪新盲測 21 支（VB1 7/VB2 7/VB3 7）＝416 支"),
 ("我方為第三十四輪實測", "我方為第三十五輪實測"),
 ("work_v34/integrate_report.md", "work_v35/integrate_report.md"),
 ("<th>我方 v34 實測</th>", "<th>我方 v35 實測</th>"),
 ("VB5/VB6 辨識後轉介張書維 VB6 反編譯器（非整合）",
  "VB5/VB6 辨識後轉介張書維 VB6 反編譯器（非整合）、VB4/.NET 區分"),
 ("完整簽名證實 94.73%（含推定 97.80% 分開計）</td><td>接近</td>",
  "完整簽名證實 96.36%（含推定 97.92% 分開計）</td><td>接近</td>"),
 ("235 支、strict 1,464,706/1,464,727；IDE 實開未測",
  "256 支、strict 1,892,499/1,892,527；IDE 實開未測"),
 ("全395 嚴格口徑 {pct('all395')}／可執行口徑 99.52%（v33 量測，分母口徑不同，競品分母未知不宣稱超越）；VB2 99.43%/VB3 99.46%",
  "全416 嚴格口徑 {pct('all416')}／可執行口徑 99.52%（v33 量測，分母口徑不同，競品分母未知不宣稱超越）；VB2 99.42%/VB3 99.46%"),
 ("VB2/3 型別完整證實 46.32%（含轉移推定 100% 分開計，剩 0 支）",
  "VB2/3 型別完整證實 46.32%（含轉移推定 99.93% 分開計，剩 1 支）"),
 ("395 支語料量化公開", "416 支語料量化公開"),
 ("萬用解碼器 v34（第三十四輪）」，按", "萬用解碼器 v35（第三十五輪）」，按"),
 ("萬用解碼器 v34（第三十四輪）· MIT", "萬用解碼器 v35（第三十五輪）· MIT"),
]
for a, b in H:
    assert a in s, a
    s = s.replace(a, b)

# 截圖 figures 整段替換
figs = """    <figure><img src="screenshots/formpreview-timebill-vb1-v35.png" alt="TIMEBILL 表單預覽"><figcaption>TIMEBILL 表單預覽（新盲測 VB1，desync 修復）</figcaption></figure>
    <figure><img src="screenshots/formpreview-slm2-vb1-v35.png" alt="SLM2 表單預覽"><figcaption>SLM2 表單預覽（新盲測 VB1）</figcaption></figure>
    <figure><img src="screenshots/formpreview-vampire-vb2-v35.png" alt="VAMPIRE 表單預覽"><figcaption>VAMPIRE 表單預覽（新盲測 VB2）</figcaption></figure>
    <figure><img src="screenshots/formpreview-mp1-vb2-v35.png" alt="MP1 表單預覽"><figcaption>MP1 表單預覽（新盲測 VB2）</figcaption></figure>
    <figure><img src="screenshots/formpreview-winlabel-vb3-v35.png" alt="WINLABEL 表單預覽"><figcaption>WINLABEL fm_sheet 表單預覽（新盲測 VB3）</figcaption></figure>
    <figure><img src="screenshots/formpreview-phonebas-vb3-v35.png" alt="phonebas 表單預覽"><figcaption>phonebas 表單預覽（新盲測 VB3）</figcaption></figure>
    <figure><img src="screenshots/pseudo-basic-timebill-v35.png" alt="偽 Basic"><figcaption>TIMEBILL 偽 Basic</figcaption></figure>
    <figure><img src="screenshots/pseudo-basic-winlabel-v35.png" alt="偽 Basic"><figcaption>WINLABEL 偽 Basic</figcaption></figure>"""
s = re.sub(r'    <figure><img src="screenshots/formpreview-mbview.*?\n(?:.*\n)*?    <figure><img src="screenshots/pseudo-basic-povcad-v34\.png".*?</figure>',
           figs, s, count=1)
assert "timebill-vb1-v35" in s 

# repo README 段
M = [
 ("反編譯器）v34\n", "反編譯器）v35\n"),
 ("第三十四輪（2026-12-31）：繼續加強不如競品項目，五路研究整合\n（敘述長尾、完整簽名/Declare、IDE/WinLite/轉介、盲測、表單），\n語料擴至 **395 支**；全 395 支偽 Basic restored\n**{g('all395')}**、desync 0；全 374 支 94.37→**{pct('all374')}**；",
  "第三十五輪（2026-12-31）：繼續加強不如競品項目，五路研究整合\n（敘述長尾、完整簽名/Declare、IDE/WinLite/轉介、表單、盲測），\n語料擴至 **416 支**；全 416 支偽 Basic restored\n**{g('all416')}**、desync 0；全 395 支 94.45→**{pct('all395')}**；"),
 ("完整簽名證實 94.73%（含推定 97.80% 分開計）、敘述嚴格 94.45%／可執行 99.52%（v33 量測）；\nDeclare 型別完整證實 46.32%（含轉移推定 100% 分開計）；\nstrict 1,464,706/1,464,727（IDE 實開未測）。",
  "完整簽名證實 96.36%（含推定 97.92% 分開計）、敘述嚴格 94.36%／可執行 99.52%（v33 量測）；\nDeclare 型別完整證實 46.32%（含轉移推定 99.93% 分開計）；\nstrict 1,892,499/1,892,527（IDE 實開未測）。"),
 ("GUI＋表單預覽、395 支量化、AI 說明、證據分級；不宣稱超越\n未實測競品，口徑不同明講。詳見\n`vb1_decoder/DECODER_README.md` 第三十四輪與\n`vb1_decoder/work_v35/integrate_report.md`。",
  "GUI＋表單預覽、416 支量化、AI 說明、證據分級；不宣稱超越\n未實測競品，口徑不同明講。詳見\n`vb1_decoder/DECODER_README.md` 第三十五輪與\n`vb1_decoder/work_v35/integrate_report.md`。"),
 ("確認視窗標題含「v34（第三十四輪）」", "確認視窗標題含「v35（第三十五輪）」"),
 ("## 畫面（第三十四輪，逐張分開）", "## 畫面（第三十五輪，逐張分開）"),
 ("MB-VIEW 表單預覽（新盲測 VB1）：\n\n![MB-VIEW](screenshots/formpreview-mbview-vb1-v34.png)",
  "TIMEBILL 表單預覽（新盲測 VB1，desync 修復）：\n\n![TIMEBILL](screenshots/formpreview-timebill-vb1-v35.png)"),
 ("POVCAD 表單預覽（新盲測 VB2）：\n\n![POVCAD](screenshots/formpreview-povcad-vb2-v34.png)",
  "VAMPIRE 表單預覽（新盲測 VB2）：\n\n![VAMPIRE](screenshots/formpreview-vampire-vb2-v35.png)"),
 ("WEBMANIA Forms Wizard 表單預覽（新盲測 VB3）：\n\n![WEBMANIA](screenshots/formpreview-webmania-vb3-v34.png)",
  "WINLABEL fm_sheet 表單預覽（新盲測 VB3）：\n\n![WINLABEL](screenshots/formpreview-winlabel-vb3-v35.png)"),
 ("WEBMANIA 偽 Basic：\n\n![偽 Basic](screenshots/pseudo-basic-webmania-v34.png)",
  "TIMEBILL 偽 Basic：\n\n![偽 Basic](screenshots/pseudo-basic-timebill-v35.png)"),
 ("| 組 | v33 | v34 | desync |", "| 組 | v34 | v35 | desync |"),
 ("| 全 374 支 | 94.37% | **{pct('all374')}** | 0 |",
  "| 全 395 支 | 94.45% | **{pct('all395')}** | 0 |"),
 ("| 主 31 VB2/VB3 | 99.80% / 99.94% |", "| 主 31 VB2/VB3 | 99.80% / 99.97% |"),
 ("| 完整簽名（證實） | 94.63% | **94.73%**（含推定 97.80% 分開計） | 0 |",
  "| 完整簽名（證實） | 94.73% | **96.36%**（含推定 97.92% 分開計） | 0 |"),
 ("| 新盲測 21 支 | 91.25%（v33 本體） | **{pct('blind34')}** | 0 |",
  "| 新盲測 21 支 | 91.11%（v34 本體，desync 1） | **{pct('blind35')}** | 0 |"),
 ("| 全 395 支 | — | **{pct('all395')}** | 0 |",
  "| 全 416 支 | — | **{pct('all416')}** | 0 |"),
 ("Declare 型別完整證實 46.32%（含轉移推定 100% 分開計）、\n匯出 strict 1,464,706/1,464,727（IDE 實開未測）。",
  "Declare 型別完整證實 46.32%（含轉移推定 99.93% 分開計）、\n匯出 strict 1,892,499/1,892,527（IDE 實開未測）。"),
]
for a, b in M:
    assert a in s, a
    s = s.replace(a, b)

open(p, "w", encoding="utf-8").write(s)
print("publish edited")
