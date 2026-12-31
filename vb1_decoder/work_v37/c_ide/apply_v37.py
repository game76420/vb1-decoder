#!/usr/bin/env python3
"""v37-C patch 套用 (decoder IDE 風險深化 + strict 新檢查)。
原版值保留不改值; 檢查器口徑/新檢查分母增加分開揭露。"""
import re

# ---- decoder ----
p = "vb1_decoder.py"; s = open(p, encoding="utf-8").read()
old = '''        for nm, cs in sorted(by_name.items()):
            if len(cs) > 1 and not all("Index" in c["props"]
                                       for c in cs):
                risks.append({
                    "file": fname, "kind": "dup_name_no_index",
                    "detail": f"同名 {cs[0]['name']} x{len(cs)} "
                              "未全有 Index（"
                              + ", ".join(c["class"] for c in cs)
                              + "）"})
    return risks'''
new = '''        for nm, cs in sorted(by_name.items()):
            if len(cs) > 1 and not all("Index" in c["props"]
                                       for c in cs):
                risks.append({
                    "file": fname, "kind": "dup_name_no_index",
                    "detail": f"同名 {cs[0]['name']} x{len(cs)} "
                              "未全有 Index（"
                              + ", ".join(c["class"] for c in cs)
                              + "）"})
        # 第三十七輪 C：IDE 載入風險盤點深化。以下皆原版值保留、
        # 僅盤點；v36 exports 277 支稽核（audit_fields_v37）：
        # 名稱識別字不良 0/37,244、名長 max 29、同名 Index 重複
        # 0/9,054、TabIndex/Index 負值 0、程序重名 0/24,190、
        # 行長 max 994（<1024）、單表單控制項名 max 154（<254）。
        # TabIndex 缺號 725/1,918 表單普遍存在（原版常態，
        # 非風險，不列）。新種類為未來樣本防護，觸發即揭露。
        seen_idx = {}
        for c in controls:
            nm = c["name"]
            if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", nm) \\
                    or len(nm) > 40:
                risks.append({
                    "file": fname, "kind": "invalid_name",
                    "detail": f"{c['class']} 名 {nm}（非合法識別字"
                              "或長度 >40，IDE 可能拒絕）"})
            for prop, kind in (("TabIndex", "tabindex_negative"),
                               ("Index", "index_negative")):
                v = c["props"].get(prop)
                if v is not None:
                    v = v.split("'")[0].strip()
                    if re.fullmatch(r"-\\d+", v):
                        risks.append({
                            "file": fname, "kind": kind,
                            "detail": f"{c['class']} {nm} "
                                      f"{prop}={v}（負值，"
                                      "IDE 可能拒絕/重編號）"})
            iv = c["props"].get("Index")
            if iv is not None:
                iv = iv.split("'")[0].strip()
                key = (nm.lower(), iv)
                if key in seen_idx:
                    risks.append({
                        "file": fname, "kind": "index_dup",
                        "detail": f"同名 {nm} Index={iv} 重複"
                                  "（控制項陣列索引衝突，"
                                  "IDE 可能拒絕）"})
                seen_idx[key] = 1
        if len(by_name) > 254:
            risks.append({
                "file": fname, "kind": "control_name_count_over",
                "detail": f"控制項名 {len(by_name)} 個 >254"
                          "（VB 表單上限，IDE 可能拒絕）"})
        procs = re.findall(
            r"(?mi)^\\s*(?:Public\\s+|Private\\s+)?"
            r"(?:Sub|Function)\\s+(\\w+)", text)
        seen_proc = set()
        for pn in procs:
            if pn.lower() in seen_proc:
                risks.append({
                    "file": fname, "kind": "duplicate_proc",
                    "detail": f"程序 {pn} 同表單重名"
                              "（IDE 編譯錯誤）"})
            seen_proc.add(pn.lower())
        long_lines = [len(x) for x in text.split("\\n")
                      if len(x.rstrip("\\r")) > 1024]
        if long_lines:
            risks.append({
                "file": fname, "kind": "long_line",
                "detail": f"{len(long_lines)} 行 >1024 字元"
                          f"（最長 {max(long_lines)}，"
                          "IDE 行長上限）"})
    return risks'''
assert s.count(old) == 1; s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
print("decoder patched")

# ---- strict checker ----
p = "strict_checker_v37.py"; s = open(p, encoding="utf-8").read()
old = '''                    if prop in ("Interval","MaxLength","DrawWidth",
                                "BorderWidth","Columns","HelpContextID"):
                        chk("frm_nonnegative_prop",_iv>=0,
                            f"{fname} {_cls}.{prop}={_v0}")'''
new = old + '''
                    # v37-C: 逐欄值域擴項 (公開規格+277支稽核
                    # audit_fields_v37: TabIndex 22,708/Index
                    # 9,054 全非負、Interval max 65,000、
                    # MaxLength max 4,096; 新檢查分母增加,
                    # 非匯出品質提升, 分開揭露)
                    if prop=="Interval":
                        chk("frm_interval_max",_iv<=65535,
                            f"{fname} {_cls}.Interval={_v0}")
                    if prop=="MaxLength" and _cls.rsplit(".",1)[-1]=="TextBox":
                        chk("frm_maxlength_max",_iv<=65535,
                            f"{fname} {_cls}.MaxLength={_v0}")'''
assert s.count(old) == 1; s = s.replace(old, new)
# _seen_index init per form + per-file checks
old = "        depth=0; root=None; names={}; frx_spans={}; design_done=False"
new = old + "\n        _seen_index=set()  # v37-C frm_index_unique"
assert s.count(old) == 1; s = s.replace(old, new)
old = '''        chk("frm_blocks_closed",depth==0,f"{fname} depth={depth}")'''
new = '''        # v37-C: 行長上限 1024 (稽核 max 994) 與單表單控制項
        # 名上限 254 (稽核 max 154); 每表單各計 1 項避免灌分母
        chk("frm_line_length",
            all(len(x.rstrip("\\r"))<=1024 for x in flines),
            fname+" line>1024")
        chk("frm_control_name_count",len(names)<=254,
            f"{fname} control names {len(names)}>254")
''' + old
assert s.count(old) == 1; s = s.replace(old, new)
old = '''        chk("bas_crlf",_lines_crlf(data),f+" not CRLF")'''
new = old + '''
        chk("bas_line_length",  # v37-C 同 frm_line_length
            all(len(x.rstrip("\\r"))<=1024
                for x in text.split("\\n")),f+" line>1024")'''
assert s.count(old) == 1; s = s.replace(old, new)
# TabIndex/Index 非負與唯一: 全類別 (含 VBX) 檢查, 另開區塊
old2 = """                if prop in ("Left","Top","ClientLeft","ClientTop","""
new2 = """                # v37-C: TabIndex/Index 全類別 (含 VBX) 非負/唯一
                if re.fullmatch(r"-?\\d+",_v0) and prop in ("TabIndex","Index"):
                    _iv2=int(_v0)
                    if prop=="TabIndex":
                        chk("frm_tabindex_nonneg",_iv2>=0,
                            f"{fname} {_cls}.TabIndex={_v0}")
                    else:
                        chk("frm_index_nonneg",_iv2>=0,
                            f"{fname} {_cls}.Index={_v0}")
                        _ik=(stack[-1][2].lower(),_iv2) if stack else None
                        chk("frm_index_unique",_ik not in _seen_index,
                            f"{fname} dup {_cls} Index={_v0}")
                        if _ik: _seen_index.add(_ik)
""" + old2
assert s.count(old2)==1; s=s.replace(old2,new2)
open(p, "w", encoding="utf-8").write(s)
print("strict patched")

# ---- decoder WinLite blocker 同步 v37 否證 ----
p="vb1_decoder.py"; s=open(p,encoding="utf-8").read()
old='""皆 exact=0，維持僅偵測",'
new=('""皆 exact=0；v37-C PKZIP Shrink/Implode（unzip 實解，'
     'Reduce unzip 不支援未測）、LZW 網格（408 組×2）、'
     'Okumura ring-buffer LZSS（1,836 組×2）、'
     'LZF/FastLZ L1/LZJB 皆 exact=0，維持僅偵測",')
assert s.count(old)==1, s.count(old); s=s.replace(old,new)
open(p,"w",encoding="utf-8").write(s)
print("winlite blocker synced")
