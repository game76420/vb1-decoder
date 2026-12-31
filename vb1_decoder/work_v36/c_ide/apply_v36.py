#!/usr/bin/env python3
"""v36-C 解碼器套用: backup_v35_decoder.py -> vb1_decoder.py (本目錄副本)。
1. 匯出 IDE 載入風險盤點 (原版值保留不改值): TabIndex 同容器重複、
   情境關鍵字/屬性名控制項名 (Text/Option/Index 原版證據)、
   表單/控制項同名、同名無 Index。寫入 export_stats.ide_risks
   與復原報告.md 專節。IDE 實開未測明標。
2. winlite_layout blocker 同步 v36-C 否證家族。"""
import os, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
shutil.copyfile(os.path.join(HERE, "backup_v35_decoder.py"),
                os.path.join(HERE, "vb1_decoder.py"))
p = os.path.join(HERE, "vb1_decoder.py")
s = open(p, encoding="utf-8").read()

def rep(old, new):
    global s
    assert s.count(old) == 1, old[:80]
    s = s.replace(old, new)

# --- 1. _exp_ide_risks 函式 (置於 export_project 前) ---
rep('def export_project(exe_path, report, out_dir):',
    '''# 第三十六輪 C：IDE 載入風險盤點。原版二進位值一律保留不改值
# （TabIndex 重編號/改名會破壞原版語意與程式碼引用），改為逐項
# 盤點寫入復原報告，讓使用者在 IDE 開啟前知道哪些表單可能被
# IDE 提示/重編號/拒絕。證據：256 支匯出 strict 失敗 28 項中
# TabIndex 同容器重複 21 檔/27 組為原版值（序列多為 0..n-1 僅
# 一組重複+一號缺漏）；Text/Option/Index 為原版控制項名
# （WMORTPRO TextBox 陣列 Text+Text_Change 事件、KICKSTAR
# Menu Option、BLINC Menu Index），情境關鍵字非保留字；
# DISKERS Form/Label 同名 Progress 為原版值。真 designer 文字
# FRM 66 檔（v36 擴大盤點）TabIndex 重複/保留字名皆 0。
# IDE 載入容忍度無公開證據、本機無 IDE，實開未測不宣稱可開。
_EXP_CONTEXTUAL_NAMES = {"Text", "Option", "Index"}
_EXP_RESERVED_NAMES = {
    "Type", "Name", "Caption", "Value", "Count", "Left", "Top",
    "Width", "Height", "Enabled", "Visible", "Tag", "Parent",
    "Object", "Sub", "Function", "End", "If", "Then", "Else",
    "For", "Next", "While", "Do", "Loop", "Select", "Case",
    "Dim", "As", "String", "Integer", "Long", "Boolean",
    "Variant", "Const", "Public", "Private", "Static",
    "Declare", "Explicit", "Attribute", "Begin"}


def _exp_ide_risks(form_texts):
    """form_texts: [(檔名, FRM 文字)]。回風險清單 dict
    {file, kind, detail}，原版值保留、僅盤點。"""
    risks = []
    for fname, text in form_texts:
        parsed = parse_text_frm(text)
        root = parsed.get("root")
        if not root:
            continue
        controls = []

        def walk(node, path):
            kids = [c for c in node["children"]
                    if c["class"] != "BeginProperty"]
            by_tab = {}
            for c in kids:
                controls.append(c)
                tab = c["props"].get("TabIndex")
                if tab is not None:
                    tab = tab.split("'")[0].strip()
                    by_tab.setdefault(tab, []).append(
                        f"{c['class']} {c['name']}")
            for tab, names in sorted(by_tab.items()):
                if len(names) > 1:
                    risks.append({
                        "file": fname, "kind": "tabindex_dup",
                        "detail": f"容器 {path} TabIndex={tab} 重複: "
                                  + ", ".join(names)})
            for c in kids:
                walk(c, path + "/" + c["name"])

        walk(root, root["name"])
        by_name = {}
        for c in controls:
            by_name.setdefault(c["name"].lower(), []).append(c)
            if c["name"] in _EXP_CONTEXTUAL_NAMES:
                risks.append({
                    "file": fname, "kind": "contextual_name",
                    "detail": f"{c['class']} 名 {c['name']}（情境"
                              "關鍵字/屬性名，原版證據有例，"
                              "IDE 容忍度未測）"})
            elif c["name"] in _EXP_RESERVED_NAMES:
                risks.append({
                    "file": fname, "kind": "reserved_name",
                    "detail": f"{c['class']} 名 {c['name']}（保留字/"
                              "屬性名，無原版證據先例，"
                              "IDE 可能拒絕）"})
            if c["name"].lower() == root["name"].lower():
                risks.append({
                    "file": fname, "kind": "form_control_same_name",
                    "detail": f"{c['class']} {c['name']} 與表單同名"
                              "（原版值，IDE 容忍度未測）"})
        for nm, cs in sorted(by_name.items()):
            if len(cs) > 1 and not all("Index" in c["props"]
                                       for c in cs):
                risks.append({
                    "file": fname, "kind": "dup_name_no_index",
                    "detail": f"同名 {cs[0]['name']} x{len(cs)} "
                              "未全有 Index（"
                              + ", ".join(c["class"] for c in cs)
                              + "）"})
    return risks


def export_project(exe_path, report, out_dir):''')

# --- 2. export_project 收集 form_texts 並寫入 stats ---
rep('''    used_modules = set()
    form_files = []''',
    '''    used_modules = set()
    form_files = []
    form_texts = []  # v36-C IDE 風險盤點用''')
rep('''        text, frx_data = _exp_render_form(version, form, module, stats,
                                          target_vb6, fname)''',
    '''        text, frx_data = _exp_render_form(version, form, module, stats,
                                          target_vb6, fname)
        form_texts.append((fname, text))''')
rep('''    result = stats.as_dict()
    result.update({"vb_version": version, "target": "VB6" if target_vb6''',
    '''    result = stats.as_dict()
    _ide_risks = _exp_ide_risks(form_texts)
    result["ide_risks"] = _ide_risks
    result["ide_risk_count"] = len(_ide_risks)
    result["ide_risk_forms"] = len({r["file"] for r in _ide_risks})
    result.update({"vb_version": version, "target": "VB6" if target_vb6''')

# --- 3. 復原報告 IDE 風險專節 ---
rep('''    lines += [
        "",
        "## 明標與未解", "",''',
    '''    lines += ["", "## IDE 載入風險盤點（原版值保留，IDE 實開未測）",
              ""]
    _risks = st.get("ide_risks") or []
    if _risks:
        lines.append(
            f"- 共 {len(_risks)} 項 / {st.get('ide_risk_forms', 0)} "
            "檔。以下皆原版二進位值，未改值/未改名（改值會破壞"
            "原版語意與程式碼引用）；IDE 載入時可能提示、自動"
            "重編號或拒絕，容忍度無公開證據、本機無 IDE 實測，"
            "不宣稱可直接開啟。")
        for r in _risks:
            lines.append(f"- `{r['file']}` [{r['kind']}] {r['detail']}")
    else:
        lines.append("- 無（TabIndex 同容器無重複、無情境關鍵字/"
                     "保留字控制項名、無表單/控制項同名、"
                     "無同名缺 Index）。格式層級盤點，"
                     "IDE 實開未測，不宣稱可直接開啟。")
    lines += [
        "",
        "## 明標與未解", "",''')


# --- 4. winlite_layout blocker 同步 v36-C 否證 ---
rep('"皆 exact=0，維持僅偵測",',
    '"皆 exact=0；v36-C OPTLOADER/PKLite NE/PackWin 文法重用、"'
    '"LZO1X-1 形、word-token LZ（256 組×2）、LZ78、BPE、"'
    '"預置字典（seg1 明文）flag-LZSS、DEFLATE+預置字典 "'
    '"皆 exact=0，維持僅偵測",')

open(p, "w", encoding="utf-8").write(s)
print("vb1_decoder.py v36 written", len(s))

