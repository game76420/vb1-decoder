#!/usr/bin/env python3
"""v28-C IDE 稽核：對 v27 67 支匯出做新檢查候選盤點。"""
import os, re, collections, json
ROOT = "../../work_v27/c_ide/exports_v27"
props = collections.Counter(); beginprops = collections.Counter()
classes = collections.Counter(); menu_props = collections.Counter()
comment_kinds = collections.Counter(); code_stats = collections.Counter()
enc = collections.Counter(); anomalies = collections.defaultdict(list)
RESERVED = set("Type Name Caption Text Value Index Count Left Top Width Height "
               "Enabled Visible Tag Parent Object Property Event Sub Function "
               "End If Then Else For Next While Wend Do Loop Select Case "
               "Dim As String Integer Long Boolean Variant Date Currency "
               "Single Double Byte Const Public Private Static Declare "
               "Option Explicit Attribute Begin".split())

def note(k, msg):
    if len(anomalies[k]) < 8:
        anomalies[k].append(msg)

for proj in sorted(os.listdir(ROOT)):
    d = os.path.join(ROOT, proj)
    for f in sorted(os.listdir(d)):
        p = os.path.join(d, f)
        if not os.path.isfile(p):
            continue
        data = open(p, "rb").read()
        ext = os.path.splitext(f)[1].lower()
        if ext in (".frm", ".bas", ".mak", ".vbp"):
            nonascii = sum(1 for b in data if b >= 128)
            enc[(ext, "files")] += 1
            enc[(ext, "nonascii_bytes")] += nonascii
            if nonascii:
                enc[(ext, "files_nonascii")] += 1
                try:
                    t = data.decode("utf-8")
                    enc[(ext, "utf8_ok")] += 1
                    try:
                        t.encode("cp950"); enc[(ext, "cp950_ok")] += 1
                    except UnicodeEncodeError:
                        enc[(ext, "cp950_fail")] += 1
                        note("cp950_fail", f"{proj}/{f}")
                except UnicodeDecodeError:
                    enc[(ext, "utf8_fail")] += 1
                    note("utf8_fail", f"{proj}/{f}")
            for ln in data.split(b"\r\n"):
                if len(ln) > 1023:
                    code_stats["line_over_1023"] += 1
                    note("line_over_1023", f"{proj}/{f} {len(ln)}")
                if len(ln) > 512:
                    code_stats["line_over_512"] += 1
        if ext not in (".frm", ".bas"):
            continue
        text = data.decode("utf-8", "replace")
        lines = text.splitlines()
        design = ext == ".frm"
        depth = 0; stack = []
        for ln in lines:
            s = ln.strip()
            if design:
                m = re.match(r"Begin\s+(\S+)\s+(\S+)$", s)
                if m:
                    classes[m.group(1)] += 1
                    stack.append(m.group(1)); depth += 1
                    if len(m.group(2)) > 40:
                        note("name_over_40", f"{proj}/{f} {m.group(2)}")
                    if m.group(2) in RESERVED:
                        note("name_reserved", f"{proj}/{f} {m.group(1)} {m.group(2)}")
                    if depth > 1 and m.group(1).endswith("Menu") \
                            and not (stack[-2].endswith("Menu")
                                     or stack[-2].endswith("Form")):
                        note("menu_parent", f"{proj}/{f} parent={stack[-2]}")
                    continue
                if s.startswith("BeginProperty"):
                    beginprops[s.split()[1] if len(s.split()) > 1 else "?"] += 1
                    stack.append("BeginProperty"); depth += 1; continue
                if s in ("End", "EndProperty"):
                    depth -= 1
                    if stack: stack.pop()
                    if depth == 0:
                        design = False
                    continue
                if s.startswith("'"):
                    kind = s[1:].strip().split(":")[0].split(" ")[0][:24]
                    comment_kinds[kind] += 1
                    continue
                m = re.match(r"^([A-Za-z_]\w*)\s*=\s*(.+)$", s)
                if m and depth > 0:
                    props[m.group(1)] += 1
                    if stack and stack[-1].endswith("Menu"):
                        menu_props[m.group(1)] += 1
                    val = m.group(2).split("'")[0].strip()
                    if m.group(1) in ("BorderStyle", "Alignment", "ScaleMode",
                                      "Appearance", "WindowState", "StartUpPosition",
                                      "MousePointer", "DragMode", "OLEDropMode",
                                      "ScrollBars", "Style", "DrawMode",
                                      "FillStyle", "Shape", "LinkMode",
                                      "MultiSelect", "Sorted", "Charset"):
                        if re.fullmatch(r"-?\d+", val):
                            v = int(val)
                            if v < 0 or v > 20:
                                note("enum_range", f"{proj}/{f} {m.group(1)}={v}")
                        else:
                            note("enum_nonint", f"{proj}/{f} {m.group(1)}={val[:30]}")
                    if m.group(1) in ("Width", "Height", "ScaleWidth", "ScaleHeight") \
                            and re.fullmatch(r"-?[\d.]+", val) and float(val) < 0:
                        note("neg_size", f"{proj}/{f} {m.group(1)}={val}")
                    if m.group(1) in ("Left", "Top") and re.fullmatch(r"-?[\d.]+", val) \
                            and abs(float(val)) > 100000:
                        note("huge_pos", f"{proj}/{f} {m.group(1)}={val}")
                continue
            # code section
            if re.match(r"(?i)Option\s+Explicit\b", s):
                code_stats["option_explicit"] += 1
            if re.match(r"(?i)Declare\s+(Sub|Function)\b", s):
                code_stats["declare"] += 1
                if not re.search(r"(?i)\bLib\s+\"", s):
                    note("declare_no_lib", f"{proj}/{f} {s[:70]}")
            if re.match(r"(?i)(Public\s+|Private\s+|Static\s+)?(Sub|Function)\s+\w+", s):
                code_stats["proc"] += 1
            if re.match(r"(?i)End\s+(Sub|Function)\s*$", s):
                code_stats["end_proc"] += 1
            if s.startswith("Attribute "):
                code_stats["attribute_code"] += 1

print("classes", classes.most_common())
print("beginprops", beginprops.most_common())
print("menu_props", menu_props.most_common())
print("comment_kinds top", comment_kinds.most_common(15), "total", sum(comment_kinds.values()))
print("code", code_stats)
print("enc", sorted(enc.items()))
print("props distinct", len(props), "total", sum(props.values()))
print("props rare", [p for p in props.most_common() if p[1] <= 2][:60])
for k, v in anomalies.items():
    print("ANOM", k, v)
json.dump({"props": props, "classes": classes, "beginprops": beginprops,
           "menu_props": menu_props, "comment_kinds": comment_kinds},
          open("audit_v28.json", "w"), ensure_ascii=False, indent=1)
