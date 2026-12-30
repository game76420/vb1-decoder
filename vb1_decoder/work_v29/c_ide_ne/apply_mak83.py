#!/usr/bin/env python3
"""v29-C MAK 8.3 檔名修正（只改同目錄副本）。
證據/依據：VB2/VB3 IDE 在 Win3.1/FAT 8.3 檔名環境，.MAK 清單與
.FRM 內 .FRX 參照皆為 8.3 檔名（真專案 SCROLL-1.MAK 等既有對照）；
表單 Name 可達 40 字但檔名不可。v28 匯出稽核：45 個 MAK 專案中
33 個含非 8.3 檔名、共 178 檔（OrderForm.FRM、frmAlarmSet.FRX…），
在原生 VB3 環境無法以該檔名開啟/參照。修正：非 VB6 目標表單/BAS/
專案檔名截斷至 8 字、碰撞以數字尾綴唯一化；表單 Name、IconForm、
Title 不變；FRX 檔名與 FRM 內參照隨 fname 一致。VB6 目標不動
（Win95+ 長檔名）。IDE 實開未測。"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "vb1_decoder.py")
s = open(P, encoding="utf-8").read()

helper = '''

def _exp_filename(base, ext, used_names, target_vb6):
    """匯出檔名：VB6 長檔名原樣；VB2/VB3 截斷 8.3 並唯一化
    （碰撞時尾字改數字，如 ORDERFOR.FRM、ORDERFO2.FRM）。
    used_names 為小寫檔名集合，呼叫端負責加入回傳值。"""
    if target_vb6:
        fname = base + ext
        n = 2
        while fname.lower() in used_names:
            fname = f"{base}{n}" + ext
            n += 1
        return fname
    stem = base[:8]
    fname = stem + ext
    n = 2
    while fname.lower() in used_names:
        tail = str(n)
        fname = stem[:8 - len(tail)] + tail + ext
        n += 1
    return fname
'''
anchor = "\n\ndef export_project(exe_path, report, out_dir):"
assert s.count(anchor) == 1
s = s.replace(anchor, helper + anchor)

old = """        fname = base + (".frm" if target_vb6 else ".FRM")
        n = 2
        while fname.lower() in used_names:
            fname = f"{base}{n}" + (".frm" if target_vb6 else ".FRM")
            n += 1
        used_names.add(fname.lower())"""
new = """        fname = _exp_filename(base, ".frm" if target_vb6 else ".FRM",
                              used_names, target_vb6)
        used_names.add(fname.lower())"""
assert s.count(old) == 1
s = s.replace(old, new)

old = """        fname = base + (".bas" if target_vb6 else ".BAS")
        n = 2
        while fname.lower() in used_names:
            fname = f"{base}{n}" + (".bas" if target_vb6 else ".BAS")
            n += 1
        used_names.add(fname.lower())"""
new = """        fname = _exp_filename(base, ".bas" if target_vb6 else ".BAS",
                              used_names, target_vb6)
        used_names.add(fname.lower())"""
assert s.count(old) == 1
s = s.replace(old, new)

old = '        proj_file = proj + ".MAK"'
new = '        proj_file = _exp_filename(proj, ".MAK", used_names, False)'
assert s.count(old) == 1
s = s.replace(old, new)
open(P, "w", encoding="utf-8").write(s)
print("ok")
