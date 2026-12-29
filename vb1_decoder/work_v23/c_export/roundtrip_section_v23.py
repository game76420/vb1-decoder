# --- 匯出專案往返解析（v23-C）---------------------------------------
_EXP_FRX_REF_RE = re.compile(
    r'^\s*([A-Za-z_][\w]*)\s*=\s*(?:"([^"]+\.frx)":([0-9A-Fa-f]+)'
    r'|([^\s"]+\.FRX):([0-9A-Fa-f]+))', re.M | re.I)
_EXP_PIC_MAGIC = ((b"BM", "BMP"), (b"\x00\x00\x01\x00", "ICO"),
                  (b"\x00\x00\x02\x00", "CUR"), (b"GIF8", "GIF"),
                  (b"\xff\xd8", "JPEG"), (b"\xd7\xcd\xc6\x9a", "WMF"))


def _exp_pic_magic(payload):
    for magic, name in _EXP_PIC_MAGIC:
        if payload.startswith(magic):
            return name
    if len(payload) >= 4 and struct.unpack_from("<I", payload, 0)[0] \
            in (12, 40, 108, 124):
        return "DIB"
    return None


def parse_exported_project(out_dir):
    """讀回匯出專案（.MAK/.vbp + .FRM/.FRX/.BAS）做往返驗證。
    回 {project_file, target, forms, checks:{名稱:{ok,total}},
    consistency, errors}。檢查：專案清單檔案存在、FRM 區塊閉合、
    FRX 參照可解析（offset/長度/簽名/GUID）、圖片 payload 魔數、
    記錄不重疊、Startup/IconForm 與第一表單一致、VBX/Object/
    Reference 行格式。IDE 實開未測，本函式僅格式往返。"""
    checks = {}

    def chk(name, ok):
        c = checks.setdefault(name, {"ok": 0, "total": 0})
        c["total"] += 1
        if ok:
            c["ok"] += 1
        return ok

    errors = []
    files = sorted(os.listdir(out_dir))
    proj = [f for f in files if f.lower().endswith((".mak", ".vbp"))]
    if not proj:
        return {"project_file": None, "checks": checks,
                "consistency": 0.0, "errors": ["no .MAK/.vbp"]}
    proj_file = proj[0]
    is_vbp = proj_file.lower().endswith(".vbp")
    text = open(os.path.join(out_dir, proj_file), "rb").read() \
        .decode("latin1")
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    form_files = []
    bas_files = []
    vbx_files = []
    objects = []
    references = []
    meta = {}
    for ln in lines:
        if is_vbp:
            m = re.match(r"(Form|MDIForm)=(.+)$", ln)
            if m:
                form_files.append(m.group(2).strip())
                continue
            m = re.match(r"Module=([^;]+);\s*(.+)$", ln)
            if m:
                bas_files.append(m.group(2).strip())
                continue
            if ln.startswith("Object="):
                objects.append(ln[7:])
                continue
            if ln.startswith("Reference="):
                references.append(ln[10:])
                continue
            m = re.match(r"(\w+)=(.*)$", ln)
            if m:
                meta[m.group(1)] = m.group(2).strip().strip('"')
        else:
            m = re.match(r"(\w+)=\"?([^\"]*)\"?$", ln)
            if m and m.group(1) in ("ProjWinSize", "ProjWinShow",
                                    "IconForm", "Title", "ExeName",
                                    "HelpFile", "Name"):
                meta[m.group(1)] = m.group(2)
            elif re.search(r"\.FRM$", ln, re.I):
                form_files.append(ln)
            elif re.search(r"\.BAS$", ln, re.I):
                bas_files.append(ln)
            elif re.search(r"\.VBX$", ln, re.I):
                vbx_files.append(ln)
            else:
                chk("mak_line_known", False)
                errors.append("unknown MAK line: %s" % ln)
    for f in form_files + bas_files:
        chk("project_files_exist",
            os.path.isfile(os.path.join(out_dir, f)))
    for o in objects:
        chk("object_line_format", bool(re.match(
            r"\{[0-9A-Fa-f-]{36}\}#\d+\.\d+#\d+;\s*\S+\.OCX$", o, re.I)))
    for r in references:
        chk("reference_line_format", bool(re.match(
            r"\*\\G\{[0-9A-Fa-f-]{36}\}#\d+\.\d+#\d+#.+#.+", r)))
    for v in vbx_files:
        chk("mak_vbx_line_format",
            bool(re.fullmatch(r"[\w .\\:-]+\.VBX", v, re.I)))
    forms = []
    for fname in form_files:
        path = os.path.join(out_dir, fname)
        if not os.path.isfile(path):
            continue
        ftext = open(path, "rb").read().decode("latin1")
        parsed = parse_text_frm(ftext)
        chk("frm_blocks_closed", parsed["unclosed"] == 0)
        chk("frm_root_present", parsed["root"] is not None)
        target_vb6 = (parsed["version"] == "5.00")
        root_name = parsed["root"]["name"] if parsed["root"] else None
        refs = []
        spans = {}
        for m in _EXP_FRX_REF_RE.finditer(ftext):
            prop = m.group(1)
            frx_name = m.group(2) or m.group(4)
            offset = int(m.group(3) or m.group(5), 16)
            quoted = m.group(2) is not None
            chk("frx_ref_quoting", quoted == target_vb6)
            frx_path = os.path.join(out_dir, frx_name)
            if not chk("frx_file_exist", os.path.isfile(frx_path)):
                errors.append("%s: missing %s" % (fname, frx_name))
                continue
            data = open(frx_path, "rb").read()
            # 記錄種類依屬性推定（與匯出端對應）
            if prop in ("Picture", "Icon", "DragIcon") or \
                    re.search(r"Picture|Icon|Bitmap", prop):
                kinds = (["vb6-picture-lt", "vb6-stdpicture"]
                         if target_vb6 else ["vb23-picture"])
            elif prop == "Text" and target_vb6:
                kinds = ["vb6-text"]
            elif prop == "List":
                kinds = ["list"]
            elif prop == "ItemData":
                kinds = ["itemdata"]
            else:
                kinds = ["caption-string"]
            rec = None
            for kind in kinds:
                try:
                    rec = parse_frx_record(data, offset, kind)
                    break
                except ValueError:
                    continue
            if not chk("frx_record_parse", rec is not None):
                errors.append("%s %s @%04X unparseable"
                              % (fname, prop, offset))
                continue
            if "payload" in rec:
                chk("frx_payload_magic",
                    _exp_pic_magic(rec["payload"]) is not None)
            spans.setdefault(frx_name, []).append(
                (offset, offset + rec["record_bytes"]))
            refs.append({"prop": prop, "frx": frx_name,
                         "offset": offset, "kind": rec["kind"],
                         "record_bytes": rec["record_bytes"],
                         "payload_bytes": rec["payload_bytes"]})
        for frx_name, ivs in spans.items():
            ivs.sort()
            for (a0, a1), (b0, _b1) in zip(ivs, ivs[1:]):
                chk("frx_records_no_overlap", a1 <= b0)
            size = os.path.getsize(os.path.join(out_dir, frx_name))
            chk("frx_records_within_file", ivs[-1][1] <= size)
        forms.append({"file": fname, "root": root_name,
                      "version": parsed["version"],
                      "controls": parsed["controls"] - 1,
                      "frx_refs": refs})
    if forms:
        first = forms[0]["root"]
        if "Startup" in meta:
            chk("startup_is_first_form", meta["Startup"] == first)
        if "IconForm" in meta:
            chk("iconform_is_first_form", meta["IconForm"] == first)
    total = sum(c["total"] for c in checks.values())
    ok = sum(c["ok"] for c in checks.values())
    return {"project_file": proj_file,
            "target": "VB6" if is_vbp else "VB2/VB3",
            "meta": meta, "vbx_files": vbx_files,
            "objects": objects, "references": references,
            "forms": forms, "checks": checks,
            "consistency": round(ok / total, 4) if total else None,
            "errors": errors[:20]}
