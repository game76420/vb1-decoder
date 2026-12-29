#!/usr/bin/env python3
"""發布 v21 到 repo clone（work_v21/repo）：更新展示頁/README/程式/截圖/zip。
game/ 不動；樣本 exe/runtime/VBX 不複製。"""
import hashlib, json, os, shutil, urllib.parse
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE); REPO=os.path.join(HERE,"repo")
def cp(src,dst):
    os.makedirs(os.path.dirname(dst),exist_ok=True); shutil.copyfile(src,dst); print("cp",os.path.relpath(dst,REPO),os.path.getsize(dst))
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
full=os.path.join(ROOT,"vb1-decoder-v21.zip"); light=os.path.join(ROOT,"vb1-decoder-v21-輕量.zip")
FB,FS=os.path.getsize(full),sha(full); LB,LS=os.path.getsize(light),sha(light)
print("full",FB,FS); print("light",LB,LS)
# 檔案複製
cp(full,os.path.join(REPO,"vb1-decoder-v21.zip"))
cp(light,os.path.join(REPO,"vb1-decoder-v21-輕量.zip"))
cp(os.path.join(ROOT,"LICENSE"),os.path.join(REPO,"LICENSE"))
shots=[("49_gui_formpreview_vb1_v21.png","formpreview-vb1-v21.png"),
("50_gui_formpreview_vb2_v21.png","formpreview-vb2-v21.png"),
("51_gui_formpreview_fontmonster_v21.png","formpreview-fontmonster-v21.png"),
("52_gui_pseudo_basic_v21.png","pseudo-basic-v21.png"),
("53_gui_formpreview_hebrew_vbx_v21.png","formpreview-hebrew-vbx-v21.png"),
("54_gui_formpreview_wincraps_about_v21.png","formpreview-wincraps-about-v21.png")]
for src,dst in shots:
    cp(os.path.join(ROOT,"gui_screenshots",src),os.path.join(REPO,"screenshots",dst))
    cp(os.path.join(ROOT,"gui_screenshots",src),os.path.join(REPO,"vb1_decoder/gui_screenshots",src))
for f in ("vb1_decoder.py","vb1_gui.py","test_decoder.py","test_samples.py","test_gui.py","GUI_README.md","啟動GUI.bat","先看我.txt","LICENSE"):
    cp(os.path.join(ROOT,f),os.path.join(REPO,"vb1_decoder",f))
cp(os.path.join(ROOT,"README.md"),os.path.join(REPO,"vb1_decoder/DECODER_README.md"))
# 研究報告（md/json/py/log，排除樣本與舊副本）
EXC_DIRS={"__pycache__","samples","pkg_v19","pkg_v20","patched","backup_v19","repo"}
EXC_NAMES={"decoder_v19_copy.py","decoder_v20.py","gui_v19_copy.py","gui_v20.py","vb1_decoder_v20a.py"}
for work in ("work_v20","work_v21"):
    for dirpath,dirnames,filenames in os.walk(os.path.join(ROOT,work)):
        dirnames[:]=[d for d in dirnames if d not in EXC_DIRS and not d.startswith("backup")]
        for fn in filenames:
            if fn in EXC_NAMES or fn.lower().endswith((".exe",".dll",".vbx",".pkl",".pyc",".zip",".png")): continue
            full_p=os.path.join(dirpath,fn)
            if os.path.getsize(full_p)>2_000_000: continue
            rel=os.path.relpath(full_p,ROOT)
            cp(full_p,os.path.join(REPO,"vb1_decoder",rel))
# 126 樣本表資料
blind=json.load(open(os.path.join(ROOT,"work_v20/d_blind/sources.json"),encoding="utf-8"))["selected"]
blind_rows="\n".join(f"<tr><td>{s['name']}</td><td>VB{s['vb_version']}</td><td>{s['category']}</td><td>{s['archive_id']}</td><td>{s['exe']}</td></tr>" for s in blind)
light_href=urllib.parse.quote("vb1-decoder-v21-輕量.zip")
old=open(os.path.join(REPO,"index.html"),encoding="utf-8").read()
style=old[old.index("<style>"):old.index("</style>")+len("</style>")]
game_sec=old[old.index('<section><div class="wrap">\n  <h2><span class="no">07</span>'):old.index('<section><div class="wrap">\n  <h2><span class="no">08</span>')]
html=f'''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>VB1/VB2/VB3 萬用解碼器 v21 — Visual Basic 1.0/2.0/3.0 p-code 反編譯器</title>
<meta name="description" content="純 Python 標準函式庫的 VB1/VB2/VB3（VBRUN100/200/300）p-code 靜態解碼器，附繁體中文 GUI 與表單預覽；126 支真樣本語料偽 Basic restored 90.06%、desync 4，主 31 支 VB2 96.70%/VB3 98.75%（第二十一輪），附《老鼠復仇記》HTML 重製版試玩。">
{style}
</head>
<body>
<header>
  <div class="wrap">
    <div class="tag">開源專案 · MIT 授權 · 純 Python 標準函式庫 · 第二十一輪 v21：126 支語料</div>
    <h1>VB1/VB2/VB3 <span class="hl">萬用解碼器</span></h1>
    <p class="sub">Visual Basic 1.0/2.0/3.0（VBRUN100/200/300）p-code 靜態反編譯器。把 Win3.1 時代的 VB 程式解回可讀的偽 Basic、常數表、符號表與表單預覽，附繁體中文 GUI。只做靜態分析，絕不執行原版程式。</p>
    <div class="btns">
      <a class="btn btn-play" href="{light_href}">下載輕量包 v21（{LB/1048576:.2f} MB）</a>
      <a class="btn btn-src" href="vb1-decoder-v21.zip">下載完整包 v21（{FB/1048576:.1f} MB）</a>
      <a class="btn btn-src" href="https://github.com/game76420/vb1-decoder">GitHub 原始碼</a>
      <a class="btn btn-src" href="game/">▶ 試玩《老鼠復仇記》</a>
    </div>
    <div class="stats">
      <div class="stat"><b>126 支</b><span>真樣本語料（VB1 41/VB2 41/VB3 44）</span></div>
      <div class="stat"><b>90.06%</b><span>全語料偽 Basic restored</span></div>
      <div class="stat"><b>96.70%</b><span>主語料 VB2 restored</span></div>
      <div class="stat"><b>98.75%</b><span>主語料 VB3 restored</span></div>
      <div class="stat"><b>4</b><span>全語料 token 失步（desync）</span></div>
      <div class="stat"><b>99.66%</b><span>語意抽查加權可接受（n=210）</span></div>
    </div>
  </div>
</header>

<section><div class="wrap">
  <h2><span class="no">01</span>它做什麼</h2>
  <p class="lead">VB1/VB2/VB3 程式的邏輯編譯成 p-code 藏在 exe 裡，市面上幾乎沒有現成的反編譯工具。本解碼器由 NE import 判定版本、逐 token 解讀 p-code、對照對應 runtime handler 反組譯定案語意，還原接近原始碼的偽 Basic，並解析表單/控制項做 Win3.1 外觀預覽。推定與未解逐項明標，不灌分。</p>
  <div class="grid">
    <div class="card"><h3>偽 Basic 還原</h3><p>If/ElseIf/Else、Select Case、Do/While/For、屬性方法、圖形 Line/Step，逐行附 offset；還原不了的敘述標 partial，不自行補完。</p></div>
    <div class="card"><h3>表單預覽</h3><p>1,068 張表單、23,762 個控制項（126 支語料）：容器樹絕對座標、caption/顏色/字型/圖片、Visible=False 隱藏、乾淨/除錯雙模式。</p></div>
    <div class="card"><h3>繁體中文 GUI</h3><p>開啟 exe 即判版本、自動找 runtime、程序樹點選看偽 Basic、搜尋、匯出報告。標題含版號 v21，防開到舊版。</p></div>
    <div class="card"><h3>給 AI 用</h3><p>CLI 輸出 report.txt/report.json/pseudo_basic.txt 可程式化判讀；README 有「給 AI 的使用說明」節（跑法、判讀、證據分級、口徑）。</p></div>
  </div>
</div></section>

<section><div class="wrap">
  <h2><span class="no">02</span>第二十一輪畫面（GUI 實跑，逐張分開）</h2>
  <p class="lead">截圖為模擬顯示環境（Xvfb，無視窗管理員標題列不入鏡；視窗標題程式驗證「VB1/VB2/VB3 萬用解碼器 v21（第二十一輪）」）。Windows 真機字型/主題未測。</p>
  <div class="shots">
    <figure><img src="screenshots/formpreview-vb1-v21.png" alt="VB1 表單預覽"><figcaption>VB1 表單預覽（BBRRW PrefList）</figcaption></figure>
    <figure><img src="screenshots/formpreview-vb2-v21.png" alt="VB2 表單預覽"><figcaption>VB2 表單預覽（WavSorter MainForm）</figcaption></figure>
    <figure><img src="screenshots/formpreview-fontmonster-v21.png" alt="FontMonster 表單預覽"><figcaption>VB3 FontMonster MainForm（隱藏頁子項不再疊繪，隱藏 80）</figcaption></figure>
    <figure><img src="screenshots/pseudo-basic-v21.png" alt="偽 Basic"><figcaption>偽 Basic（BCRYP）</figcaption></figure>
    <figure><img src="screenshots/formpreview-hebrew-vbx-v21.png" alt="HebrewCalendar VBX"><figcaption>新盲測 HebrewCalendar（ctCHECK 核取方塊外觀）</figcaption></figure>
    <figure><img src="screenshots/formpreview-wincraps-about-v21.png" alt="WinCraps 零控制項表單"><figcaption>VB1 WinCraps aboutfrm（零控制項表單破解，背景圖照繪）</figcaption></figure>
  </div>
</div></section>

<section><div class="wrap">
  <h2><span class="no">03</span>量化對照（v19 → v21，同口徑）</h2>
  <p class="lead">分母變大是 operand 長度修正使失步段重新同步、露出原未計敘述，非灌水；主 31 支百分比微降是語意守衛誠實降級（口徑變嚴）。語意抽查 n=210 加權可接受 99.66%、Wilson 95% CI 97.4–99.9%，是 restored 子集身分名口徑，不是語意正確率。表單九維度（92 支）等權證實 48.61%、覆蓋 99.91%（字型/邊框/z-order/選單證實 0% 為推定覆蓋，逐維度為準）。</p>
  <div class="tblwrap"><table>
    <tr><th>組</th><th>v19 restored</th><th>v21 restored</th><th>desync</th></tr>
    <tr><td>全 92 支</td><td>149,522/169,802＝88.06%</td><td class="ok">164,422/180,769＝90.96%</td><td>30→4</td></tr>
    <tr><td>主 31 支</td><td>43,179/46,528＝92.80%</td><td>43,175/46,532＝92.79%</td><td>0</td></tr>
    <tr><td>主 31 VB2</td><td>96.51%</td><td class="ok">6,651/6,878＝96.70%</td><td>0</td></tr>
    <tr><td>主 31 VB3</td><td>98.85%</td><td>19,632/19,881＝98.75%</td><td>0</td></tr>
    <tr><td>主 31 VB1</td><td>85.43%</td><td>85.43%</td><td>0</td></tr>
    <tr><td>新盲測 34 支</td><td>43,587/52,051＝83.74%</td><td class="ok">47,668/54,719＝87.11%</td><td>13→0</td></tr>
    <tr><td>全 126 支</td><td>—</td><td class="ok">212,090/235,488＝90.06%</td><td>4</td></tr>
  </table></div>
</div></section>

<section><div class="wrap">
  <h2><span class="no">04</span>126 支樣本語料</h2>
  <p class="lead">主語料 31 支＋盲測 8 支＋v15 新盲測 9 支＋v16 全新盲測 35 支＋非全新 9 支（合計 92）＋第二十輪新盲測 34 支＝126 支，皆 archive.org 真樣本、NE import 驗證版本。樣本本體不打包、不上傳，下表為新盲測 34 支清單（來源/hash 見 repo 內 sources.json）。</p>
  <div class="tblwrap"><table>
    <tr><th>樣本</th><th>版</th><th>類別</th><th>Archive ID</th><th>主 exe</th></tr>
{blind_rows}
  </table></div>
</div></section>

<section><div class="wrap">
  <h2><span class="no">05</span>給 AI 的使用說明（摘要）</h2>
  <pre>python3 vb1_decoder.py &lt;程式.exe&gt; --out &lt;輸出目錄&gt;   <span class="cm"># CLI，版本自動判定</span>
python3 vb1_gui.py [程式.exe]                      <span class="cm"># 繁中 GUI</span></pre>
  <p class="lead" style="margin-top:16px">AI agent 先讀 README「給 AI 的使用說明」節：絕不執行被解碼的 exe/dll；判讀以 report.json 數字為準；partial 標記不要自行補完；證實/推定/未解分開引用；還原率註明語料口徑不外推；VB2/VB3 程序/變數真名不在 exe 內，顯示名為推定。輕量包只有根目錄兩支程式，work_vXX 是研究報告不是入口。</p>
</div></section>

{game_sec}
<section><div class="wrap">
  <h2><span class="no">08</span>開始使用</h2>
  <p class="lead">Windows：下載輕量包解壓到<b>全新資料夾</b>（勿覆蓋舊版、勿在壓縮檔內直接點開），雙擊「啟動GUI.bat」，確認視窗標題是「VB1/VB2/VB3 萬用解碼器 v21（第二十一輪）」，按「開啟檔案…」選 VB 程式 .exe，再按「開始解碼」，切到「表單預覽」分頁。需 Python 3 並勾選 tcl/tk。</p>
  <p style="margin-top:16px"><a class="btn btn-play" href="{light_href}">下載輕量包 vb1-decoder-v21-輕量.zip</a>
  <span style="color:var(--muted)">{LB:,} B · SHA-256 {LS[:8]}…{LS[-4:]}</span></p>
  <p style="margin-top:12px"><a class="btn btn-src" href="vb1-decoder-v21.zip">下載完整包 vb1-decoder-v21.zip</a>
  <span style="color:var(--muted)">{FB:,} B · SHA-256 {FS[:8]}…{FS[-4:]}</span></p>
  <div class="note" style="margin-top:16px">
    本 repo 不含原版程式二進位（樣本 exe / vbrun100/200/300.dll / VBX 版權屬原權利人），請自備合法取得的 VB1/VB2/VB3 程式檔案與對應 runtime；解碼器只做靜態分析、絕不執行原版程式。授權：自寫程式碼 MIT（見 <a href="LICENSE">LICENSE</a>，著作權人 game76420）。證據邊界：VB2/VB3 真名不在 exe、Tier B 推定不計 restored、z-order 與疊頁預設頁推定不猜、完成度為公式口徑。詳見 <a href="https://github.com/game76420/vb1-decoder#readme">README</a>。
  </div>
</div></section>

<footer><div class="wrap">
  VB1/VB2/VB3 萬用解碼器 v21（第二十一輪）· MIT 授權（自寫程式碼）· 原版遊戲素材版權屬原權利人，僅供研究保存<br>
  <a href="https://github.com/game76420/vb1-decoder">github.com/game76420/vb1-decoder</a>
</div></footer>
</body>
</html>
'''
open(os.path.join(REPO,"index.html"),"w",encoding="utf-8").write(html)
print("index.html",len(html))
# repo README
readme=f'''# VB1/VB2/VB3 萬用解碼器（Visual Basic 1.0/2.0/3.0 p-code 反編譯器）v21

純 Python 標準函式庫寫成的 Visual Basic 1.0/2.0/3.0
（VBRUN100/200/300）p-code 靜態解碼器／反編譯器，附繁體中文
GUI 與表單預覽。把 1990 年代 Win3.1 時代的 VB 程式解回可讀的
偽 Basic、常數表、符號表、表單預覽與完成度報告。

第二十一輪（2026-12-29）：四路研究整合（長尾 token 逐類攻、
表單殘餘、語意守衛、新盲測 34 支），語料擴至 **126 支**；
全語料偽 Basic restored **212,090/235,488＝90.06%**、desync 4；
主 31 支 VB2 96.70%、VB3 98.75%、VB1 85.43%；新盲測 34 支
87.11%（desync 13→0）；語意抽查 n=210 加權可接受 99.66%
（Wilson 95% CI 97.4–99.9%，身分名口徑）。詳見
`vb1_decoder/DECODER_README.md` 第二十一輪與
`vb1_decoder/work_v21/integrate_report.md`。

**展示頁**：https://game76420.github.io/vb1-decoder/
**下載輕量包（建議）**：[vb1-decoder-v21-輕量.zip]({light_href})
（{LB:,} B，SHA-256 `{LS}`；核心+GUI+啟動檔+說明+LICENSE）
**下載完整包**：[vb1-decoder-v21.zip](vb1-decoder-v21.zip)
（{FB:,} B，SHA-256 `{FS}`；含歷輪研究證據）
**附帶遊戲**：《老鼠復仇記》（Rodent's Revenge）HTML 重製版
https://game76420.github.io/vb1-decoder/game/

> **只做靜態分析，絕不執行原版 exe/dll。**
> 本 repo 不含原版程式二進位（樣本 exe、vbrun100/200/300.dll、
> VBX 等版權屬原權利人），使用時請自備合法取得的 VB 程式檔案與
> 對應 runtime，解碼器只讀取其位元組做靜態分析。
> 授權：自寫程式碼 MIT（見 [LICENSE](LICENSE)，著作權人 game76420）。

## 開始使用

Windows：輕量包解壓到全新資料夾（勿覆蓋舊版），雙擊
`啟動GUI.bat`，確認視窗標題含「v21（第二十一輪）」，
開啟 VB 程式 .exe 後按「開始解碼」。需 Python 3（勾選 tcl/tk）。

```bash
python3 vb1_decoder.py <程式.exe> --out <輸出目錄>  # CLI，版本自動判定
python3 vb1_gui.py [程式.exe]                     # 繁中 GUI
```

AI agent 請先讀 `vb1_decoder/DECODER_README.md`「給 AI 的
使用說明」節（跑法、輸出判讀、證據分級、還原率口徑、硬邊界）。

## 畫面（第二十一輪，逐張分開）

VB1 表單預覽（BBRRW PrefList）：

![VB1 表單預覽](screenshots/formpreview-vb1-v21.png)

VB2 表單預覽（WavSorter MainForm）：

![VB2 表單預覽](screenshots/formpreview-vb2-v21.png)

VB3 FontMonster MainForm（隱藏頁子項不再疊繪）：

![FontMonster](screenshots/formpreview-fontmonster-v21.png)

偽 Basic（BCRYP）：

![偽 Basic](screenshots/pseudo-basic-v21.png)

新盲測 HebrewCalendar（ctCHECK 核取方塊）：

![HebrewCalendar](screenshots/formpreview-hebrew-vbx-v21.png)

VB1 WinCraps aboutfrm（零控制項表單破解）：

![WinCraps](screenshots/formpreview-wincraps-about-v21.png)

## 量化對照（v19 → v21，同口徑）

| 組 | v19 | v21 | desync |
|---|---|---|---|
| 全 92 支 | 88.06% | **90.96%** | 30→4 |
| 主 31 支 | 92.80% | 92.79%（守衛口徑變嚴） | 0 |
| 新盲測 34 支 | 83.74% | **87.11%** | 13→0 |
| 全 126 支 | — | **90.06%** | 4 |

表單全 126 支：1,068 表單、23,762 控制項；九維度（92 支）
等權證實 48.61%、覆蓋 99.91%。回歸 test_decoder 252、
test_samples 215、test_gui 86 全 PASS。

## 誠實邊界

VB2/VB3 程序/變數真名不在 exe 內，顯示名為推定；Tier B
推定不計 restored；z-order、疊頁預設頁、字族替代為推定；
完成度為公式口徑，不宣稱逐字原始碼還原；Windows 真機
GUI 未測（截圖為 Xvfb 模擬環境）。
'''
open(os.path.join(REPO,"README.md"),"w",encoding="utf-8").write(readme)
print("README.md",len(readme))
