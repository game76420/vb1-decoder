#!/usr/bin/env python3
"""v34-C 真 designer 檔逐欄對照：語料 loose 文字 FRM/MAK
（magic VERS）統計欄位慣例，與匯出對照。只靜態讀。"""
import collections, json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__),
                                    "..", ".."))
files = []
for src in ("work_v27/e_blind/sources.json",
            "work_v30/e_blind/sources.json",
            "work_v31/e_blind/sources.json",
            "work_v32/e_blind/sources.json",
            "work_v33/d_blind/sources.json"):
    d = json.load(open(os.path.join(ROOT, src)))
    for s in d.get("selected", []):
        for lf in s.get("loose_project_files", []):
            if lf.get("magic") == "56455253":
                files.append((s["name"], lf["path"]))
            if lf["file"].upper().endswith(".MAK") and \
                    lf.get("magic") not in ("beba0200",):
                files.append((s["name"], lf["path"]))

c = collections.Counter()
examples = collections.defaultdict(list)
for name, rel in files:
    p = os.path.join(ROOT, rel)
    if not os.path.isfile(p):
        print("MISSING", rel); continue
    data = open(p, "rb").read()
    text = data.decode("latin1")
    ext = rel.rsplit(".", 1)[-1].lower()
    c[f"files_{ext}"] += 1
    c["crlf" if b"\r\n" in data else "lf_only"] += 1
    lines = text.split("\r\n") if b"\r\n" in data else text.split("\n")
    if ext == "frm":
        c[f"version_{lines[0].strip()}"] += 1
        # 設計段區塊屬性字母序
        stack = []
        for ln in lines:
            s = ln.strip()
            if re.match(r"Begin\s+\S+\s+\S+", s) or \
                    s.startswith("BeginProperty"):
                stack.append([])
            elif s in ("End", "EndProperty"):
                if stack:
                    props = stack.pop()
                    if len(props) >= 2:
                        c["blocks_ge2"] += 1
                        if props == sorted(props):
                            c["blocks_alpha"] += 1
            else:
                m = re.match(r"([A-Za-z_]\w*)\s*=\s*(.*)$", s)
                if m and stack:
                    stack[-1].append(m.group(1))
                    k, v = m.group(1), m.group(2).strip()
                    c[f"prop_{k}"] += 1
                    if k in ("Visible", "Enabled", "TabStop",
                             "AutoSize", "Default", "Cancel"):
                        c[f"bool_{k}={v.split(chr(39))[0].strip()}"] += 1
                    if k == "TabIndex":
                        c["tabindex_total"] += 1
                    if ".frx" in v.lower():
                        c["frx_ref"] += 1
                        mm = re.search(r':([0-9A-Fa-f]+)', v)
                        if mm:
                            c[f"frx_off_digits_{len(mm.group(1))}"] += 1
                            c["frx_off_upper" if mm.group(1) ==
                              mm.group(1).upper() else
                              "frx_off_mixed"] += 1
                        c["frx_quoted" if v.startswith('"')
                          else "frx_unquoted"] += 1
                        if len(examples["frx"]) < 3:
                            examples["frx"].append(s)
                    if k in ("BackColor", "ForeColor"):
                        c["color_amp" if v.endswith("&") else
                          "color_noamp"] += 1
        for m in re.finditer(
                r"BeginProperty Font[^\n]*\n(.*?)\n\s*EndProperty",
                text, re.S):
            fields = re.findall(r"(?m)^\s*(\w+)\s*=", m.group(1))
            c["font_blocks"] += 1
            c["font_order_" + ",".join(fields)] += 1
        c["attribute_lines"] += len(
            re.findall(r"(?m)^Attribute ", text))
        c["object_lines"] += len(
            re.findall(r"(?m)^Object =", text))
        # TabIndex 同容器重複（真檔）
        # 簡化：全表單重複計數
        tabs = re.findall(r"(?m)^\s*TabIndex\s*=\s*(\d+)", text)
        if len(tabs) != len(set(tabs)):
            c["frm_tabindex_dup_any"] += 1
    if ext == "mak":
        for ln in lines:
            s = ln.strip()
            if not s:
                continue
            c["mak_lines"] += 1
            if "=" in s:
                k, v = s.split("=", 1)
                c[f"mak_{k}"] += 1
                c[f"mak_{k}_quoted" if v.startswith('"')
                  else f"mak_{k}_bare"] += 1
                if len(examples["mak"]) < 6:
                    examples["mak"].append(s)
            else:
                c["mak_file_lines"] += 1
                if s.upper().endswith(".VBX"):
                    c["mak_vbx_lines"] += 1
                    stem = s.rsplit(".", 1)[0]
                    c["mak_vbx_83" if len(stem) <= 8
                      else "mak_vbx_non83"] += 1
                    examples["mak_vbx"].append(s)
print("files:", files)
for k in sorted(c):
    if not k.startswith("prop_"):
        print(k, c[k])
print("props:", {k[5:]: v for k, v in c.most_common(200)
                 if k.startswith("prop_")})
for k, v in examples.items():
    print(k, v[:8])
