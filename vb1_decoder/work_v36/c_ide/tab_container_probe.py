#!/usr/bin/env python3
"""TabIndex 容器語意假設試算 (exports_integrated 256 支):
舊: 直接父層為容器。新: 最近的 VB 容器祖先
(Form/MDIForm/Frame/PictureBox 含 VB. 前綴) 為 tab 容器,
VBX 面板 (SSPanel/SSFrame/Frame3D 等) 透明。
另試變體: PictureBox 不算容器。"""
import collections, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
EXP = os.path.join(ROOT, "work_v35/exports_integrated")
CONTAINERS = {"Form", "MDIForm", "Frame", "PictureBox"}
CONTAINERS_NOPIC = {"Form", "MDIForm", "Frame"}

def parse(text):
    nodes, stack = [], []
    for ln in text.split("\n"):
        s = ln.strip().rstrip("\r")
        m = re.match(r"Begin\s+(\S+)\s+(\S+)\s*$", s)
        if m:
            n = {"cls": m.group(1), "name": m.group(2),
                 "ancestors": [(a["cls"], a["name"]) for a in stack],
                 "props": {}}
            nodes.append(n); stack.append(n); continue
        if s.startswith("BeginProperty"):
            stack.append({"cls": "BeginProperty", "name": "Font",
                          "ancestors": [], "props": {}}); continue
        if s in ("End", "EndProperty"):
            if stack: stack.pop()
            if not stack: break
            continue
        pm = re.match(r"([A-Za-z_]\w*)\s*=\s*(.*)$", s)
        if pm and stack:
            stack[-1]["props"][pm.group(1)] = pm.group(2).split("'")[0].strip()
    return nodes

def dup_forms(nodes, mode):
    by = collections.defaultdict(list)
    for n in nodes[1:]:
        if "TabIndex" not in n["props"] or n["cls"] == "BeginProperty":
            continue
        if mode == "old":
            key = n["ancestors"][-1][1] if n["ancestors"] else None
        else:
            cont = CONTAINERS if mode == "new" else CONTAINERS_NOPIC
            key = None
            for cls, nm in reversed(n["ancestors"]):
                if cls.rsplit(".", 1)[-1] in cont:
                    key = nm; break
            if key is None:
                key = n["ancestors"][0][1] if n["ancestors"] else None
        by[key].append((n["props"]["TabIndex"], n["cls"], n["name"]))
    bad = []
    for key, vals in by.items():
        c = collections.Counter(v for v, _, _ in vals)
        for v, cnt in c.items():
            if cnt > 1:
                bad.append((key, v, [(cl, nm) for vv, cl, nm in vals if vv == v]))
    return bad

tot = collections.Counter(); detail = collections.defaultdict(list)
for proj in sorted(os.listdir(EXP)):
    pdir = os.path.join(EXP, proj)
    for fn in sorted(os.listdir(pdir)):
        if not fn.lower().endswith(".frm"): continue
        nodes = parse(open(os.path.join(pdir, fn), "rb").read().decode("latin1"))
        for mode in ("old", "new", "nopic"):
            bad = dup_forms(nodes, mode)
            tot[f"{mode}_forms"] += bool(bad)
            tot[f"{mode}_groups"] += len(bad)
            if bad: detail[mode].append((proj, fn, bad))
print(dict(tot))
old = {(p, f) for p, f, _ in detail["old"]}
for mode in ("new", "nopic"):
    cur = {(p, f) for p, f, _ in detail[mode]}
    print(mode, "resolved", sorted(old - cur))
    print(mode, "newly_bad", sorted(cur - old))
    for p, f, bad in detail[mode]:
        print(" ", mode, p, f, bad)
