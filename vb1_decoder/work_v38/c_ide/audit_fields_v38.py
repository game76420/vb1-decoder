#!/usr/bin/env python3
"""v38-C 候選欄位稽核: v36 exports277 + v37 exports21 全掃 (靜態)。
候選: 列舉/數值值域 (公開 VB 規格對照)、幾何正負、捲軸 Min/Max/Value
關係、Caption/Text/Tag 長、表單/模組名跨檔碰撞、控制項名=模組名、
程序名=控制項名、Boolean 擴列、Font Size/Weight、Columns、SelStart 等。"""
import collections, glob, json, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
dirs = sorted(glob.glob(os.path.join(ROOT, "work_v36/c_ide/exports_v36/*")) +
              glob.glob(os.path.join(ROOT, "work_v37/c_ide/exports_v37/*")))
dirs = [d for d in dirs if os.path.isdir(d)]
print("projects", len(dirs))
BUILTIN = {"Form","MDIForm","PictureBox","Label","Frame","CheckBox",
 "OptionButton","ComboBox","ListBox","TextBox","CommandButton","Timer",
 "DriveListBox","DirListBox","FileListBox","Shape","Line","Image",
 "Data","OLE","Menu","HScrollBar","VScrollBar"}
prop_vals = collections.defaultdict(collections.Counter)   # (cls,prop)->val
prop_num = collections.defaultdict(list)                    # prop->ints (builtin)
str_len = collections.defaultdict(list)
scroll = []        # (file,cls,Min,Max,Value,Small,Large)
geom_neg = collections.Counter(); geom_n = collections.Counter()
bool_vals = collections.defaultdict(collections.Counter)
BOOLS = {"Enabled","Visible","TabStop","AutoSize","WordWrap","MultiLine",
 "Sorted","Checked","Cancel","Default","ControlBox","MaxButton",
 "MinButton","ClipControls","KeyPreview","AutoRedraw","FontTransparent",
 "MDIChild","NegotiateMenus","ShowInTaskbar","Moveable","Locked",
 "IntegralHeight","PasswordChar","HideSelection","CausesValidation",
 "WhatsThisHelp","AutoActivate","OLEDropMode","DragMode","TabStop",
 "Stretch","AutoSize","Transparent","BorderStyle"}
proj_name_collide = []; ctrl_eq_module = []; proc_eq_ctrl = []
form_names_all = collections.Counter()
for d in dirs:
    mod_names = {}; form_roots = {}
    ctrls_by_form = {}
    for f in sorted(os.listdir(d)):
        path = os.path.join(d, f)
        if f.lower().endswith(".bas"):
            t = open(path, encoding="utf-8", errors="replace").read()
            m = re.search(r'Attribute VB_Name = "([^"]+)"', t)
            if m: mod_names[m.group(1).lower()] = (m.group(1), f)
        if f.lower().endswith((".frm",)):
            t = open(path, encoding="utf-8", errors="replace").read()
            m = re.search(r'(?m)^Begin\s+[\w.]+\s+(\S+)\s*$', t)
            if m:
                form_roots[m.group(1).lower()] = (m.group(1), f)
                form_names_all[m.group(1)] += 1
            ctrls = re.findall(r'(?m)^\s*Begin\s+[\w.]+\s+(\S+)\s*$', t)[1:]
            ctrls_by_form[f] = set(c.lower() for c in ctrls)
            procs = re.findall(r'(?mi)^\s*(?:Public\s+|Private\s+)?'
                               r'(?:Sub|Function)\s+(\w+)', t)
            for p in procs:
                if p.lower() in ctrls_by_form[f]:
                    proc_eq_ctrl.append((os.path.basename(d), f, p))
    for k in set(mod_names) & set(form_roots):
        proj_name_collide.append((os.path.basename(d), mod_names[k], form_roots[k]))
    for f, cs in ctrls_by_form.items():
        for k in cs & set(mod_names):
            ctrl_eq_module.append((os.path.basename(d), f, mod_names[k][0]))
    for f in sorted(os.listdir(d)):
        if not f.lower().endswith(".frm"): continue
        lines = open(os.path.join(d, f), encoding="utf-8",
                     errors="replace").read().split("\n")
        stack = []  # (cls,name,props dict)
        for ln in lines:
            s = ln.strip()
            m = re.match(r'Begin\s+([\w.]+)\s+(\S+)$', s)
            if m:
                stack.append([m.group(1), m.group(2), {}]); continue
            if s == "End" and stack:
                cls, name, props = stack.pop()
                base = cls.rsplit(".", 1)[-1]
                if base in ("HScrollBar", "VScrollBar"):
                    def gi(k):
                        v = props.get(k, "").split("'")[0].strip()
                        return int(v) if re.fullmatch(r"-?\d+", v) else None
                    scroll.append((os.path.basename(d) + "/" + f, cls,
                                   gi("Min"), gi("Max"), gi("Value"),
                                   gi("SmallChange"), gi("LargeChange")))
                continue
            m = re.match(r'([A-Za-z_]\w*)\s*=\s*(.*)$', s)
            if m and stack:
                prop, val = m.group(1), m.group(2).strip()
                cls = stack[-1][0]; base = cls.rsplit(".", 1)[-1]
                stack[-1][2][prop] = val
                v0 = val.split("'")[0].strip()
                if base in BUILTIN or cls.startswith("VB."):
                    if re.fullmatch(r"-?\d+", v0):
                        prop_vals[(base, prop)][int(v0)] += 1
                        prop_num[prop].append(int(v0))
                    if prop in BOOLS:
                        bool_vals[prop][v0] += 1
                if prop in ("Caption", "Text", "Tag") and val.startswith('"'):
                    str_len[prop].append(len(val))
                if prop in ("Left","Top","Width","Height","ScaleWidth",
                            "ScaleHeight","ClientWidth","ClientHeight",
                            "X1","X2","Y1","Y2"):
                    geom_n[prop] += 1
                    if re.fullmatch(r"-\d+(\.\d+)?", v0) and float(v0) < 0:
                        geom_neg[prop] += 1
                    if v0 in ("0", "0.0"):
                        geom_neg[prop + "=0"] += 1
out = {"projects": len(dirs)}
# 列舉候選: 印出 builtin (cls,prop) 值集小者
cand = {}
for (cls, prop), c in sorted(prop_vals.items()):
    vals = sorted(c)
    if prop in ("ScaleMode","Alignment","Appearance","WindowState",
                "StartUpPosition","MousePointer","DragMode","ScrollBars",
                "DrawMode","DrawStyle","FillStyle","Shape","MultiSelect",
                "Style","BorderStyle","LinkMode","BackStyle","OLEDropMode",
                "AutoActivate","NegotiatePosition","Charset","Columns",
                "Min","Max","Value","SmallChange","LargeChange",
                "SelStart","SelLength","ListIndex","TopIndex","MaxLength",
                "Interval","HelpContextID","WhatsThisHelpID","DrawWidth",
                "BorderWidth","FontWeight","FontSize","Index","TabIndex",
                "LinkTimeout","Pattern","Archive","Hidden","Normal",
                "ReadOnly","System","UpdateInterval","UpdateOptions",
                "SizeMode","DisplayType","Verb","Index","Shortcut"):
        cand[f"{cls}.{prop}"] = {"n": sum(c.values()),
                                 "min": vals[0], "max": vals[-1],
                                 "vals": vals[:20] if len(vals) <= 20 else vals[:5] + ["..."] + vals[-5:]}
out["enum_candidates"] = cand
for k, v in cand.items():
    print(k, v)
print("geom_n", dict(geom_n)); print("geom_neg_or_zero", dict(geom_neg))
out["geom_n"] = dict(geom_n); out["geom_neg"] = dict(geom_neg)
for p, c in sorted(bool_vals.items()):
    print("bool", p, dict(c.most_common(6)))
out["bool_vals"] = {p: dict(c) for p, c in bool_vals.items()}
for p, v in str_len.items():
    print("strlen", p, "n", len(v), "max", max(v))
out["str_len_max"] = {p: max(v) for p, v in str_len.items()}
sb = [s for s in scroll if None not in s[2:5]]
print("scrollbars", len(scroll), "with Min/Max/Value", len(sb),
      "min>max", sum(1 for s in sb if s[2] > s[3]),
      "value_out", sum(1 for s in sb if not s[2] <= s[4] <= s[3]),
      "small<1", sum(1 for s in scroll if s[5] is not None and s[5] < 1),
      "large<1", sum(1 for s in scroll if s[6] is not None and s[6] < 1),
      "min_range", (min(s[2] for s in sb), max(s[2] for s in sb)) if sb else None,
      "max_range", (min(s[3] for s in sb), max(s[3] for s in sb)) if sb else None)
out["scroll"] = {"n": len(scroll), "complete": len(sb),
  "min_gt_max": sum(1 for s in sb if s[2] > s[3]),
  "value_out": sum(1 for s in sb if not s[2] <= s[4] <= s[3]),
  "examples_out": [s for s in sb if not s[2] <= s[4] <= s[3]][:10]}
print("proj form/module name collide", len(proj_name_collide), proj_name_collide[:5])
print("ctrl name == module name", len(ctrl_eq_module), ctrl_eq_module[:5])
print("proc name == ctrl name", len(proc_eq_ctrl), proc_eq_ctrl[:5])
out["proj_name_collide"] = proj_name_collide[:20]
out["ctrl_eq_module"] = ctrl_eq_module[:20]
out["proc_eq_ctrl"] = proc_eq_ctrl[:20]
json.dump(out, open(os.path.join(os.path.dirname(__file__),
          "audit_fields_v38.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1, default=str)
