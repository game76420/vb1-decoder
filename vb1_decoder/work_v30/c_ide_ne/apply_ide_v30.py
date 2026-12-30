#!/usr/bin/env python3
"""v30-C IDE 匯出 patch（只改本目錄 vb1_decoder.py 副本）。
VBX 清單字串掃描前綴假影修正：RCDATA1 專案表記錄在檔名前有
結構 byte（GroceryMgr200 全 VBX 前綴 'W'、qfcs 'G'，記錄
'C'+len+... 靜態證據），字串掃描把該 byte 併入檔名
（WTOOLBUTN.VBX 9 字、WSPIN/WGRID/W3DLABEL 錯名）。
去前綴條件（保守）：去 1 字後為已知 VBX 檔名宇宙
（_EXP_VBX_CLASS_FILES 值）且同前綴至少 2 項，或 stem>8
（Win3.1 8.3 不可能）且去前綴後合 8.3。計數明標推定。
IDE 實開未測。"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "vb1_decoder.py")
s = open(P, encoding="utf-8").read()

def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80])
    s = s.replace(old, new)

rep("        self.vbx_invalid_dropped = 0  # v27-C 非法 VBX 檔名行丟棄數",
    "        self.vbx_invalid_dropped = 0  # v27-C 非法 VBX 檔名行丟棄數\n"
    "        self.vbx_prefix_stripped = 0  # v30-C 清單掃描前綴假影去前綴數（推定）")

rep('''    original_files = (report.get("project") or {}).get("files") or []
    vbx_files = []
    for f in original_files:
        base_f = os.path.basename(str(f)).upper()
        if base_f.endswith(".VBX") and base_f not in vbx_files:
            # 第二十七輪 C：垃圾前綴項（#GGRID.VBX 等清單偏移
            # 重複）不是合法檔名，寫入 MAK 只會讓 IDE 找不到
            # 檔案；丟棄並計數，真 VBX 由另列項/類別推定涵蓋。
            if re.fullmatch(r"[A-Z0-9_][A-Z0-9_ -]*\\.VBX", base_f):
                vbx_files.append(base_f)
            else:
                stats.vbx_invalid_dropped += 1''',
'''    original_files = (report.get("project") or {}).get("files") or []
    # 第三十輪 C：清單字串掃描前綴假影。RCDATA1 專案表記錄
    # 'C'+len+... 結構 byte 緊貼檔名前，掃描併入首字
    # （GroceryMgr200: W3DLABEL/WSPIN/WGRID/WTOOLBUTN 全 'W'
    # 前綴，真檔 3DLABEL/SPIN/GRID/TOOLBUTN 隨包證實；
    # qfcs: GTOOLBUTT/GSTATUS 'G' 前綴，真檔 toolbutt.vbx）。
    # 保守去前綴：去 1 字後屬已知 VBX 檔名宇宙且同前綴
    # >=2 項，或 stem>8（8.3 不可能）且去後合 8.3。推定明標。
    _known_vbx = {c for cands in _EXP_VBX_CLASS_FILES.values()
                  for c in cands}
    _orig_vbx = [os.path.basename(str(f)).upper()
                 for f in original_files
                 if os.path.basename(str(f)).upper()
                 .endswith((".VBX", ".DLL"))]
    from collections import Counter as _Counter
    _prefix_n = _Counter(x[0] for x in _orig_vbx if x)
    vbx_files = []
    for f in original_files:
        base_f = os.path.basename(str(f)).upper()
        if base_f.endswith(".VBX"):
            _stem = base_f[:-4]
            _stripped = base_f[1:]
            if (len(_stem) > 1 and _stripped in _known_vbx
                    and _prefix_n[base_f[0]] >= 2) or (
                    len(_stem) > 8 and base_f[0].isalpha()
                    and len(_stripped) - 4 <= 8
                    and re.fullmatch(
                        r"[A-Z0-9_][A-Z0-9_ -]*\\.VBX", _stripped)):
                base_f = _stripped
                stats.vbx_prefix_stripped += 1
        if base_f.endswith(".VBX") and base_f not in vbx_files:
            # 第二十七輪 C：垃圾前綴項（#GGRID.VBX 等清單偏移
            # 重複）不是合法檔名，寫入 MAK 只會讓 IDE 找不到
            # 檔案；丟棄並計數，真 VBX 由另列項/類別推定涵蓋。
            if re.fullmatch(r"[A-Z0-9_][A-Z0-9_ -]*\\.VBX", base_f):
                vbx_files.append(base_f)
            else:
                stats.vbx_invalid_dropped += 1''')
rep('''        _tabs = re.findall(r"(?m)^\\s*TabIndex\\s*=\\s*(-?\\d+)",
                           ftext)
        chk("frm_tabindex_unique", len(_tabs) == len(set(_tabs)))''',
'''        # v30-C: TabIndex 唯一以同容器為範圍（跨容器重複為
        # 原版合法：BLINC CardFile、GTG Program 證據）
        _tab_stack = []
        _tab_seen = {}
        for _ln in ftext.splitlines():
            _s = _ln.strip()
            _bm = re.match(r"Begin\\s+(\\S+)\\s+(\\S+)\\s*$", _s)
            if _bm:
                _tab_stack.append(_bm.group(2))
                continue
            if _s == "End" and _tab_stack:
                _tab_stack.pop()
                continue
            _tm = re.match(r"TabIndex\\s*=\\s*(-?\\d+)", _s)
            if _tm and len(_tab_stack) >= 2:
                _tab_seen.setdefault(
                    "/".join(_tab_stack[:-1]), []).append(
                    _tm.group(1))
        chk("frm_tabindex_unique",
            all(len(v) == len(set(v))
                for v in _tab_seen.values()))''')
open(P, "w", encoding="utf-8").write(s)
print("patched", P, len(s))
