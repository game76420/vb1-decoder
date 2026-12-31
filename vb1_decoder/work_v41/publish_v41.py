#!/usr/bin/env python3
"""發布 v41 staging（work_v41/repo，只含變更/新增檔；上傳以 GitHub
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
full = os.path.join(ROOT, "vb1-decoder-v41.zip")
light = os.path.join(ROOT, "vb1-decoder-v41-輕量.zip")
FB, FS = os.path.getsize(full), sha(full); LB, LS = os.path.getsize(light), sha(light)
print("full", FB, FS); print("light", LB, LS)
cp(full, os.path.join(REPO, "vb1-decoder-v41.zip"))
cp(light, os.path.join(REPO, "vb1-decoder-v41-輕量.zip"))
cp(os.path.join(ROOT, "LICENSE"), os.path.join(REPO, "LICENSE"))
shots = [('188_gui_formpreview_burglar_vb1_v41.png','formpreview-burglar-vb1-v41.png'),('189_gui_formpreview_easy3d2_vb2_v41.png','formpreview-easy3d2-vb2-v41.png'),('190_gui_formpreview_charts_vb3_v41.png','formpreview-charts-vb3-v41.png'),('191_gui_formpreview_trucklog_vb4_v41.png','formpreview-trucklog-vb4-v41.png'),('192_gui_formpreview_wrosary_vb4_v41.png','formpreview-wrosary-vb4-v41.png'),('193_gui_pseudo_basic_quoteday_vb4_v41.png','pseudo-basic-quoteday-vb4-v41.png'),('194_gui_pseudo_basic_trucklog_vb4_v41.png','pseudo-basic-trucklog-vb4-v41.png'),('195_gui_pseudo_basic_charts_vb3_v41.png','pseudo-basic-charts-vb3-v41.png')]
for src, dst in shots:
    cp(os.path.join(ROOT, "gui_screenshots", src), os.path.join(REPO, "screenshots", dst))
    cp(os.path.join(ROOT, "gui_screenshots", src),
       os.path.join(REPO, "vb1_decoder/gui_screenshots", src))
for f in ("vb1_decoder.py", "vb1_gui.py", "test_decoder.py", "test_samples.py",
          "test_gui.py", "GUI_README.md", "啟動GUI.bat", "先看我.txt", "LICENSE"):
    cp(os.path.join(ROOT, f), os.path.join(REPO, "vb1_decoder", f))
cp(os.path.join(ROOT, "README.md"), os.path.join(REPO, "vb1_decoder/DECODER_README.md"))
# 研究檔（同打包排除規則；repo 另排除 png）
EXC_DIRS = {"__pycache__", "samples", "scratch", "patched", "backup_v22",
            "repo", "exports", "loose_frm", "tools_bin", "test_out",
            "exports_v22base", "exports_v23", "export_test", "verify",
            "loose_frm_before", "loose_frm_after"}
COPY_RE = re.compile(r"^(pkg_.*|test_v\d+|.*_v\d+copy|_scratch.*|vb1_decoder.*|vb1_gui.*|decoder(_v\d+.*|_copy)?|"
                     r"gui(_v\d+.*|_copy)?|.*_decoder|backup_.*|.*_backup.*)\.py$|"
                     r"^.*_backup\.(json|txt|md)$")
for dirpath, dirnames, filenames in os.walk(HERE):
    dirnames[:] = [d for d in dirnames if d not in EXC_DIRS
                   and not d.startswith(("backup","pkg_","exports","report_cache","tools_upx")) and d not in ("exports_integrated","pkg_integrated","test_run")
                   and d not in ("out","refs","screenshots","pkg_after","personal_src")]
    for fn in sorted(filenames):
        if fn in ("publish_v41.log", "upload_v41.log", "test_decoder.log", "test_samples.log", "test_gui.log", "quant_v41.log","quant_v41.json.jsonl") or COPY_RE.match(fn) \
                or fn.lower().endswith(
                (".exe", ".dll", ".vbx", ".bin", ".pkl", ".pyc", ".zip", ".frx", ".png")):
            continue
        full_p = os.path.join(dirpath, fn)
        if not os.path.isfile(full_p):
            continue
        if os.path.getsize(full_p) > 2_000_000:
            continue
        rel = os.path.relpath(full_p, ROOT)
        cp(full_p, os.path.join(REPO, "vb1_decoder", rel))
Q = json.load(open(os.path.join(HERE, "quant_v41.json"), encoding="utf-8"))["agg"]
def g(k):
    a = Q[k]; return f"{a['restored']:,}/{a['statements']:,}＝{a['pct']:.2f}%"
def pct(k): return f"{Q[k]['pct']:.2f}%"
assert Q["all509"]["samples"] == 509 and Q["all524"]["samples"] == 524
# 新盲測 21 支表
blind = json.load(open(os.path.join(HERE, "f_blind/sources.json"),
                       encoding="utf-8"))["selected"]
assert len(blind) == 21
blind_rows = "\n".join(
    f"<tr><td>{s['name']}</td><td>VB{s['vb_version']}</td><td>{s.get('category') or '未分類'}</td>"
    f"<td>{s['archive_id']}</td><td>{s['exe']}</td></tr>" for s in blind)
light_href = urllib.parse.quote("vb1-decoder-v41-輕量.zip")
# 線上現行 index：保留 style 與遊戲節（07）原樣
old = urllib.request.urlopen(
    "https://game76420.github.io/vb1-decoder/", timeout=60).read().decode("utf-8")
assert "v40" in old
style = old[old.index("<style>"):old.index("</style>") + len("</style>")]
game_sec = old[old.index('<section><div class="wrap">\n  <h2><span class="no">07</span>'):
               old.index('<section><div class="wrap">\n  <h2><span class="no">08</span>')]
html = f'''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>VB1–VB4 16-bit 萬用解碼器 v41 — Visual Basic 1.0/2.0/3.0 p-code 反編譯器＋VB4 16-bit 結構化偽 Basic</title>
<meta name="description" content="純 Python 標準函式庫的 VB1/VB2/VB3（VBRUN100/200/300）p-code 靜態解碼器＋VB4 16-bit（VB40016）p-code 結構化偽 Basic（restored 97.0% 嚴口徑），附繁體中文 GUI、表單預覽、專案匯出與格式掃描；524 支真樣本語料偽 Basic restored {pct('all524')}、完整簽名證實 99.05%、Declare 含推定 100%、匯出 strict 檢查 2,929,469 項（第四十一輪），附《老鼠復仇記》HTML 重製版試玩。">
{style}
</head>
<body>
<header>
  <div class="wrap">
    <div class="tag">開源專案 · MIT 授權 · 純 Python 標準函式庫 · 第四十一輪 v41：524 支語料 · VB4 16-bit 結構化偽 Basic</div>
    <h1>VB1–VB4 16-bit <span class="hl">萬用解碼器</span></h1>
    <p class="sub">Visual Basic 1.0/2.0/3.0（VBRUN100/200/300）p-code 靜態反編譯器，VB4 16-bit（VB40016）容器/表單/事件綁定＋p-code 結構化偽 Basic（事件命名 446/446、簽名 600/604，member 真名未解明標）。把 Win3.1 時代的 VB 程式解回可讀的偽 Basic、常數表、符號表與表單預覽，附繁體中文 GUI，並可匯出 VB 專案檔。只做靜態分析，絕不執行原版程式。</p>
    <div class="btns">
      <a class="btn btn-play" href="{light_href}">下載輕量包 v41（{LB/1048576:.2f} MB）</a>
      <a class="btn btn-src" href="vb1-decoder-v41.zip">下載完整包 v41（{FB/1048576:.1f} MB）</a>
      <a class="btn btn-src" href="https://github.com/game76420/vb1-decoder">GitHub 原始碼</a>
      <a class="btn btn-src" href="game/">▶ 試玩《老鼠復仇記》</a>
    </div>
    <div class="stats">
      <div class="stat"><b>524 支</b><span>真樣本語料（VB1 169/VB2 175/VB3 180；VB4 另列 29 支）</span></div>
      <div class="stat"><b>{pct('all524')}</b><span>全 524 支偽 Basic restored（嚴格口徑）</span></div>
      <div class="stat"><b>{pct('main31_VB2')}</b><span>主 31 支 VB2 restored</span></div>
      <div class="stat"><b>{pct('main31_VB3')}</b><span>主 31 支 VB3 restored</span></div>
      <div class="stat"><b>0</b><span>全語料 token 失步（desync）</span></div>
      <div class="stat"><b>{pct('all509')}</b><span>同 509 支 restored（v40 94.65%）</span></div>
    </div>
  </div>
</header>

<section><div class="wrap">
  <h2><span class="no">01</span>它做什麼</h2>
  <p class="lead">VB1/VB2/VB3 程式的邏輯編譯成 p-code 藏在 exe 裡，市面上幾乎沒有現成的反編譯工具。本解碼器由 NE import 判定版本、逐 token 解讀 p-code、對照對應 runtime handler 反組譯定案語意，還原接近原始碼的偽 Basic，並解析表單/控制項做 Win3.1 外觀預覽。推定與未解逐項明標，不灌分。</p>
  <div class="grid">
    <div class="card"><h3>偽 Basic 還原</h3><p>If/ElseIf/Else、Select Case、Do/While/For、屬性方法、圖形 Line/Step，逐行附 offset；還原不了的敘述標 partial，不自行補完。第四十一輪 VB4 restored 77.0→97.0%、IID 身分證實 7,224、全509 unknown/family 0/0、完整簽名證實 99.05%（含推定 99.83%）。</p></div>
    <div class="card"><h3>表單預覽</h3><p>容器樹絕對座標、caption/顏色/字型/邊框/圖片、Visible=False 隱藏、乾淨/除錯雙模式；九維度等權證實 89.03%（保守口徑 89.01% 兩口徑並列不擇高）；VB4 16-bit 表單預覽＋事件綁定。</p></div>
    <div class="card"><h3>封裝解包＋專案匯出</h3><p>UPX PE 靜態解包、DOS/PackWin/OPTLOADER/PKLite/Shrinker NE 解包、散裝 .FRM 三版真檔往返 28/28；匯出 strict 檢查 2,929,439/2,929,469（370 支分批合併）；WinLite 維持僅偵測；VB4 16-bit 結構化偽 Basic（thunk 600/604、restored 97.0% 嚴口徑）、VB5/VB6 辨識轉介 VB6 反編譯器。IDE 實開未測，明標。</p></div>
    <div class="card"><h3>繁體中文 GUI＋給 AI 用</h3><p>開啟 exe 即判版本、自動找 runtime、程序樹點選看偽 Basic、匯出報告與專案。標題含版號 v41，防開到舊版。CLI 輸出可程式化判讀，README 有「給 AI 的使用說明」節。</p></div>
  </div>
</div></section>

<section><div class="wrap">
  <h2><span class="no">02</span>第四十一輪畫面（GUI 實跑，逐張分開）</h2>
  <p class="lead">截圖為模擬顯示環境（Xvfb，無視窗管理員標題列不入鏡；視窗標題程式驗證「VB1–VB4 16-bit 萬用解碼器 v41（第四十一輪）」）。Windows 真機字型/主題未測。</p>
  <div class="shots">
    <figure><img src="screenshots/formpreview-burglar-vb1-v41.png" alt="BURGLAR 表單預覽"><figcaption>BURGLAR 表單預覽（新盲測 VB1）</figcaption></figure>
    <figure><img src="screenshots/formpreview-easy3d2-vb2-v41.png" alt="EASY3D2 表單預覽"><figcaption>EASY3D2 表單預覽（新盲測 VB2）</figcaption></figure>
    <figure><img src="screenshots/formpreview-charts-vb3-v41.png" alt="CHARTS 表單預覽"><figcaption>CHARTS 表單預覽（新盲測 VB3）</figcaption></figure>
    <figure><img src="screenshots/formpreview-trucklog-vb4-v41.png" alt="TRUCKLOG 表單預覽"><figcaption>TRUCKLOG 表單預覽（新盲測 VB4，全選單表單修復）</figcaption></figure>
    <figure><img src="screenshots/formpreview-wrosary-vb4-v41.png" alt="WROSARY 表單預覽"><figcaption>WROSARY 表單預覽（新盲測 VB4）</figcaption></figure>
    <figure><img src="screenshots/pseudo-basic-quoteday-vb4-v41.png" alt="QUOTEDAY 偽 Basic"><figcaption>QUOTEDAY 偽 Basic 結構化實解（VB4 Select Case）</figcaption></figure>
    <figure><img src="screenshots/pseudo-basic-trucklog-vb4-v41.png" alt="TRUCKLOG 偽 Basic"><figcaption>TRUCKLOG 偽 Basic 結構化實解（VB4 p-code）</figcaption></figure>
    <figure><img src="screenshots/pseudo-basic-charts-vb3-v41.png" alt="CHARTS 偽 Basic"><figcaption>CHARTS 偽 Basic</figcaption></figure>
  </div>
</div></section>

<section><div class="wrap">
  <h2><span class="no">03</span>量化對照（v40 → v41）</h2>
  <p class="lead">VB4 結構化偽 Basic（thunk 600/604、restored 1,195/1,232＝97.0%、desync 0）、IID 身分證實 7,224、全509 unknown/family 0/0、完整簽名證實 99.05%（含推定 99.83%）、strict 2,929,439/2,929,469（370 支分批，IDE 實開未測）、表單九維度 89.03%。回歸 test_decoder/test_samples ALL PASS、test_gui Xvfb 86 PASS。</p>
  <div class="tblwrap"><table>
    <tr><th>組</th><th>v40 restored</th><th>v41 restored</th><th>desync</th></tr>
    <tr><td>同 509 支</td><td>752,597/795,149＝94.65%</td><td class="ok">{g('all509')}</td><td>0</td></tr>
    <tr><td>完整簽名（證實）</td><td>99.05%</td><td class="ok">4,188/4,228＝99.05%</td><td>0</td></tr>
    <tr><td>主 31 VB2/VB3</td><td>99.88% / 100.00%</td><td class="ok">{pct('main31_VB2')} / {pct('main31_VB3')}</td><td>0</td></tr>
    <tr><td>新盲測 15 支 VB1–3</td><td>97.00%（v40 本體）</td><td class="ok">{g('blind41')}</td><td>0</td></tr>
    <tr><td>全 524 支</td><td>—</td><td class="ok">{g('all524')}</td><td>0</td></tr>
    <tr><td>VB4 16-bit（另列）</td><td>偽 Basic 949/1,232＝77.0%</td><td class="ok">11 支 thunk 600/604、偽 Basic 1,195/1,232、結構化 If 1,046/Select 23、IID 7,224 證實；新盲測 6 支 thunk 476/476</td><td>0</td></tr>
  </table></div>
</div></section>

<section><div class="wrap">
  <h2><span class="no">04</span>524 支樣本語料＋VB4 29 支</h2>
  <p class="lead">主語料 31 支＋歷輪盲測 478 支（合計 509）＋第四十一輪新盲測 15 支（VB1 4/VB2 5/VB3 6）＝524 支，皆真樣本、NE import 驗證版本、exe hash 不在既有盤點內；VB4 16-bit 另列 29 支（23 舊＋6 新盲測，不混入敘述口徑）。樣本本體不打包、不上傳，下表為新盲測 21 支清單（含 VB4 6 支）（來源/hash 見 repo 內 sources.json）。</p>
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
  <p class="lead">競品數字為公開宣稱、未實測；我方為第四十一輪實測。只學公開宣稱功能面，未拆核心、未找破解，不宣稱超越未實測競品。詳見 repo 內 work_v41/integrate_report.md。</p>
  <div class="tblwrap"><table>
    <tr><th>競品宣稱</th><th>我方 v41 實測</th><th>判定</th></tr>
    <tr><td>UPX 自動解包</td><td>PE 38/38＋3.91/3.96 48/48＋2.03/1.25 33/33；DOS/PackWin/OPTLOADER/PKLite/Shrinker NE 解包（WinLite 僅偵測）</td><td class="ok">做到</td></tr>
    <tr><td>VB1–VB6 一支搞定</td><td>VB1–VB3 解碼；VB4 16-bit 結構化偽 Basic（23 支另列，thunk 600/604、事件命名 446/446、member 真名未解）；VB5/VB6 辨識後轉介張書維 VB6 反編譯器（非整合）、.NET 區分</td><td>部分</td></tr>
    <tr><td>VB3 事件真名＋簽名全對</td><td>事件名證實 99.9%、完整簽名證實 99.05%（含推定 99.83%）</td><td>接近</td></tr>
    <tr><td>匯出專案 IDE 直接開</td><td>370 支、strict 2,929,439/2,929,469（分批合併）；IDE 實開未測</td><td>部分</td></tr>
    <tr><td>屬性值 99.9%</td><td>真名率 92.73%、定案率 99.98%、遺失 0</td><td>部分</td></tr>
    <tr><td>敘述發出 98.1%</td><td>全524 嚴格口徑 {pct('all524')}／可執行口徑 99.52%（v33 量測，分母口徑不同，競品分母未知不宣稱超越）；VB2 {pct('all524_VB2')}/VB3 {pct('all524_VB3')}</td><td>差距</td></tr>
    <tr><td>Declare 56/58</td><td>VB1 完整 91.8%；VB2/3 型別完整證實 46.32%（含轉移推定 100% 分開計）</td><td>部分→接近</td></tr>
    <tr><td>DLL/OCX 輸入</td><td>VBX 95/101、OCX 17/17 解碼報告</td><td class="ok">做到</td></tr>
    <tr><td>散裝 .FRM 轉文字</td><td>VB1/VB2/VB3 真檔往返 28/28</td><td class="ok">做到</td></tr>
    <tr><td>VB1 真名 99.5%</td><td>程序名 99.80%（48 支我方口徑）</td><td>接近</td></tr>
  </table></div>
  <p class="lead" style="margin-top:16px">我方領先項：免費開源 MIT（競品 US$149 起）、繁體中文 GUI＋表單預覽、524 支語料量化公開（VB4 另列 29 支）、README「給 AI 的使用說明」、證據分級逐項明標。</p>
</div></section>

{game_sec}
<section><div class="wrap">
  <h2><span class="no">08</span>開始使用</h2>
  <p class="lead">Windows：下載輕量包解壓到<b>全新資料夾</b>（勿覆蓋舊版、勿在壓縮檔內直接點開），雙擊「啟動GUI.bat」，確認視窗標題是「VB1–VB4 16-bit 萬用解碼器 v41（第四十一輪）」，按「開啟檔案…」選 VB1–VB4 16-bit 程式 .exe，再按「開始解碼」，切到「表單預覽」分頁。需 Python 3 並勾選 tcl/tk。</p>
  <p style="margin-top:16px"><a class="btn btn-play" href="{light_href}">下載輕量包 vb1-decoder-v41-輕量.zip</a>
  <span style="color:var(--muted)">{LB:,} B · SHA-256 {LS[:8]}…{LS[-4:]}</span></p>
  <p style="margin-top:12px"><a class="btn btn-src" href="vb1-decoder-v41.zip">下載完整包 vb1-decoder-v41.zip</a>
  <span style="color:var(--muted)">{FB:,} B · SHA-256 {FS[:8]}…{FS[-4:]}</span></p>
  <div class="note" style="margin-top:16px">
    本 repo 不含原版程式二進位（樣本 exe / vbrun100/200/300/vb40016.dll / VBX 版權屬原權利人），請自備合法取得的 VB1–VB4 16-bit 程式檔案與對應 runtime；解碼器只做靜態分析、絕不執行原版程式。授權：自寫程式碼 MIT（見 <a href="LICENSE">LICENSE</a>，著作權人 game76420）。證據邊界：VB2/VB3 真名不在 exe、Tier B 推定不計 restored、z-order 與疊頁預設頁推定不猜、完成度為公式口徑、專案匯出 IDE 可開未實測。詳見 <a href="https://github.com/game76420/vb1-decoder#readme">README</a>。
  </div>
</div></section>

<footer><div class="wrap">
  VB1–VB4 16-bit 萬用解碼器 v41（第四十一輪）· MIT 授權（自寫程式碼）· 原版遊戲素材版權屬原權利人，僅供研究保存<br>
  <a href="https://github.com/game76420/vb1-decoder">github.com/game76420/vb1-decoder</a>
</div></footer>
</body>
</html>
'''
open(os.path.join(REPO, "index.html"), "w", encoding="utf-8").write(html)
print("index.html", len(html))
readme = f'''# VB1–VB4 16-bit 萬用解碼器（Visual Basic 1.0/2.0/3.0 p-code 反編譯器＋VB4 16-bit 結構化偽 Basic）v41

純 Python 標準函式庫寫成的 Visual Basic 1.0/2.0/3.0
（VBRUN100/200/300）p-code 靜態解碼器／反編譯器，VB4 16-bit
（VB40016）容器/表單/事件綁定＋p-code 結構化偽 Basic（事件命名 446/446、簽名 600/604，member 真名未解明標），附繁體中文
GUI 與表單預覽。把 1990 年代 Win3.1 時代的 VB 程式解回可讀的
偽 Basic、常數表、符號表、表單預覽與完成度報告。

第四十一輪（2027-01-01）：繼續加強功能，VB4 第一優先，六路研究整合
（VB4 偽 Basic、VB4 真名/簽名、敘述長尾、簽名/IDE、表單、盲測），
語料擴至 **524 支**（VB4 另列 29 支）；全 524 支偽 Basic restored
**{g('all524')}**、desync 0；同 509 支 94.65→**{pct('all509')}**；
主 31 VB2 {pct('main31_VB2')}/VB3 {pct('main31_VB3')}；
完整簽名證實 99.05%、敘述嚴格 {pct('all524')}（524 支）／可執行 99.52%（v33 量測）；VB4 16-bit 結構化偽 Basic（11 支 thunk 600/604、偽 Basic 1,195/1,232＝97.0%、事件命名 446/446）；
Declare 型別完整證實 46.32%（含轉移推定 100% 分開計）；
strict 2,929,439/2,929,469（370 支分批，IDE 實開未測）。
競品對照表見展示頁與 DECODER_README：領先免費開源 MIT、繁中
GUI＋表單預覽、524 支量化、AI 說明、證據分級；不宣稱超越
未實測競品，口徑不同明講。詳見
`vb1_decoder/DECODER_README.md` 第四十一輪與
`vb1_decoder/work_v41/integrate_report.md`。

**展示頁**：https://game76420.github.io/vb1-decoder/
**下載輕量包（建議）**：[vb1-decoder-v41-輕量.zip]({light_href})
（{LB:,} B，SHA-256 `{LS}`；核心+GUI+啟動檔+說明+LICENSE）
**下載完整包**：[vb1-decoder-v41.zip](vb1-decoder-v41.zip)
（{FB:,} B，SHA-256 `{FS}`；含歷輪研究證據）
**附帶遊戲**：《老鼠復仇記》（Rodent's Revenge）HTML 重製版
https://game76420.github.io/vb1-decoder/game/

> **只做靜態分析，絕不執行原版 exe/dll。**
> 本 repo 不含原版程式二進位（樣本 exe、vbrun100/200/300/vb40016.dll、
> VBX 等版權屬原權利人），使用時請自備合法取得的 VB 程式檔案與
> 對應 runtime，解碼器只讀取其位元組做靜態分析。
> 授權：自寫程式碼 MIT（見 [LICENSE](LICENSE)，著作權人 game76420）。

## 開始使用

Windows：輕量包解壓到全新資料夾（勿覆蓋舊版），雙擊
`啟動GUI.bat`，確認視窗標題含「v41（第四十一輪）」，
開啟 VB1–VB4 16-bit 程式 .exe 後按「開始解碼」。需 Python 3（勾選 tcl/tk）。

```bash
python3 vb1_decoder.py <程式.exe> --out <輸出目錄>          # CLI，版本自動判定
python3 vb1_decoder.py <程式.exe> --export-project <目錄>  # 匯出 VB 專案＋復原報告
python3 vb1_decoder.py <檔案> --scan                       # 格式掃描
python3 vb1_gui.py [程式.exe]                              # 繁中 GUI
```

AI agent 請先讀 `vb1_decoder/DECODER_README.md`「給 AI 的
使用說明」節（跑法、輸出判讀、證據分級、還原率口徑、硬邊界）。

## 畫面（第四十一輪，逐張分開）

BURGLAR 表單預覽（新盲測 VB1）：

![BURGLAR](screenshots/formpreview-burglar-vb1-v41.png)

EASY3D2 表單預覽（新盲測 VB2）：

![EASY3D2](screenshots/formpreview-easy3d2-vb2-v41.png)

CHARTS 表單預覽（新盲測 VB3）：

![CHARTS](screenshots/formpreview-charts-vb3-v41.png)

TRUCKLOG 表單預覽（新盲測 VB4，全選單表單修復）：

![TRUCKLOG](screenshots/formpreview-trucklog-vb4-v41.png)

QUOTEDAY 偽 Basic 結構化實解（VB4 Select Case）：

![偽 Basic](screenshots/pseudo-basic-quoteday-vb4-v41.png)

## 量化對照（v40 → v41）

| 組 | v40 | v41 | desync |
|---|---|---|---|
| 同 509 支 | 94.65% | **{pct('all509')}** | 0 |
| 主 31 VB2/VB3 | 99.88% / 100.00% | **{pct('main31_VB2')} / {pct('main31_VB3')}** | 0 |
| 完整簽名（證實） | 99.05% | **99.05%**（含推定 99.83%） | 0 |
| 新盲測 15 支 VB1–3 | 97.00%（v40 本體） | **{pct('blind41')}** | 0 |
| 全 524 支 | — | **{pct('all524')}** | 0 |
| VB4 16-bit（另列） | 偽 Basic 949/1,232＝77.0% | **thunk 600/604、偽 Basic 1,195/1,232、結構化 If 1,046/Select 23、IID 7,224 證實** | 0 |

Declare 型別完整證實 46.32%（含轉移推定 100% 分開計）、
匯出 strict 2,929,439/2,929,469（370 支分批，IDE 實開未測）。
回歸 test_decoder 255/test_samples 215 ALL PASS、test_gui 86 PASS。

## 誠實邊界

VB2/VB3 程序/變數真名不在 exe 內，顯示名為推定；Tier B
推定不計 restored；z-order、疊頁預設頁、字族替代為推定；
完成度為公式口徑，不宣稱逐字原始碼還原；VB4 member 真名未解；專案匯出 IDE 可開
未實測、VB2/3 Declare Alias 未解；Windows 真機
GUI 未測（截圖為 Xvfb 模擬環境）。
'''
open(os.path.join(REPO, "README.md"), "w", encoding="utf-8").write(readme)
print("README.md", len(readme))
