#!/usr/bin/env python3
"""v27-C 稽核：掃 v26 46 專案匯出，找格式值域偏差（只讀）。"""
import collections, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
EXP = os.path.join(ROOT, "work_v26/d_pack/exports_v26")
props = collections.Counter()
vals = collections.defaultdict(collections.Counter)
classes = collections.Counter()
comment_in_design = 0
design_lines = 0
bas_first = collections.Counter()
proj_lines = collections.Counter()
float_vals = collections.Counter()
neg_vals = collections.Counter()
for proj in sorted(os.listdir(EXP)):
    d = os.path.join(EXP, proj)
    if not os.path.isdir(d):
        continue
    for f in sorted(os.listdir(d)):
        p = os.path.join(d, f)
        low = f.lower()
        if low.endswith((".mak", ".vbp")):
            for ln in open(p, "rb").read().decode("latin1").splitlines():
                proj_lines[ln.split("=")[0] if "=" in ln else "<bare>"] += 1
        if low.endswith(".bas"):
            lines = open(p, "rb").read().decode("latin1").splitlines()
            bas_first[lines[0][:40] if lines else "<empty>"] += 1
        if not low.endswith(".frm"):
            continue
        depth = 0
        stack = []
        for raw in open(p, "rb").read().decode("latin1").splitlines():
            s = raw.strip()
            m = re.match(r"Begin\s+(\S+)\s+(\S+)$", s)
            if m:
                classes[m.group(1)] += 1
                stack.append(m.group(1)); depth += 1; continue
            if s.startswith("BeginProperty"):
                stack.append("BeginProperty"); depth += 1; continue
            if s in ("End", "EndProperty"):
                depth -= 1
                if stack: stack.pop()
                continue
            if depth > 0:
                design_lines += 1
                if s.startswith("'"):
                    comment_in_design += 1
                    continue
                m = re.match(r"([A-Za-z_]\w*)\s*=\s*(.+)$", s)
                if m:
                    prop, val = m.group(1), m.group(2).strip()
                    props[prop] += 1
                    # 值形狀分類
                    v = re.sub(r"\s*'.*$", "", val).strip()
                    if v.startswith('"') and ".frx" in v.lower():
                        shape = "frx-quoted"
                    elif ".FRX:" in v:
                        shape = "frx-bare"
                    elif v.startswith('"'):
                        shape = "string"
                    elif v.startswith("&H"):
                        shape = "hex"
                    elif re.fullmatch(r"-?\d+", v):
                        shape = "int"
                        if int(v) < 0 and v not in ("-1",):
                            neg_vals[(prop, v)] += 1
                    elif re.fullmatch(r"-?\d+\.\d+(e[+-]?\d+)?", v, re.I):
                        shape = "float"; float_vals[(prop, v)] += 1
                    else:
                        shape = "OTHER:" + v[:30]
                    vals[prop][shape] += 1
print("design_lines", design_lines, "comment_in_design", comment_in_design)
print("\n== classes ==")
for k, c in classes.most_common(60):
    print(c, k)
print("\n== props with OTHER / mixed shapes ==")
for prop in sorted(props):
    shapes = vals[prop]
    if any(s.startswith("OTHER") for s in shapes) or len(shapes) > 2:
        print(prop, props[prop], dict(shapes))
print("\n== all props (count, shapes) ==")
for prop, c in props.most_common():
    print(c, prop, dict(vals[prop]))
print("\n== negative non -1 ==")
for k, c in neg_vals.most_common(40):
    print(c, k)
print("\n== float examples ==")
for k, c in float_vals.most_common(40):
    print(c, k)
print("\n== bas first lines ==")
for k, c in bas_first.most_common():
    print(c, repr(k))
print("\n== project line keys ==")
for k, c in proj_lines.most_common():
    print(c, k)
