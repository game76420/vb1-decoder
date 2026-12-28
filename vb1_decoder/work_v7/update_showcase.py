#!/usr/bin/env python3
"""更新展示頁 index.html 與 repo README.md 到第七輪（/tmp/vb7gh/）。"""
import hashlib, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = json.load(open(os.path.join(ROOT, "work_v7/stats_v7.json")))
zip_path = os.path.join(ROOT, "vb1-decoder-v7.zip")
zip_bytes = os.path.getsize(zip_path)
zip_sha = hashlib.sha256(open(zip_path, "rb").read()).hexdigest()

# ---- index.html ----
p = "/tmp/vb7gh/index.html"
s = open(p, encoding="utf-8").read()
def rep(a, b):
    global s
    assert a in s, a[:80]
    s = s.replace(a, b, 1)

rep("第六輪支援 VB1/VB2/VB3", "第七輪：描述子身分／真呼叫／事件命名")
rep('<a class="btn btn-src" href="vb1-decoder-v6.zip">下載第六輪 ZIP（1.2 MB）</a>',
    f'<a class="btn btn-src" href="vb1-decoder-v7.zip">下載第七輪 ZIP（{zip_bytes/1048576:.1f} MB）</a>')
rep('<div class="stat"><b>69.8–73.4%</b><span>VB2 8 支樣本完成度</span></div>',
    '<div class="stat"><b>89.2–97.1%</b><span>VB2 8 支完成度（第七輪口徑）</span></div>')
rep('<div class="stat"><b>59.8–72.9%</b><span>VB3 8 支樣本完成度</span></div>',
    '<div class="stat"><b>82.0–98.9%</b><span>VB3 8 支完成度（第七輪口徑）</span></div>')
rep("第六輪新增 VB2/VB3 解碼（GUI 實跑截圖，分開呈現）：",
    "第七輪 VB2/VB3 解碼（GUI 實跑截圖，分開呈現；程序樹顯示事件名）：")
rep('<figure><img src="screenshots/gui-vb2.png" alt="GUI 解碼 VB2 Ball Climber"><figcaption>VB2：Ball Climber 完成度 72.5%</figcaption></figure>',
    '<figure><img src="screenshots/gui-vb2-v7.png" alt="GUI 解碼 VB2 Ball Climber"><figcaption>VB2：Ball Climber 92.0%，Command1_Click 等事件名</figcaption></figure>')
rep('<figure><img src="screenshots/gui-vb3.png" alt="GUI 解碼 VB3 SWATM"><figcaption>VB3：SWATM 完成度 63.8%</figcaption></figure>',
    '<figure><img src="screenshots/gui-vb3-v7.png" alt="GUI VB3 表單 Declare 分頁"><figcaption>VB3：Noisy 表單/Declare 分頁（caption/幾何/事件參照）</figcaption></figure>')
rep("VB2/VB3 為第六輪新增：整合前盲測完成度全 0.0%（正確拒絕），下表為第六輪實測。",
    "VB2/VB3 第六輪新增、第七輪修正口徑：描述子計身分對應（真名另報）、"
    "呼叫分母改真呼叫（第六輪 VB3 分母誤把陣列存取當呼叫），下表為"
    "第六輪→第七輪逐支對照，完成度不可直接比大小（見下方口徑說明）。")
rep("VB2／VB3 16 支樣本（程序切分 VB2 410/410、VB3 664/664，失步皆 0；精確語意 VB2 92.50%／含家族 99.32%、VB3 95.46%）：",
    "VB2／VB3 16 支樣本（程序切分 VB2 410/410、VB3 664/664，失步皆 0；"
    "精確語意 VB2 92.50%／含家族 99.32%、VB3 95.49%；描述子身分"
    " 34,958/35,093、真名 163/35,093；真呼叫 VB2 442/568、VB3 1,082/1,211）：")
# 換 VB2/VB3 表格
start = s.index("<tr><th>樣本</th><th>版</th><th>盲測</th>")
end = s.index("</table></div>", start)
trs = ["<tr><th>樣本</th><th>版</th><th>第六輪</th><th>第七輪</th>"
       "<th>程序</th><th>token</th><th>精確語意</th><th>描述子身分（真名）</th>"
       "<th>真呼叫</th><th>偽 Basic</th></tr>"]
for r in rows:
    t = r["totals"]
    trs.append(
        f"<tr><td>{r['title']}</td><td>VB{r['ver']}</td><td>{r['v6']:.1f}%</td>"
        f"<td class=\"ok\">{r['v7']:.1f}%</td><td>{t['procs_ok']}/{t['procs']}</td>"
        f"<td>{t['tokens']:,}</td><td>{100*t['precise']/t['tokens']:.1f}%</td>"
        f"<td>{t['slot_identity']:,}/{t['slot_ops']:,}（{t['slot_true_named']}）</td>"
        f"<td>{t['calls_named']}/{t['calls']}</td>"
        f"<td>{t['pseudo_restored']:,}/{t['pseudo_statements']:,}</td></tr>")
s = s[:start] + "\n    ".join(trs) + "\n  " + s[end:]
rep("""    誠實邊界：VB2/VB3 的程序名／變數名本體不在 exe 內，<b>程序名直接還原 0%</b>（VB2 0/410、VB3 0/664），顯示名為模組+序號推定並明標；描述子對應 0%、VB3 呼叫對應 0%、Declare 記錄格式未解只列字串。完成度約 60–73% 主要被命名元件與偽 Basic partial 拉低，不宣稱與 VB1 100.0% 同等還原。分母定義見 README。""",
    """    口徑修正與誠實邊界：第七輪描述子元件計<b>身分對應</b>（穩定 id 命名，34,958/35,093）並另報<b>真名對應</b>（163/35,093）；呼叫分母改真呼叫家族（第六輪 VB3 10,161 分母實為陣列存取、誤分類）。VB2/VB3 程序名／變數名本體不在 exe 內，<b>直接還原仍 0%</b>；事件處理器 209 筆以「控制項真名_事件推定名」命名（參照證實、事件名推定），其餘模組+序號推定。完成度跳升主要來自口徑修正與偽 Basic 角色修正，不代表原名還原跳升。分母定義見 README 第七輪。""")
rep('<a class="btn btn-play" href="vb1-decoder-v6.zip">下載第六輪 vb1-decoder-v6.zip</a>',
    '<a class="btn btn-play" href="vb1-decoder-v7.zip">下載第七輪 vb1-decoder-v7.zip</a>')
rep("<span style=\"color:var(--muted)\">1,223,477 B · SHA-256 2506f35d…e7027</span>",
    f"<span style=\"color:var(--muted)\">{zip_bytes:,} B · SHA-256 {zip_sha[:8]}…{zip_sha[-4:]}</span>")
rep("證據邊界：VB2/VB3 程序名直接還原 0%、描述子對應 0%、VB3 呼叫對應 0%；",
    "證據邊界：VB2/VB3 程序名直接還原 0%、描述子真名對應 163/35,093（身分對應另計）、間接呼叫 slot 未對應；")
rep("VB1/VB2/VB3 萬用解碼器（第六輪）", "VB1/VB2/VB3 萬用解碼器（第七輪）")
open(p, "w", encoding="utf-8").write(s)
print("index ok", len(s))

# ---- repo README.md ----
p = "/tmp/vb7gh/README.md"
s = open(p, encoding="utf-8").read()
def rep2(a, b):
    global s
    assert a in s, a[:80]
    s = s.replace(a, b, 1)
rep2("常數表、符號表與完成度報告。第六輪（2026-12-28）新增\nVB2/VB3 支援，VB1 11 支樣本回歸維持全 100.0%。",
     "常數表、符號表與完成度報告。第六輪新增 VB2/VB3 支援，\n第七輪（2026-12-28）修正描述子身分/真呼叫口徑、事件命名與\n偽 Basic 角色，VB1 11 支樣本回歸維持全 100.0%。")
rep2("""**下載第六輪**：[vb1-decoder-v6.zip](vb1-decoder-v6.zip)
（1,223,477 B，SHA-256
`2506f35d7e9a96130e1680c14f03f1628d2eef649f91d9afed50cfeee1ce7027`）""",
     f"""**下載第七輪**：[vb1-decoder-v7.zip](vb1-decoder-v7.zip)
（{zip_bytes:,} B，SHA-256
`{zip_sha}`）""")
rep2("| VB2 | VBRUN200 | vbrun200.dll | seg3 描述子 + seg4 起 code segment；表單 RCDATA `FF CC 2B 00` id3 起成對 | 139 條精確 + 家族分類 | 8 支 69.8–73.4% |",
     "| VB2 | VBRUN200 | vbrun200.dll | seg3 描述子 + seg4 起 code segment；表單 RCDATA `FF CC 2B 00` id3 起成對 | 139 條精確 + 家族分類 | 8 支 89.2–97.1%（第七輪口徑） |")
rep2("| VB3 | VBRUN300 | vbrun300.dll | 同 VB2 骨架；表單 RCDATA `FF CC 2C 00` id4 起成對（id 跳過 3、id0 幻影項） | 136 條精確 | 8 支 59.8–72.9% |",
     "| VB3 | VBRUN300 | vbrun300.dll | 同 VB2 骨架；表單 RCDATA `FF CC 2C 00` id4 起成對（id 跳過 3、id0 幻影項） | 137 條精確 | 8 支 82.0–98.9%（第七輪口徑） |")
rep2("""VB2 樣本（Ball Climber）GUI 解碼：

![GUI VB2](screenshots/gui-vb2.png)

VB3 樣本（SWATM）GUI 解碼：

![GUI VB3](screenshots/gui-vb3.png)""",
     """VB2 樣本（Ball Climber）GUI 解碼（第七輪，程序樹顯示事件名）：

![GUI VB2](screenshots/gui-vb2-v7.png)

VB3 樣本（Noisy Video Poker）表單/Declare 分頁（第七輪）：

![GUI VB3](screenshots/gui-vb3-v7.png)""")
# VB2/VB3 完成度表換第七輪
start = s.index("### VB2／VB3（各 8 支真樣本")
end = s.index("## 誠實邊界", start)
lines = ["### VB2／VB3（各 8 支真樣本，第六輪 → 第七輪）", "",
         "第七輪口徑修正：描述子計身分對應（真名另報）、呼叫分母改真呼叫"
         "（第六輪 VB3 分母 10,161 誤把陣列存取當呼叫），完成度不可與"
         "第六輪直接比大小；程序名直接還原仍 0%。詳見 "
         "`vb1_decoder/DECODER_README.md` 第七輪。", "",
         "| 樣本 | 版 | 第六輪 | 第七輪 | 程序 | token | 精確語意 | 家族 | 描述子身分（真名） | 真呼叫 | 偽 Basic |",
         "|---|---|---:|---:|---|---:|---:|---:|---|---|---|"]
for r in rows:
    t = r["totals"]
    lines.append(
        f"| {r['title']} | VB{r['ver']} | {r['v6']:.1f}% | **{r['v7']:.1f}%** "
        f"| {t['procs_ok']}/{t['procs']} | {t['tokens']:,} "
        f"| {100*t['precise']/t['tokens']:.1f}% | {t['family']} "
        f"| {t['slot_identity']:,}/{t['slot_ops']:,}（{t['slot_true_named']}） "
        f"| {t['calls_named']}/{t['calls']} "
        f"| {t['pseudo_restored']:,}/{t['pseudo_statements']:,} |")
lines += ["",
          "合計：VB2 程序 410/410、token 40,701、精確語意 92.50%、含家族 "
          "99.32%、描述子身分 10,394/10,529、真名 163、真呼叫 442/568、"
          "偽 Basic 4,917/6,949、失步 0；VB3 程序 664/664、token 129,855、"
          "精確語意 95.49%、描述子身分 24,564/24,564、真名 0、真呼叫 "
          "1,082/1,211、偽 Basic 14,799/19,051、失步 0。事件參照 382 筆，"
          "209 筆「控制項真名_事件推定名」。新盲測 VB2 GOLF 96.5%、"
          "VB3 BENWARE 三支 87.8–91.1%（`vb1_decoder/work_v7/blind/`）。",
          ""]
s = s[:start] + "\n".join(lines) + "\n" + s[end:]
open(p, "w", encoding="utf-8").write(s)
print("readme ok", len(s))
# 誠實邊界段落提示（人工檢查）
import subprocess
print(subprocess.run(["grep", "-n", "描述子對應 0\\|60–73\\|第六輪", p],
                     capture_output=True, text=True).stdout)
