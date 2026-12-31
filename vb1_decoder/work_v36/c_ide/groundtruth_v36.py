#!/usr/bin/env python3
"""v36-C 真 designer 檔擴大盤點 (含 work_v35 extracted, v35 只到 work_v34; 加 TabIndex 重複/保留字名/同名無 Index 統計)：掃 samples/**/extracted 散裝
.FRM/.MAK/.BAS/.VBP，sha256 去重，分類文字/二進位，逐欄統計。
只靜態讀檔，不執行樣本。"""
import collections, hashlib, json, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

def _walk_extracted(top):
    for dirpath, dirnames, filenames in os.walk(top):
        for fn in filenames:
            if fn.lower().endswith((".frm", ".mak", ".bas", ".vbp")):
                yield os.path.join(dirpath, fn)

def iter_files():
    for base in sorted(os.listdir(ROOT)):
        if not base.startswith("work_v") or base == "work_v36":
            continue
        top = os.path.join(ROOT, base)
        if not os.path.isdir(top):
            continue
        if base == "work_v6":
            yield from _walk_extracted(os.path.join(top, "samples"))
            continue
        for sub in sorted(os.listdir(top)):
            samples = os.path.join(top, sub, "samples")
            if not os.path.isdir(samples):
                continue
            for entry in sorted(os.listdir(samples)):
                ext_dir = os.path.join(samples, entry, "extracted")
                if os.path.isdir(ext_dir):
                    yield from _walk_extracted(ext_dir)

def main():
    seen = {}
    dups = 0
    for p in iter_files():
        try:
            data = open(p, "rb").read()
        except OSError:
            continue
        h = hashlib.sha256(data).hexdigest()
        if h in seen:
            dups += 1
            seen[h]["copies"] += 1
            continue
        seen[h] = {"path": os.path.relpath(p, ROOT), "bytes": len(data),
                   "ext": os.path.splitext(p)[1].lower(), "copies": 1,
                   "data": data}
    files = list(seen.values())
    stats = collections.Counter()
    stats["unique_files"] = len(files)
    stats["duplicate_copies"] = dups
    prop_vals = collections.defaultdict(collections.Counter)
    prop_names = collections.Counter()
    mak_keys = collections.Counter()
    mak_key_order = collections.Counter()
    mak_vb_orders = collections.Counter()
    frm_versions = collections.Counter()
    classes = collections.Counter()
    pad_widths = collections.Counter()
    examples = {}
    for f in files:
        data, ext = f["data"], f["ext"]
        text = data.decode("latin1")
        head = text.lstrip()[:200]
        is_text_frm = bool(re.match(r"VERSION\s+\d+\.\d+", head))
        stats[f"ext{ext}"] += 1
        if ext == ".frm":
            f["_ver"] = "?"
            if is_text_frm:
                stats["frm_text"] += 1
                vm = re.match(r"\s*VERSION\s+(\d+\.\d+)", head)
                f["_ver"] = vm.group(1) if vm else "?"
                frm_versions[f["_ver"]] += 1
            else:
                stats["frm_binary"] += 1
                continue
        elif ext == ".mak":
            # MAK 應為文字清單；含 NUL 視為非文字
            if b"\x00" in data:
                stats["mak_binary"] += 1
                continue
            stats["mak_text"] += 1
        elif ext == ".bas":
            if b"\x00" in data:
                stats["bas_binary"] += 1
                continue
            stats["bas_text"] += 1
        elif ext == ".vbp":
            stats["vbp_text" if b"\x00" not in data else "vbp_binary"] += 1
            continue
        # CRLF
        if data:
            stats["crlf_files" if data.count(b"\n") == data.count(b"\r\n")
                  and b"\r\n" in data else "non_crlf_files"] += 1
        lines = text.split("\n")
        if ext == ".frm":
            # 設計段區塊字母序 / 對齊填充 / 屬性值
            stack = []
            design = True
            depth = 0
            for ln in lines:
                s = ln.strip().rstrip("\r")
                if not design:
                    break
                bm = re.match(r"Begin\s+(\S+)\s+(\S+)\s*$", s)
                if bm:
                    classes[bm.group(1)] += 1
                    stack.append([])
                    depth += 1
                    continue
                if s.startswith("BeginProperty"):
                    stack.append(None)
                    depth += 1
                    continue
                if s in ("End", "EndProperty"):
                    if stack:
                        props = stack.pop()
                        if props is not None and len(props) >= 2:
                            stats["blocks_ge2"] += 1
                            if props == sorted(props, key=str.lower):
                                stats["blocks_alpha"] += 1
                            else:
                                examples.setdefault("non_alpha", []).append(
                                    (f["path"], props[:8]))
                    depth -= 1
                    if depth == 0:
                        design = False
                    continue
                pm = re.match(r"^(\s*)([A-Za-z_]\w*)(\s*)=(\s*)(.+)$", ln.rstrip("\r"))
                if pm and stack:
                    indent, prop, pad, _sp, val = pm.groups()
                    if stack[-1] is not None:
                        stack[-1].append(prop)
                    prop_names[prop] += 1
                    v0 = val.split("'")[0].strip()
                    if len(prop_vals[prop]) < 40 or v0 in prop_vals[prop]:
                        prop_vals[prop][v0] += 1
                    # designer 對齊：prop+pad 長度
                    pad_widths[len(prop) + len(pad)] += 1
                    stats[f"pad16_v{f.get('_ver','?')}"] += int(len(prop)+len(pad)==16 and _sp=="   ")
                    stats[f"design_lines_v{f.get('_ver','?')}"] += 1
                    if v0.startswith("&H"):
                        stats["color_amp" if v0.endswith("&") else "color_no_amp"] += 1
                        stats["color_8digit" if re.fullmatch(r"&H[0-9A-F]{8}&", v0)
                              else "color_other_hex"] += 1
                    fm = re.search(r"(\S+)\.FRX:([0-9A-Fa-f]+)", val, re.I)
                    if fm:
                        stats["frx_ref"] += 1
                        stats[f"frx_ref_v{f.get('_ver','?')}"] += 1
                        stats[f"frx_quoted_v{f.get('_ver','?')}"] += int('"' in val.split(":")[0])
                        stats["frx_quoted" if '"' in val.split(":")[0]
                              else "frx_unquoted"] += 1
                        stats["frx_off_upper" if fm.group(2) == fm.group(2).upper()
                              else "frx_off_lower"] += 1
                        stats["frx_off_len_%d" % len(fm.group(2))] += 1
            # v36-C: TabIndex 同容器重複/保留字名/同名無 Index
            _RES = set("Type Name Caption Text Value Count Left Top "
                "Width Height Enabled Visible Tag Parent Object Sub "
                "Function End If Then Else For Next While Do Loop "
                "Select Case Dim As String Integer Long Boolean "
                "Variant Const Public Private Static Declare Option "
                "Explicit Attribute Begin".split())
            _nodes = []; _stack = []
            for _ln in lines:
                _s = _ln.strip().rstrip("\r")
                _bm = re.match(r"Begin\s+(\S+)\s+(\S+)\s*$", _s)
                if _bm:
                    _n = {"cls": _bm.group(1), "name": _bm.group(2),
                          "parent": _stack[-1]["name"] if _stack else None,
                          "props": {}}
                    _nodes.append(_n); _stack.append(_n); continue
                if _s.startswith("BeginProperty"):
                    _stack.append({"cls": "BeginProperty", "name": "Font",
                                   "parent": None, "props": {}}); continue
                if _s in ("End", "EndProperty"):
                    if _stack: _stack.pop()
                    if not _stack: break
                    continue
                _pm = re.match(r"([A-Za-z_]\w*)\s*=\s*(.*)$", _s)
                if _pm and _stack:
                    _stack[-1]["props"][_pm.group(1)] = _pm.group(2)
            import collections as _col
            _byp = _col.defaultdict(list)
            for _n in _nodes[1:]:
                if "TabIndex" in _n["props"]:
                    _byp[_n["parent"]].append(_n["props"]["TabIndex"].split("'")[0].strip())
                if _n["name"] in _RES:
                    stats["gt_reserved_ctrls"] += 1
            _dup = sum(1 for _v in _byp.values()
                       if len(_v) != len(set(_v)))
            stats["gt_tabdup_containers"] += _dup
            stats["gt_tabdup_forms"] += bool(_dup)
            _byn = _col.defaultdict(list)
            for _n in _nodes[1:]:
                _byn[_n["name"].lower()].append(_n)
            for _nm, _ns in _byn.items():
                if len(_ns) > 1 and not all("Index" in _x["props"] for _x in _ns):
                    stats["gt_dup_no_index"] += 1
            if re.search(r"(?m)^Attribute ", text):
                stats["frm_attribute_files"] += 1
            if re.search(r"(?m)^Object\s*=", text):
                stats["frm_object_files"] += 1
        elif ext == ".mak":
            keys = []
            for ln in lines:
                s = ln.strip().rstrip("\r")
                if not s:
                    continue
                km = re.match(r"(\w+)=(.*)$", s)
                if km:
                    mak_keys[km.group(1)] += 1
                    keys.append(km.group(1))
                    v = km.group(2).strip()
                    stats[f"mak_{km.group(1)}_quoted" if v.startswith('"')
                          else f"mak_{km.group(1)}_bare"] += 1
                elif re.search(r"\.(FRM|BAS|VBX|DLL)$", s, re.I):
                    stats["mak_file_" + s.rsplit(".", 1)[1].upper()] += 1
                    if "\\" in s or ":" in s:
                        stats["mak_file_fullpath"] += 1
                    else:
                        stats["mak_file_bare"] += 1
                else:
                    stats["mak_other_lines"] += 1
                    examples.setdefault("mak_other", []).append((f["path"], s[:80]))
            mak_key_order[",".join(keys)] += 1
            if "ProjWinSize" in keys:
                stats["mak_vb_projwin"] += 1
                mak_vb_orders[",".join(keys)] += 1
        elif ext == ".bas":
            if re.search(r"(?m)^Attribute ", text):
                stats["bas_attribute_files"] += 1
    out = {"stats": dict(sorted(stats.items())),
           "frm_versions": dict(frm_versions),
           "classes_top": classes.most_common(40),
           "prop_names_top": prop_names.most_common(60),
           "pad_widths": dict(sorted(pad_widths.items())),
           "mak_keys": dict(mak_keys),
           "mak_key_orders": mak_key_order.most_common(20),
           "mak_vb_orders": mak_vb_orders.most_common(20),
           "enum_like_values": {k: dict(v.most_common(30)) for k, v in
                                sorted(prop_vals.items())
                                if k in ("BorderStyle", "Alignment", "ScaleMode",
                                         "Appearance", "WindowState",
                                         "StartUpPosition", "MousePointer",
                                         "DragMode", "ScrollBars", "Style",
                                         "DrawMode", "FillStyle", "Shape",
                                         "LinkMode", "MultiSelect", "BackStyle",
                                         "BorderWidth", "DrawStyle",
                                         "NegotiatePosition", "OLEDropMode")},
           "bool_like_values": {k: dict(v.most_common(10)) for k, v in
                                sorted(prop_vals.items())
                                if v and set(v) <= {"-1", "0"} and sum(v.values()) >= 3},
           "examples": {k: v[:10] for k, v in examples.items()},
           "files": [{k: f[k] for k in ("path", "bytes", "ext", "copies")}
                     for f in sorted(files, key=lambda x: x["path"])]}
    json.dump(out, open(os.path.join(os.path.dirname(__file__),
                                     "groundtruth_v36.json"), "w"),
              ensure_ascii=False, indent=1)
    print(json.dumps({k: out[k] for k in
                      ("stats", "frm_versions", "mak_keys",
                       "mak_key_orders", "pad_widths")},
                     ensure_ascii=False, indent=1))
    print("classes", classes.most_common(20))
    print("enum", json.dumps(out["enum_like_values"], ensure_ascii=False))
    print("bool", json.dumps(out["bool_like_values"], ensure_ascii=False))
    print("examples", json.dumps(out["examples"], ensure_ascii=False)[:2000])

if __name__ == "__main__":
    main()
