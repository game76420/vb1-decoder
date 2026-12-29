#!/usr/bin/env python3
"""發布 v22 staging（work_v22/repo，只含變更/新增檔；上傳以 GitHub
API 現行 HEAD 為 base，舊 zip/game/docs/NOTICE 不動）：
更新展示頁/README/程式/截圖/zip。展示頁 style 與遊戲節取自線上
現行 index.html 原樣保留。樣本 exe/runtime/VBX 不複製。"""
import hashlib, json, os, re, shutil, urllib.parse, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
REPO = os.path.join(HERE, "repo")
if os.path.isdir(REPO):
    shutil.rmtree(REPO)
os.makedirs(REPO)
def cp(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)
    print("cp", os.path.relpath(dst, REPO), os.path.getsize(dst))
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
full = os.path.join(ROOT, "vb1-decoder-v22.zip")
light = os.path.join(ROOT, "vb1-decoder-v22-輕量.zip")
FB, FS = os.path.getsize(full), sha(full); LB, LS = os.path.getsize(light), sha(light)
print("full", FB, FS); print("light", LB, LS)
cp(full, os.path.join(REPO, "vb1-decoder-v22.zip"))
cp(light, os.path.join(REPO, "vb1-decoder-v22-輕量.zip"))
cp(os.path.join(ROOT, "LICENSE"), os.path.join(REPO, "LICENSE"))
shots = [("55_gui_formpreview_biobase_v22.png", "formpreview-biobase-v22.png"),
         ("56_gui_formpreview_qdialer_v22.png", "formpreview-qdialer-v22.png"),
         ("57_gui_formpreview_hebrew_v22.png", "formpreview-hebrew-v22.png")]
for src, dst in shots:
    cp(os.path.join(ROOT, "gui_screenshots", src), os.path.join(REPO, "screenshots", dst))
    cp(os.path.join(ROOT, "gui_screenshots", src),
       os.path.join(REPO, "vb1_decoder/gui_screenshots", src))
for f in ("vb1_decoder.py", "vb1_gui.py", "test_decoder.py", "test_samples.py",
          "test_gui.py", "GUI_README.md", "啟動GUI.bat", "先看我.txt", "LICENSE"):
    cp(os.path.join(ROOT, f), os.path.join(REPO, "vb1_decoder", f))
cp(os.path.join(ROOT, "README.md"), os.path.join(REPO, "vb1_decoder/DECODER_README.md"))
# 研究檔（同打包排除規則；repo 另排除 png）
EXC_DIRS = {"__pycache__", "samples", "scratch", "patched", "backup_v21",
            "repo", "exports", "loose_frm"}
COPY_RE = re.compile(r"^(_scratch.*|vb1_decoder.*|vb1_gui.*|decoder(_v\d+.*|_copy)?|"
                     r"gui(_v\d+.*|_copy)?|.*_decoder|backup_.*|.*_backup.*)\.py$|"
                     r"^.*_backup\.(json|txt|md)$")
for dirpath, dirnames, filenames in os.walk(HERE):
    dirnames[:] = [d for d in dirnames if d not in EXC_DIRS
                   and not d.startswith("backup") and not d.startswith("pkg_")]
    for fn in sorted(filenames):
        if fn in ("publish_v22.log", "upload_v22.log") or COPY_RE.match(fn) \
                or fn.lower().endswith(
                (".exe", ".dll", ".vbx", ".bin", ".pkl", ".pyc", ".zip", ".frx", ".png")):
            continue
        full_p = os.path.join(dirpath, fn)
        if os.path.getsize(full_p) > 2_000_000:
            continue
        rel = os.path.relpath(full_p, ROOT)
        cp(full_p, os.path.join(REPO, "vb1_decoder", rel))
# 新盲測 21 支表
blind = json.load(open(os.path.join(HERE, "c_blind/sources.json"),
                       encoding="utf-8"))["selected"]
assert len(blind) == 21
blind_rows = "\n".join(
    f"<tr><td>{s['name']}</td><td>VB{s['vb_version']}</td><td>{s['category']}</td>"
    f"<td>{s['archive_id']}</td><td>{s['exe']}</td></tr>" for s in blind)
light_href = urllib.parse.quote("vb1-decoder-v22-輕量.zip")
# 線上現行 index：保留 style 與遊戲節（07）原樣
old = urllib.request.urlopen(
    "https://game76420.github.io/vb1-decoder/", timeout=60).read().decode("utf-8")
assert "v21" in old
style = old[old.index("<style>"):old.index("</style>") + len("</style>")]
game_sec = old[old.index('<section><div class="wrap">\n  <h2><span class="no">07</span>'):
               old.index('<section><div class="wrap">\n  <h2><span class="no">08</span>')]
html = f'''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>VB1/VB2/VB3 萬用解碼器 v22 — Visual Basic 1.0/2.0/3.0 p-code 反編譯器</title>
<meta name="description" content="純 Python 標準函式庫的 VB1/VB2/VB3（VBRUN100/200/300）p-code 靜態解碼器，附繁體中文 GUI、表單預覽、專案匯出與格式掃描；147 支真樣本語料偽 Basic restored 89.53%、desync 0，主 31 支 VB2 97.50%/VB3 98.94%（第二十二輪），附《老鼠復仇記》HTML 重製版試玩。">
{style}
</head>
<body>
<header>
  <div class="wrap">
    <div class="tag">開源專案 · MIT 授權 · 純 Python 標準函式庫 · 第二十二輪 v22：147 支語料 · desync 歸零</div>
    <h1>VB1/VB2/VB3 <span class="hl">萬用解碼器</span></h1>
    <p class="sub">Visual Basic 1.0/2.0/3.0（VBRUN100/200/300）p-code 靜態反編譯器。把 Win3.1 時代的 VB 程式解回可讀的偽 Basic、常數表、符號表與表單預覽，附繁體中文 GUI，並可匯出 VB 專案檔。只做靜態分析，絕不執行原版程式。</p>
    <div class="btns">
      <a class="btn btn-play" href="{light_href}">下載輕量包 v22（{LB/1048576:.2f} MB）</a>
      <a class="btn btn-src" href="vb1-decoder-v22.zip">下載完整包 v22（{FB/1048576:.1f} MB）</a>
      <a class="btn btn-src" href="https://github.com/game76420/vb1-decoder">GitHub 原始碼</a>
      <a class="btn btn-src" href="game/">▶ 試玩《老鼠復仇記》</a>
    </div>
    <div class="stats">
      <div class="stat"><b>147 支</b><span>真樣本語料（VB1 48/VB2 48/VB3 51）</span></div>
      <div class="stat"><b>89.53%</b><span>全 147 支偽 Basic restored</span></div>
      <div class="stat"><b>97.50%</b><span>主 31 支 VB2 restored</span></div>
      <div class="stat"><b>98.94%</b><span>主 31 支 VB3 restored</span></div>
      <div class="stat"><b>0</b><span>全語料 token 失步（desync）</span></div>
      <div class="stat"><b>99.85%</b><span>語意抽查加權可接受（n=210）</span></div>
    </div>
  </div>
</header>

<section><div class="wrap">
  <h2><span class="no">01</span>它做什麼</h2>
  <p class="lead">VB1/VB2/VB3 程式的邏輯編譯成 p-code 藏在 exe 裡，市面上幾乎沒有現成的反編譯工具。本解碼器由 NE import 判定版本、逐 token 解讀 p-code、對照對應 runtime handler 反組譯定案語意，還原接近原始碼的偽 Basic，並解析表單/控制項做 Win3.1 外觀預覽。推定與未解逐項明標，不灌分。</p>
  <div class="grid">
    <div class="card"><h3>偽 Basic 還原</h3><p>If/ElseIf/Else、Select Case、Do/While/For、屬性方法、圖形 Line/Step，逐行附 offset；還原不了的敘述標 partial，不自行補完。第二十二輪 desync 全語料歸零。</p></div>
    <div class="card"><h3>表單預覽</h3><p>126 支口徑 1,068 張表單、23,762 個控制項：容器樹絕對座標、caption/顏色/字型/圖片、Visible=False 隱藏、乾淨/除錯雙模式；VBX 外觀分支補 21 類。</p></div>
    <div class="card"><h3>專案匯出＋格式掃描</h3><p>第二十二輪新增：匯出 .MAK/.FRM/.FRX/.BAS（VB1 為 VB6 .vbp 組合）附復原報告、散裝二進位 .FRM 轉文字、格式掃描器（138/138）。IDE 可開未實測，明標。</p></div>
    <div class="card"><h3>繁體中文 GUI＋給 AI 用</h3><p>開啟 exe 即判版本、自動找 runtime、程序樹點選看偽 Basic、匯出報告與專案。標題含版號 v22，防開到舊版。CLI 輸出可程式化判讀，README 有「給 AI 的使用說明」節。</p></div>
  </div>
</div></section>

<section><div class="wrap">
  <h2><span class="no">02</span>第二十二輪畫面（GUI 實跑，逐張分開）</h2>
  <p class="lead">截圖為模擬顯示環境（Xvfb，無視窗管理員標題列不入鏡；視窗標題程式驗證「VB1/VB2/VB3 萬用解碼器 v22（第二十二輪）」）。Windows 真機字型/主題未測。</p>
  <div class="shots">
    <figure><img src="screenshots/formpreview-biobase-v22.png" alt="BioBase 表單預覽"><figcaption>BioBase 表單預覽（窄勾選框 caption 繪製溢出修正）</figcaption></figure>
    <figure><img src="screenshots/formpreview-qdialer-v22.png" alt="QDialer 表單預覽"><figcaption>QDialer 表單預覽（VBX 外觀分支補齊後）</figcaption></figure>
    <figure><img src="screenshots/formpreview-hebrew-v22.png" alt="HebrewCalendar 表單預覽"><figcaption>HebrewCalendar 表單預覽（ctCHECK 右置方框對齊）</figcaption></figure>
  </div>
</div></section>

<section><div class="wrap">
  <h2><span class="no">03</span>量化對照（v21 → v22；口徑變化明標）</h2>
  <p class="lead">百分比表面下降不是退步：VB1 程序尾清理（token 0x3FD6）經 handler 證實非來源 Return/Exit，改 comment-only 不計 restored（全 126 支 −4,272、主 31 支 −1,206，加回逐位等於 v21），且 desync/FOR_LONG operand 修正使分母露出 +2,031；分子實際 +67。舊口徑換算全 126 支 91.12%（推導，兩口徑並列不擇高）。Tier B GUESS 8,828→4,674；表單重疊 2,090→2,062、文字溢出 3.56%→3.51%、VBX Enabled/Visible 未解 274→112；語意抽查 n=210 加權可接受 99.85%、Wilson 95% CI 97.4–99.9%，是 restored 子集身分名口徑，不是語意正確率。回歸測試 555 PASS。</p>
  <div class="tblwrap"><table>
    <tr><th>組</th><th>v21 restored</th><th>v22 restored</th><th>desync</th></tr>
    <tr><td>全 126 支</td><td>212,090/235,488＝90.06%</td><td>212,157/237,519＝89.32%（分子 +67，口徑變嚴）</td><td>4→<span class="ok">0</span></td></tr>
    <tr><td>主 31 支</td><td>92.79%</td><td>42,068/46,538＝90.39%（epilogue −1,206）</td><td>0</td></tr>
    <tr><td>主 31 VB2</td><td>96.70%</td><td class="ok">6,711/6,883＝97.50%</td><td>0</td></tr>
    <tr><td>主 31 VB3</td><td>98.75%</td><td class="ok">19,671/19,882＝98.94%</td><td>0</td></tr>
    <tr><td>主 31 VB1</td><td>85.43%</td><td>79.33%（口徑收緊，加回等於 v21）</td><td>0</td></tr>
    <tr><td>新盲測 21 支</td><td>87.57%（v21 本體）</td><td class="ok">51,747/57,236＝90.41%</td><td>5→<span class="ok">0</span></td></tr>
    <tr><td>全 147 支</td><td>—</td><td class="ok">263,904/294,755＝89.53%</td><td>0</td></tr>
  </table></div>
</div></section>

<section><div class="wrap">
  <h2><span class="no">04</span>147 支樣本語料</h2>
  <p class="lead">主語料 31 支＋歷輪盲測 95 支（合計 126）＋第二十二輪新盲測 21 支（VB1/VB2/VB3 各 7）＝147 支，皆 archive.org 真樣本、NE import 驗證版本、exe hash 不在既有盤點內。樣本本體不打包、不上傳，下表為新盲測 21 支清單（來源/hash 見 repo 內 sources.json）。</p>
  <div class="tblwrap"><table>
    <tr><th>樣本</th><th>版</th><th>類別</th><th>Archive ID</th><th>主 exe</th></tr>
{blind_rows}
  </table></div>
</div></section>

<section><div class="wrap">
  <h2><span class="no">05</span>給 AI 的使用說明（摘要）</h2>
  <pre>python3 vb1_decoder.py &lt;程式.exe&gt; --out &lt;輸出目錄&gt;        <span class="cm"># CLI，版本自動判定</span>
python3 vb1_decoder.py &lt;程式.exe&gt; --export-project &lt;目錄&gt;  <span class="cm"># 匯出 VB 專案＋復原報告</span>
python3 vb1_decoder.py &lt;檔案&gt; --scan                      <span class="cm"># 格式掃描</span>
python3 vb1_gui.py [程式.exe]                            <span class="cm"># 繁中 GUI</span></pre>
  <p class="lead" style="margin-top:16px">AI agent 先讀 README「給 AI 的使用說明」節：絕不執行被解碼的 exe/dll；判讀以 report.json 數字為準；partial 標記不要自行補完；證實/推定/未解分開引用；還原率註明語料口徑不外推；VB2/VB3 程序/變數真名不在 exe 內，顯示名為推定。輕量包只有根目錄兩支程式，work_vXX 是研究報告不是入口。</p>
</div></section>

<section><div class="wrap">
  <h2><span class="no">06</span>競品功能面對照（VB Source Code Recovery 宣稱，未實測）</h2>
  <p class="lead">競品數字為公開宣稱、未實測；我方為第二十二輪實測。只學公開宣稱功能面，未拆核心、未找破解，不宣稱超越未實測競品。詳見 repo 內 work_v22/integrate_report.md 第 2 節。</p>
  <div class="tblwrap"><table>
    <tr><th>競品宣稱</th><th>我方 v22 實測</th><th>判定</th></tr>
    <tr><td>VB2/VB3 匯出 .MAK＋文字 .FRM＋.FRX＋.BAS</td><td>同組合已匯出（8 支驗證、回讀吻合）；IDE 可開未實測</td><td>部分</td></tr>
    <tr><td>VB1 匯出 VB6 .vbp/.frm/.frx/.bas</td><td>同組合已匯出；IDE 可開未實測</td><td>部分</td></tr>
    <tr><td>屬性值 99.9%</td><td>已解析屬性匯出遺失 0（真名 83.5%、註解保留 16.5%）；分母不同不可比</td><td>部分</td></tr>
    <tr><td>敘述發出 98.1%</td><td>restored 全 126 支 89.32%（新口徑）；主 31 VB2 97.50%/VB3 98.94%</td><td>差距</td></tr>
    <tr><td>散裝二進位 .FRM 轉文字</td><td>有（exe 表單段切出驗證，遺失 0）；真 IDE 散裝檔未實測</td><td>部分</td></tr>
    <tr><td>格式掃描器</td><td>有，138/138（我方語料口徑）</td><td class="ok">做到</td></tr>
    <tr><td>UPX 自動解包</td><td>僅偵測；VB1-3 為 NE 不適用 UPX，VB5/6 未支援</td><td>差距</td></tr>
    <tr><td>DLL/OCX 輸入</td><td>掃描辨識 DLL/VBX/OCX；解碼輸入仍限 VB1-3 exe</td><td>部分</td></tr>
    <tr><td>復原報告</td><td>有（真值/生成/遺失逐項計數）</td><td class="ok">做到</td></tr>
    <tr><td>VB3 事件真名＋簽名</td><td>事件名 60.1%；簽名/參數未還原（匯出明標）</td><td>差距</td></tr>
  </table></div>
</div></section>

{game_sec}
<section><div class="wrap">
  <h2><span class="no">08</span>開始使用</h2>
  <p class="lead">Windows：下載輕量包解壓到<b>全新資料夾</b>（勿覆蓋舊版、勿在壓縮檔內直接點開），雙擊「啟動GUI.bat」，確認視窗標題是「VB1/VB2/VB3 萬用解碼器 v22（第二十二輪）」，按「開啟檔案…」選 VB 程式 .exe，再按「開始解碼」，切到「表單預覽」分頁。需 Python 3 並勾選 tcl/tk。</p>
  <p style="margin-top:16px"><a class="btn btn-play" href="{light_href}">下載輕量包 vb1-decoder-v22-輕量.zip</a>
  <span style="color:var(--muted)">{LB:,} B · SHA-256 {LS[:8]}…{LS[-4:]}</span></p>
  <p style="margin-top:12px"><a class="btn btn-src" href="vb1-decoder-v22.zip">下載完整包 vb1-decoder-v22.zip</a>
  <span style="color:var(--muted)">{FB:,} B · SHA-256 {FS[:8]}…{FS[-4:]}</span></p>
  <div class="note" style="margin-top:16px">
    本 repo 不含原版程式二進位（樣本 exe / vbrun100/200/300.dll / VBX 版權屬原權利人），請自備合法取得的 VB1/VB2/VB3 程式檔案與對應 runtime；解碼器只做靜態分析、絕不執行原版程式。授權：自寫程式碼 MIT（見 <a href="LICENSE">LICENSE</a>，著作權人 game76420）。證據邊界：VB2/VB3 真名不在 exe、Tier B 推定不計 restored、z-order 與疊頁預設頁推定不猜、完成度為公式口徑、專案匯出 IDE 可開未實測。詳見 <a href="https://github.com/game76420/vb1-decoder#readme">README</a>。
  </div>
</div></section>

<footer><div class="wrap">
  VB1/VB2/VB3 萬用解碼器 v22（第二十二輪）· MIT 授權（自寫程式碼）· 原版遊戲素材版權屬原權利人，僅供研究保存<br>
  <a href="https://github.com/game76420/vb1-decoder">github.com/game76420/vb1-decoder</a>
</div></footer>
</body>
</html>
'''
open(os.path.join(REPO, "index.html"), "w", encoding="utf-8").write(html)
print("index.html", len(html))
readme = f'''# VB1/VB2/VB3 萬用解碼器（Visual Basic 1.0/2.0/3.0 p-code 反編譯器）v22

純 Python 標準函式庫寫成的 Visual Basic 1.0/2.0/3.0
（VBRUN100/200/300）p-code 靜態解碼器／反編譯器，附繁體中文
GUI 與表單預覽。把 1990 年代 Win3.1 時代的 VB 程式解回可讀的
偽 Basic、常數表、符號表、表單預覽與完成度報告。

第二十二輪（2026-12-29）：五路研究整合（desync/Tier B、表單、
新盲測 21 支、語意、專案匯出/格式掃描），語料擴至 **147 支**，
desync 全語料歸零；全 147 支偽 Basic restored
**263,904/294,755＝89.53%**；全 126 支 89.32%（分子 +67，
百分比降為 VB1 epilogue 口徑收緊與分母露出，舊口徑換算
91.12% 推導）；主 31 支 VB2 97.50%、VB3 98.94%、VB1 79.33%
（口徑收緊）；新盲測 21 支 90.41%（desync 5→0）；語意抽查
n=210 加權可接受 99.85%（Wilson 95% CI 97.4–99.9%，身分名
口徑）。新增專案匯出（.MAK/.FRM/.FRX/.BAS、VB1 VB6 組合）、
散裝 .FRM 轉文字、格式掃描（138/138）、復原報告；競品
VB Source Code Recovery 宣稱逐項對照見整合報告（宣稱未實測，
差距明標：IDE 可開未實測、UPX 僅偵測、敘述率低於宣稱）。
詳見 `vb1_decoder/DECODER_README.md` 第二十二輪與
`vb1_decoder/work_v22/integrate_report.md`。

**展示頁**：https://game76420.github.io/vb1-decoder/
**下載輕量包（建議）**：[vb1-decoder-v22-輕量.zip]({light_href})
（{LB:,} B，SHA-256 `{LS}`；核心+GUI+啟動檔+說明+LICENSE）
**下載完整包**：[vb1-decoder-v22.zip](vb1-decoder-v22.zip)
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
`啟動GUI.bat`，確認視窗標題含「v22（第二十二輪）」，
開啟 VB 程式 .exe 後按「開始解碼」。需 Python 3（勾選 tcl/tk）。

```bash
python3 vb1_decoder.py <程式.exe> --out <輸出目錄>          # CLI，版本自動判定
python3 vb1_decoder.py <程式.exe> --export-project <目錄>  # 匯出 VB 專案＋復原報告
python3 vb1_decoder.py <檔案> --scan                       # 格式掃描
python3 vb1_gui.py [程式.exe]                              # 繁中 GUI
```

AI agent 請先讀 `vb1_decoder/DECODER_README.md`「給 AI 的
使用說明」節（跑法、輸出判讀、證據分級、還原率口徑、硬邊界）。

## 畫面（第二十二輪，逐張分開）

BioBase 表單預覽（窄勾選框 caption 繪製溢出修正）：

![BioBase](screenshots/formpreview-biobase-v22.png)

QDialer 表單預覽（VBX 外觀分支補齊後）：

![QDialer](screenshots/formpreview-qdialer-v22.png)

HebrewCalendar 表單預覽（ctCHECK 右置方框對齊）：

![HebrewCalendar](screenshots/formpreview-hebrew-v22.png)

## 量化對照（v21 → v22；口徑變化明標）

| 組 | v21 | v22 | desync |
|---|---|---|---|
| 全 126 支 | 90.06% | 89.32%（分子 +67，口徑變嚴） | 4→0 |
| 主 31 支 | 92.79% | 90.39%（epilogue −1,206） | 0 |
| 主 31 VB2/VB3 | 96.70% / 98.75% | **97.50% / 98.94%** | 0 |
| 新盲測 21 支 | 87.57%（v21 本體） | **90.41%** | 5→0 |
| 全 147 支 | — | **89.53%** | 0 |

表單重疊（92 支）2,090→2,062、文字溢出 3.56%→3.51%、
VBX Enabled/Visible 未解 274→112。回歸測試 555 PASS
（test_decoder 254＋test_samples 215＋test_gui 86）。

## 誠實邊界

VB2/VB3 程序/變數真名不在 exe 內，顯示名為推定；Tier B
推定不計 restored；z-order、疊頁預設頁、字族替代為推定；
完成度為公式口徑，不宣稱逐字原始碼還原；專案匯出 IDE 可開
未實測、UPX 僅偵測未解包、DLL/OCX 本體不解碼；Windows 真機
GUI 未測（截圖為 Xvfb 模擬環境）。
'''
open(os.path.join(REPO, "README.md"), "w", encoding="utf-8").write(readme)
print("README.md", len(readme))
