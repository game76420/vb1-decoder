#!/usr/bin/env python3
"""更新展示頁 index.html 與 repo README.md 到第九輪（/tmp/vb9gh/）。"""
import hashlib, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
stats = json.load(open(os.path.join(ROOT, "work_v9/stats_v9.json")))
rows = [r for r in stats["vb23_per_sample"] if r["origin"] == "known"]
assert len(rows) == 16, len(rows)
TITLES = ["Hangem", "Ball Climber", "Four Seasons", "Double Match",
          "Neural Ned", "Zanti!", "King's Corners", "Icicle Solitaire",
          "Cyberspace Crossword", "Bogle", "Noisy Video Poker",
          "Game of the Amazons", "Accordion Solitaire", "SWATM",
          "WinTriv", "BCRYP"]
zip_path = os.path.join(ROOT, "vb1-decoder-v9.zip")
zip_bytes = os.path.getsize(zip_path)
zip_sha = hashlib.sha256(open(zip_path, "rb").read()).hexdigest()

p = "/tmp/vb9gh/index.html"
s = open(p, encoding="utf-8").read()
def rep(a, b):
    global s
    assert a in s, a[:80]
    s = s.replace(a, b, 1)
rep("VB2 8 支 90.1–98.0%、VB3 8 支 86.9–99.5%（第八輪偽 Basic 深挖：VB2 restored 75.9%、VB3 84.5%，程序名直接還原 0% 誠實揭露）",
    "VB2 8 支 90.3–98.2%、VB3 8 支 87.7–99.5%（第九輪：VB2 restored 76.95%、VB3 85.54%、結構化 If 82.16%，程序名直接還原 0% 誠實揭露）")
rep("第八輪：偽 Basic 還原率深挖", "第九輪：method／間接呼叫／結構化 If")
rep('<a class="btn btn-src" href="vb1-decoder-v8.zip">下載第八輪 ZIP（2.0 MB）</a>',
    f'<a class="btn btn-src" href="vb1-decoder-v9.zip">下載第九輪 ZIP（{zip_bytes/1048576:.1f} MB）</a>')
rep('<div class="stat"><b>90.1–98.0%</b><span>VB2 8 支完成度（第八輪）</span></div>',
    '<div class="stat"><b>90.3–98.2%</b><span>VB2 8 支完成度（第九輪）</span></div>')
rep('<div class="stat"><b>86.9–99.5%</b><span>VB3 8 支完成度（第八輪）</span></div>',
    '<div class="stat"><b>87.7–99.5%</b><span>VB3 8 支完成度（第九輪）</span></div>')
rep("第八輪 VB2/VB3 偽 Basic 分頁（GUI 實跑截圖，分開呈現）：",
    "第九輪 VB2/VB3 偽 Basic 分頁（GUI 實跑截圖，結構化 If/ElseIf 縮排，分開呈現）：")
s = re.sub(r'<figure><img src="screenshots/gui-vb2-v8\.png".*?</figure>',
    '<figure><img src="screenshots/gui-vb2-v9.png" alt="GUI VB2 偽 Basic"><figcaption>VB2：Hangem 98.2%，結構化 If/ElseIf 鏈與縮排</figcaption></figure>', s, count=1)
s = re.sub(r'<figure><img src="screenshots/gui-vb3-v8\.png".*?</figure>',
    '<figure><img src="screenshots/gui-vb3-v9.png" alt="GUI VB3 偽 Basic"><figcaption>VB3：BCRYP 99.5%，結構化 If/ElseIf 鏈</figcaption></figure>', s, count=1)
rep("下表為第七輪→第八輪逐支對照；第八輪專攻偽 Basic（runtime dispatch id 定案 &amp;/Chr$/Mid$、Variant 運算子表、參照載入族），描述子分母因新 LOAD/STORE 標籤擴大一處口徑變化。",
    "下表為第八輪→第九輪逐支對照；第九輪攻 method/間接呼叫（RCDATA id2 模板命中 39/255 渲染真名）、dispatch 字串族（Left$/Right$/String$ 等）、Variant 運算子與結構化 If/Else/ElseIf 第一期（2,745/3,341，82.16%）。含盲測 20 支 restored：VB2 5,463/7,099（76.95%）、VB3 17,664/20,651（85.54%），失步全 0。VB1 三口徑：寬鬆 19,773/19,773（100%）、Strict-A 同分母 14,356/19,773（72.60%）、可執行分母 14,356/15,686（91.52%）——口徑變嚴、非解碼退步。語意人工抽查分層加權可接受 85.6%（第七輪基線 41.2%，點估計、非精確宣稱）。")
start = s.index("<tr><th>樣本</th><th>版</th><th>第七輪</th>")
end = s.index("</table></div>", start)
trs = ["<tr><th>樣本</th><th>版</th><th>第八輪</th><th>第九輪</th>"
       "<th>偽 Basic 第八輪</th><th>偽 Basic 第九輪</th></tr>"]
for title, r in zip(TITLES, rows):
    v8r = r["restored"] - r["delta_restored_vs_v8"]
    trs.append(f"<tr><td>{title}</td><td>VB{r['version']}</td>"
        f"<td>{r['v8_completion']:.1f}%</td><td class=\"ok\">{r['completion']:.1f}%</td>"
        f"<td>{v8r:,}/{r['statements']:,}</td>"
        f"<td>{r['restored']:,}/{r['statements']:,}</td></tr>")
s = s[:start] + "\n    ".join(trs) + "\n  " + s[end:]
rep('<a class="btn btn-play" href="vb1-decoder-v8.zip">下載第八輪 vb1-decoder-v8.zip</a>',
    '<a class="btn btn-play" href="vb1-decoder-v9.zip">下載第九輪 vb1-decoder-v9.zip</a>')
s = re.sub(r"<span style=\"color:var\(--muted\)\">[\d,]+ B · SHA-256 [0-9a-f…]+</span>",
    f"<span style=\"color:var(--muted)\">{zip_bytes:,} B · SHA-256 {zip_sha[:8]}…{zip_sha[-4:]}</span>", s, count=1)
rep("VB1/VB2/VB3 萬用解碼器（第八輪）", "VB1/VB2/VB3 萬用解碼器（第九輪）")
open(p, "w", encoding="utf-8").write(s)
print("index ok", len(s))

p = "/tmp/vb9gh/README.md"
s = open(p, encoding="utf-8").read()
def rep2(a, b):
    global s
    assert a in s, a[:80]
    s = s.replace(a, b, 1)
rep2("第七輪修正描述子身分/真呼叫口徑與事件命名，第八輪\n（2026-12-28）專攻偽 Basic 還原率（VB2 70.8%→75.9%、\nVB3 77.7%→84.5%），VB1 11 支樣本回歸維持全 100.0%。",
     "第七輪修正描述子身分/真呼叫口徑與事件命名，第八輪專攻\n偽 Basic 還原率，第九輪（2026-12-28）攻 method/間接呼叫\n（id2 模板命中 39/255）與結構化 If/Else/ElseIf（82.16%），\nrestored VB2 76.95%、VB3 85.54%；VB1 三口徑 100%/72.60%/\n91.52%（口徑變嚴非退步）。")
s, n = re.subn(r"\*\*下載第[七八]輪\*\*：\[vb1-decoder-v[78]\.zip\]\(vb1-decoder-v[78]\.zip\)\n（[\d,]+ B，SHA-256\n`[0-9a-f]+`）",
    f"**下載第九輪**：[vb1-decoder-v9.zip](vb1-decoder-v9.zip)\n（{zip_bytes:,} B，SHA-256\n`{zip_sha}`)", s, count=1)
assert n == 1, "download line"
rep2("8 支 90.1–98.0%（第八輪）", "8 支 90.3–98.2%（第九輪）")
rep2("8 支 86.9–99.5%（第八輪）", "8 支 87.7–99.5%（第九輪）")
rep2("VB2 樣本（Hangem）偽 Basic 分頁（第八輪）：\n\n![GUI VB2](screenshots/gui-vb2-v8.png)\n\nVB3 樣本（BCRYP）偽 Basic 分頁（第八輪）：\n\n![GUI VB3](screenshots/gui-vb3-v8.png)",
     "VB2 樣本（Hangem）偽 Basic 分頁（第九輪，結構化 If/ElseIf）：\n\n![GUI VB2](screenshots/gui-vb2-v9.png)\n\nVB3 樣本（BCRYP）偽 Basic 分頁（第九輪，結構化 If/ElseIf）：\n\n![GUI VB3](screenshots/gui-vb3-v9.png)")
start = s.index("### VB2／VB3（各 8 支真樣本")
end = s.index("## 誠實邊界", start)
lines = ["### VB2／VB3（各 8 支真樣本，第八輪 → 第九輪）", "",
    "第九輪攻 method 引數模型、間接呼叫 RCDATA id2 模板"
    "（命中 39/255 渲染真名、未命中身分渲染不計 restored）、"
    "dispatch 字串族（Left$/Right$/String$ 等）、Variant "
    "Or/Xor/Eqv/Imp 與比較族、結構化 If/Else/ElseIf 第一期"
    "（2,745/3,341 part，82.16%；VB2 69.38%、VB3 86.43%）。"
    "程序名直接還原仍 0%。VB1 三口徑：寬鬆 100%、Strict-A "
    "同分母 72.60%、可執行分母 91.52%。語意人工抽查分層"
    "加權可接受 85.6%（第七輪基線 41.2%，點估計）。"
    "詳見 `vb1_decoder/DECODER_README.md` 第九輪。", "",
    "| 樣本 | 版 | 第八輪 | 第九輪 | 偽 Basic 第八輪 | 偽 Basic 第九輪 |",
    "|---|---|---:|---:|---|---|"]
for title, r in zip(TITLES, rows):
    v8r = r["restored"] - r["delta_restored_vs_v8"]
    lines.append(f"| {title} | VB{r['version']} | {r['v8_completion']:.1f}% "
        f"| **{r['completion']:.1f}%** | {v8r:,}/{r['statements']:,} "
        f"| {r['restored']:,}/{r['statements']:,} |")
lines += ["", "合計 restored（含盲測 20 支）：VB2 5,397/7,099"
    "（76.02%）→ 5,463/7,099（76.95%）；VB3 17,406/20,651"
    "（84.29%）→ 17,664/20,651（85.54%）。失步全 0。", ""]
s = s[:start] + "\n".join(lines) + "\n" + s[end:]
open(p, "w", encoding="utf-8").write(s)
print("readme ok", len(s), zip_bytes, zip_sha)
