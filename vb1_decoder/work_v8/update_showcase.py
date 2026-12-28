#!/usr/bin/env python3
"""更新展示頁 index.html 與 repo README.md 到第八輪（/tmp/vb8gh/）。"""
import hashlib, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = json.load(open(os.path.join(ROOT, "work_v8/stats_v8.json")))["vb23"][:16]
v7 = {r["title"]: r for r in json.load(
    open(os.path.join(ROOT, "work_v7/stats_v7.json")))}
zip_path = os.path.join(ROOT, "vb1-decoder-v8.zip")
zip_bytes = os.path.getsize(zip_path)
zip_sha = hashlib.sha256(open(zip_path, "rb").read()).hexdigest()

p = "/tmp/vb8gh/index.html"
s = open(p, encoding="utf-8").read()
def rep(a, b):
    global s
    assert a in s, a[:80]
    s = s.replace(a, b, 1)
rep("VB2 8 支 89.2–97.1%、VB3 8 支 82.0–98.9%（第七輪口徑：描述子身分/真呼叫，程序名直接還原 0% 誠實揭露）",
    "VB2 8 支 90.1–98.0%、VB3 8 支 86.9–99.5%（第八輪偽 Basic 深挖：VB2 restored 75.9%、VB3 84.5%，程序名直接還原 0% 誠實揭露）")
rep("第七輪：描述子身分／真呼叫／事件命名", "第八輪：偽 Basic 還原率深挖")
rep('<a class="btn btn-src" href="vb1-decoder-v7.zip">下載第七輪 ZIP（1.7 MB）</a>',
    f'<a class="btn btn-src" href="vb1-decoder-v8.zip">下載第八輪 ZIP（{zip_bytes/1048576:.1f} MB）</a>')
rep('<div class="stat"><b>89.2–97.1%</b><span>VB2 8 支完成度（第七輪口徑）</span></div>',
    '<div class="stat"><b>90.1–98.0%</b><span>VB2 8 支完成度（第八輪）</span></div>')
rep('<div class="stat"><b>82.0–98.9%</b><span>VB3 8 支完成度（第七輪口徑）</span></div>',
    '<div class="stat"><b>86.9–99.5%</b><span>VB3 8 支完成度（第八輪）</span></div>')
rep("第七輪 VB2/VB3 解碼（GUI 實跑截圖，分開呈現；程序樹顯示事件名）：",
    "第八輪 VB2/VB3 偽 Basic 分頁（GUI 實跑截圖，分開呈現）：")
s = re.sub(r'<figure><img src="screenshots/gui-vb2-v7\.png".*?</figure>',
    '<figure><img src="screenshots/gui-vb2-v8.png" alt="GUI VB2 偽 Basic"><figcaption>VB2：Hangem 98.0%，偽 Basic 含字串串接 &amp; 與屬性賦值</figcaption></figure>', s, count=1)
s = re.sub(r'<figure><img src="screenshots/gui-vb3-v7\.png".*?</figure>',
    '<figure><img src="screenshots/gui-vb3-v8.png" alt="GUI VB3 偽 Basic"><figcaption>VB3：BCRYP 99.5%，偽 Basic restored 5,108/5,249</figcaption></figure>', s, count=1)
rep("下表為第六輪→第七輪逐支對照，完成度不可直接比大小（見下方口徑說明）。",
    "下表為第七輪→第八輪逐支對照；第八輪專攻偽 Basic（runtime dispatch id 定案 &amp;/Chr$/Mid$、Variant 運算子表、參照載入族），描述子分母因新 LOAD/STORE 標籤擴大一處口徑變化。")
start = s.index("<tr><th>樣本</th><th>版</th><th>第六輪</th>")
end = s.index("</table></div>", start)
trs = ["<tr><th>樣本</th><th>版</th><th>第七輪</th><th>第八輪</th>"
       "<th>偽 Basic 第七輪</th><th>偽 Basic 第八輪</th></tr>"]
for r in rows:
    o = v7[r["title"]]["totals"]
    trs.append(f"<tr><td>{r['title']}</td><td>VB{r['ver']}</td>"
        f"<td>{v7[r['title']]['v7']:.1f}%</td><td class=\"ok\">{r['percent']:.1f}%</td>"
        f"<td>{o['pseudo_restored']:,}/{o['pseudo_statements']:,}</td>"
        f"<td>{r['restored']:,}/{r['statements']:,}</td></tr>")
s = s[:start] + "\n    ".join(trs) + "\n  " + s[end:]
rep('<a class="btn btn-play" href="vb1-decoder-v7.zip">下載第七輪 vb1-decoder-v7.zip</a>',
    '<a class="btn btn-play" href="vb1-decoder-v8.zip">下載第八輪 vb1-decoder-v8.zip</a>')
s = re.sub(r"<span style=\"color:var\(--muted\)\">[\d,]+ B · SHA-256 [0-9a-f…]+</span>",
    f"<span style=\"color:var(--muted)\">{zip_bytes:,} B · SHA-256 {zip_sha[:8]}…{zip_sha[-4:]}</span>", s, count=1)
rep("VB1/VB2/VB3 萬用解碼器（第七輪）", "VB1/VB2/VB3 萬用解碼器（第八輪）")
open(p, "w", encoding="utf-8").write(s)
print("index ok", len(s))

p = "/tmp/vb8gh/README.md"
s = open(p, encoding="utf-8").read()
def rep2(a, b):
    global s
    assert a in s, a[:80]
    s = s.replace(a, b, 1)
rep2("第七輪（2026-12-28）修正描述子身分/真呼叫口徑、事件命名與\n偽 Basic 角色，VB1 11 支樣本回歸維持全 100.0%。",
     "第七輪修正描述子身分/真呼叫口徑與事件命名，第八輪\n（2026-12-28）專攻偽 Basic 還原率（VB2 70.8%→75.9%、\nVB3 77.7%→84.5%），VB1 11 支樣本回歸維持全 100.0%。")
s = re.sub(r"\*\*下載第七輪\*\*：\[vb1-decoder-v7\.zip\]\(vb1-decoder-v7\.zip\)\n（[\d,]+ B，SHA-256\n`[0-9a-f]+`\)",
    f"**下載第八輪**：[vb1-decoder-v8.zip](vb1-decoder-v8.zip)\n（{zip_bytes:,} B，SHA-256\n`{zip_sha}`)", s, count=1)
rep2("8 支 89.2–97.1%（第七輪口徑）", "8 支 90.1–98.0%（第八輪）")
rep2("8 支 82.0–98.9%（第七輪口徑）", "8 支 86.9–99.5%（第八輪）")
rep2("VB2 樣本（Ball Climber）GUI 解碼（第七輪，程序樹顯示事件名）：\n\n![GUI VB2](screenshots/gui-vb2-v7.png)\n\nVB3 樣本（Noisy Video Poker）表單/Declare 分頁（第七輪）：\n\n![GUI VB3](screenshots/gui-vb3-v7.png)",
     "VB2 樣本（Hangem）偽 Basic 分頁（第八輪）：\n\n![GUI VB2](screenshots/gui-vb2-v8.png)\n\nVB3 樣本（BCRYP）偽 Basic 分頁（第八輪）：\n\n![GUI VB3](screenshots/gui-vb3-v8.png)")
start = s.index("### VB2／VB3（各 8 支真樣本")
end = s.index("## 誠實邊界", start)
lines = ["### VB2／VB3（各 8 支真樣本，第七輪 → 第八輪）", "",
    "第八輪專攻偽 Basic：runtime dispatch id 系統定案（&/Chr$/Mid$）、"
    "Variant 運算子表、參照載入族、For Integer、Single 運算/比較，"
    "並修 BOOL_CMP 方向與 SET_PROP operand 丟棄真 bug。描述子分母因"
    "新 LOAD/STORE 標籤擴大一處。程序名直接還原仍 0%。詳見 "
    "`vb1_decoder/DECODER_README.md` 第八輪。", "",
    "| 樣本 | 版 | 第七輪 | 第八輪 | 偽 Basic 第七輪 | 偽 Basic 第八輪 |",
    "|---|---|---:|---:|---|---|"]
for r in rows:
    o = v7[r["title"]]["totals"]
    lines.append(f"| {r['title']} | VB{r['ver']} | {v7[r['title']]['v7']:.1f}% "
        f"| **{r['percent']:.1f}%** | {o['pseudo_restored']:,}/{o['pseudo_statements']:,} "
        f"| {r['restored']:,}/{r['statements']:,} |")
lines += ["", "合計 restored：VB2 4,917/6,949（70.8%）→ 5,278/6,949（75.9%）；"
    "VB3 14,799/19,051（77.7%）→ 16,103/19,051（84.5%）。含盲測 20 支 "
    "VB2 76.0%、VB3 84.3%，失步全 0。", ""]
s = s[:start] + "\n".join(lines) + "\n" + s[end:]
open(p, "w", encoding="utf-8").write(s)
print("readme ok", len(s), zip_bytes, zip_sha)
