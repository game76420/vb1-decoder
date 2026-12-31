#!/usr/bin/env python3
"""v36-C 稽核：(1) v35 strict 失敗 28 項明細 (exports_integrated)
(2) 真 designer FRM 擴大盤點 (含 work_v35 extracted, v35 只到 work_v34)
   查 TabIndex 同容器重複/保留字名/同名無 Index 是否真檔存在
(3) 匯出欄位盤點找新 strict 檢查候選。只靜態讀檔。"""
import collections, hashlib, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
RESERVED = set("Type Name Caption Text Value Count Left Top Width Height "
    "Enabled Visible Tag Parent Object Sub Function End If Then Else For "
    "Next While Do Loop Select Case Dim As String Integer Long Boolean "
    "Variant Const Public Private Static Declare Option Explicit "
    "Attribute Begin".split())

def parse_frm(text):
    """回 nodes: dict(cls,name,parent,props) 設計段。"""
    nodes, stack = [], []
    for ln in text.split("\n"):
        s = ln.strip().rstrip("\r")
        bm = re.match(r"Begin\s+(\S+)\s+(\S+)\s*$", s)
        if bm:
            node = {"cls": bm.group(1), "name": bm.group(2),
                    "parent": stack[-1]["name"] if stack else None,
                    "props": {}}
            nodes.append(node); stack.append(node); continue
        if s.startswith("BeginProperty"):
            stack.append({"cls": "BeginProperty", "name": s.split()[1] if len(s.split())>1 else "?",
                          "parent": stack[-1]["name"] if stack else None, "props": {}})
            nodes.append(stack[-1]); continue
        if s in ("End", "EndProperty"):
            if stack: stack.pop()
            if not stack: break
            continue
        pm = re.match(r"([A-Za-z_]\w*)\s*=\s*(.*)$", s)
        if pm and stack:
            stack[-1]["props"][pm.group(1)] = pm.group(2).split("'")[0].strip()
    return nodes

def frm_anomalies(nodes):
    out = {"tabdup": [], "reserved": [], "dup_no_index": []}
    by_parent = collections.defaultdict(list)
    for n in nodes[1:]:
        if "TabIndex" in n["props"]:
            by_parent[n["parent"]].append(n)
        if n["name"] in RESERVED:
            out["reserved"].append(n)
    for parent, ns in by_parent.items():
        vals = collections.Counter(n["props"]["TabIndex"] for n in ns)
        for v, c in vals.items():
            if c > 1:
                out["tabdup"].append((parent, v,
                    [(n["cls"], n["name"], n["props"].get("TabStop"),
                      n["props"].get("Visible"), n["props"].get("Enabled"))
                     for n in ns if n["props"]["TabIndex"] == v]))
    by_name = collections.defaultdict(list)
    for n in nodes[1:]:
        by_name[n["name"].lower()].append(n)
    for nm, ns in by_name.items():
        if len(ns) > 1 and not all("Index" in n["props"] for n in ns):
            out["dup_no_index"].append((nm, [(n["cls"], n["name"],
                n["props"].get("Index"), n["parent"]) for n in ns]))
    return out

# (1) 失敗明細
print("=== A exports_integrated 失敗明細 ===")
exp_root = os.path.join(ROOT, "work_v35/exports_integrated")
tabdup_forms = tabdup_groups = 0
tabdup_cls = collections.Counter(); tabdup_vals = collections.Counter()
reserved_detail = []; dup_detail = []
for proj in sorted(os.listdir(exp_root)):
    pdir = os.path.join(exp_root, proj)
    for fn in sorted(os.listdir(pdir)):
        if not fn.lower().endswith(".frm"): continue
        text = open(os.path.join(pdir, fn), "rb").read().decode("latin1")
        nodes = parse_frm(text); an = frm_anomalies(nodes)
        if an["tabdup"]:
            tabdup_forms += 1
            for parent, v, ctrls in an["tabdup"]:
                tabdup_groups += 1; tabdup_vals[v] += 1
                for c in ctrls: tabdup_cls[c[0]] += 1
                print(f"TABDUP {proj}/{fn} parent={parent} TabIndex={v} {ctrls}")
        for n in an["reserved"]:
            # code 段引用
            refs = len(re.findall(r"\b" + re.escape(n["name"]) + r"\s*[.(]", text))
            reserved_detail.append((proj, fn, n["cls"], n["name"],
                                    n["props"].get("Index"), refs))
            print(f"RESERVED {proj}/{fn} {n['cls']} {n['name']} Index={n['props'].get('Index')} code_refs={refs}")
        for nm, ns in an["dup_no_index"]:
            dup_detail.append((proj, fn, nm, ns))
            print(f"DUPNOIDX {proj}/{fn} {nm} {ns}")
print(f"tabdup forms={tabdup_forms} groups={tabdup_groups} vals={dict(tabdup_vals)} cls={dict(tabdup_cls)}")

# (2) 真 designer 檔擴大 (含 work_v35)
print("\n=== B 真 designer FRM (含 work_v35 extracted) ===")
seen = {}
for base in sorted(os.listdir(ROOT)):
    if not base.startswith("work_v") or base == "work_v36": continue
    top = os.path.join(ROOT, base)
    if not os.path.isdir(top): continue
    for dirpath, dirnames, filenames in os.walk(top):
        if "exports" in dirpath or "pkg" in dirpath: continue
        if "/extracted" not in dirpath and base != "work_v6": continue
        for fn in filenames:
            if not fn.lower().endswith(".frm"): continue
            p = os.path.join(dirpath, fn)
            try: data = open(p, "rb").read()
            except OSError: continue
            h = hashlib.sha256(data).hexdigest()
            if h in seen: continue
            seen[h] = (os.path.relpath(p, ROOT), data)
text_frms = []
for path, data in seen.values():
    text = data.decode("latin1")
    if re.match(r"\s*VERSION\s+\d+\.\d+", text):
        text_frms.append((path, text))
print(f"unique FRM={len(seen)} text={len(text_frms)}")
gt = collections.Counter(); gt_ex = collections.defaultdict(list)
prop_formats = collections.defaultdict(collections.Counter)
begin_classes = collections.Counter()
for path, text in text_frms:
    ver = re.match(r"\s*VERSION\s+(\d+\.\d+)", text).group(1)
    gt[f"ver{ver}"] += 1
    nodes = parse_frm(text); an = frm_anomalies(nodes)
    gt["tabdup_forms"] += bool(an["tabdup"])
    gt["tabdup_groups"] += len(an["tabdup"])
    gt["reserved_ctrls"] += len(an["reserved"])
    gt["dup_no_index"] += len(an["dup_no_index"])
    if an["tabdup"]: gt_ex["tabdup"].append((path, an["tabdup"][:2]))
    if an["reserved"]: gt_ex["reserved"].append((path, [(n["cls"], n["name"]) for n in an["reserved"]]))
    if an["dup_no_index"]: gt_ex["dup"].append((path, an["dup_no_index"]))
    # Attribute VB_Name vs root
    m = re.search(r'Attribute VB_Name = "([^"]+)"', text)
    if nodes:
        gt["attr_name_files"] += bool(m)
        if m: gt["attr_name_eq_root"] += (m.group(1) == nodes[0]["name"])
    for n in nodes:
        begin_classes[n["cls"]] += 1
        for k, v in n["props"].items():
            if re.fullmatch(r"-?\d+", v): f = "int"
            elif re.fullmatch(r"-?\d+\.\d+", v): f = "float"
            elif v.startswith('"'): f = "str"
            elif v.startswith("&H"): f = "hex"
            elif ".FRX:" in v.upper(): f = "frx"
            else: f = "other:" + v[:24]
            prop_formats[k][f] += 1
print(dict(gt))
for k, v in gt_ex.items(): print(k, v[:6])
print("begin_classes", begin_classes.most_common(30))
# 單一格式 prop (候選新檢查) 且量>=20
print("\n=== C 真檔 prop 值格式 (量>=20, 單格式或 other 例) ===")
for k in sorted(prop_formats):
    c = prop_formats[k]; tot = sum(c.values())
    if tot >= 20:
        print(k, tot, dict(c.most_common(6)))
json.dump({"tabdup_forms": tabdup_forms, "tabdup_groups": tabdup_groups,
           "reserved": reserved_detail, "dup": dup_detail,
           "gt": dict(gt), "gt_examples": {k: str(v[:6]) for k, v in gt_ex.items()}},
          open(os.path.join(HERE, "audit_v36.json"), "w"),
          ensure_ascii=False, indent=1, default=str)
