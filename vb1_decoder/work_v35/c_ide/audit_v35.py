#!/usr/bin/env python3
"""v35-C 匯出稽核：exports_v34（235 支）設計段逐欄值域/格式盤點，
供 strict 擴項與修正依據。只讀匯出文字。"""
import collections, json, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
EXP = os.path.join(ROOT, "work_v34/c_ide_ne/exports_v34")
ENUM = {"BorderStyle", "Alignment", "ScaleMode", "Appearance",
        "WindowState", "StartUpPosition", "MousePointer", "DragMode",
        "ScrollBars", "Style", "DrawMode", "DrawStyle", "FillStyle",
        "Shape", "LinkMode", "MultiSelect", "BackStyle", "BorderWidth",
        "NegotiatePosition", "PaletteMode", "OLEDropMode", "DragIcon"}
def main():
    stats = collections.Counter()
    enum_vals = collections.defaultdict(collections.Counter)
    enum_by_class = collections.defaultdict(collections.Counter)
    bool_vals = collections.defaultdict(collections.Counter)
    prop_names = collections.Counter()
    classes = collections.Counter()
    linktopic = collections.Counter()
    pad = collections.Counter()
    long_props = collections.Counter()
    for proj in sorted(os.listdir(EXP)):
        pdir = os.path.join(EXP, proj)
        if not os.path.isdir(pdir):
            continue
        stats["projects"] += 1
        for fn in sorted(os.listdir(pdir)):
            if not fn.lower().endswith(".frm"):
                continue
            data = open(os.path.join(pdir, fn), "rb").read()
            text = data.decode("latin1")
            is_vb6 = text.startswith("VERSION 5.00")
            stats["frm_vb6" if is_vb6 else "frm_vb23"] += 1
            stack = []
            design = True
            depth = 0
            for ln in text.split("\n"):
                s = ln.strip().rstrip("\r")
                if not design:
                    break
                bm = re.match(r"Begin\s+(\S+)\s+(\S+)\s*$", s)
                if bm:
                    classes[bm.group(1)] += 1
                    stack.append(bm.group(1))
                    depth += 1
                    continue
                if s.startswith("BeginProperty"):
                    stack.append("BeginProperty")
                    depth += 1
                    continue
                if s in ("End", "EndProperty"):
                    if stack:
                        stack.pop()
                    depth -= 1
                    if depth == 0:
                        design = False
                    continue
                pm = re.match(r"^(\s*)([A-Za-z_]\w*)(\s*)=(\s*)(.+)$",
                              ln.rstrip("\r"))
                if pm and stack:
                    indent, prop, padw, sp, val = pm.groups()
                    prop_names[prop] += 1
                    pad[(len(prop) + len(padw), len(sp))] += 1
                    if len(prop) > 16:
                        long_props[prop] += 1
                    v0 = val.split("'")[0].strip()
                    cls = stack[-1] if stack else "?"
                    if prop in ENUM:
                        enum_vals[prop][v0] += 1
                        enum_by_class[(cls, prop)][v0] += 1
                    if v0 in ("-1", "0"):
                        bool_vals[prop][v0] += 1
                    if prop == "LinkTopic":
                        linktopic[(is_vb6, v0, "[generated]" in val)] += 1
    out = {"stats": dict(stats),
           "pad": {str(k): v for k, v in pad.most_common(10)},
           "long_props": long_props.most_common(30),
           "classes_top": classes.most_common(40),
           "prop_names_top": prop_names.most_common(40),
           "enum_vals": {k: dict(v.most_common()) for k, v in
                         sorted(enum_vals.items())},
           "enum_outliers": {str(k): dict(v) for k, v in
                             sorted(enum_by_class.items())
                             if any(not re.fullmatch(r"-?\d+", x)
                                    or int(x) < 0 or int(x) > 16
                                    for x in v)},
           "bool_only_props": {k: dict(v) for k, v in sorted(bool_vals.items())
                               if sum(v.values()) >= 20},
           "linktopic": {str(k): v for k, v in linktopic.most_common(20)}}
    json.dump(out, open(os.path.join(os.path.dirname(__file__),
                                     "audit_v35.json"), "w"),
              ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1)[:9000])
if __name__ == "__main__":
    main()
