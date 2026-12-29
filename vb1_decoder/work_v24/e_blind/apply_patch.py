#!/usr/bin/env python3
"""v24-E 修法套用（可重跑驗證）: apply_patch.py <decoder.py>"""
import sys
p=sys.argv[1]; src=open(p,encoding="utf-8").read(); orig=src
def rep(old,new):
    global src
    assert src.count(old)==1,(old[:60],src.count(old))
    src=src.replace(old,new)
# 1) PicBtn/ScrollBar/TabStop 型別表
rep('_fp_pt(["VBX:vsPrinter"], [9, 12], "u8")',
'''_fp_pt(["VBX:vsPrinter"], [9, 12], "u8")
# 第二十四輪 E 新盲測 InvMaze（VB1）: VBPICBTN.VBX 隨包 MODEL
# pprops 26 槽（0 Name/1 Index/2 Parent(-21)/3 BackColor/
# 4-7 Left..Height/8 Enabled/9 Visible/10 MousePointer(-12)/
# 11 Caption/12 FontName/18 DragMode(-22)/19 DragIcon(-23)/
# 20 TabIndex/21 (-25 未解)/22 Tag(-26)/23 PicUp/24 PicDown/
# 25 Stretch Boolean）; 型別由 17 條 PicBtn 串流整段走完定案
# （1 u16/3 color/4 geom8/8,9,10 u8/11 str/12 font/18 u8/
# 19 pic/20 u16/21 u8/22 str/23,24 pic/25 bool），修前
# 17/17 parse_error、修後 17/17 parse_ok（probe_picbtn2.log）。
# 同樣本 DirListBox prop25=TabStop、H/VScrollBar prop8=
# MousePointer（VB1 runtime propmap 序號）一併補齊:
# Dir/Drive TabStop=25、File TabStop=32、DragMode Dir/Drive=23
# File=30、ScrollBar DragMode=16/DragIcon=17/Tag=19。
_fp_pt(["VBX:PicBtn"], [1, 20], "u16")
_fp_pt(["VBX:PicBtn"], [3], "color")
_fp_pt(["VBX:PicBtn"], [4], "geom8")
_fp_pt(["VBX:PicBtn"], [8, 9, 10, 18, 21], "u8")
_fp_pt(["VBX:PicBtn"], [11, 22], "str")
_fp_pt(["VBX:PicBtn"], [12], "font")
_fp_pt(["VBX:PicBtn"], [19, 23, 24], "pic")
_fp_pt(["VBX:PicBtn"], [25], "bool")
_fp_pt(["HScrollBar", "VScrollBar"], [8, 16], "u8")
_fp_pt(["HScrollBar", "VScrollBar"], [17], "pic")
_fp_pt(["VScrollBar"], [19], "str")
_fp_pt(["DirListBox", "DriveListBox"], [23], "u8")
_fp_pt(["DirListBox", "DriveListBox"], [25], "bool")
_fp_pt(["FileListBox"], [30], "u8")
_fp_pt(["FileListBox"], [32], "bool")''')
# 2) PicBtn BackColor 語意 + font 槽
rep('"VBX:SSPanel": 3, "VBX:SSRibbon": 3}, "證實"),',
    '"VBX:SSPanel": 3, "VBX:SSRibbon": 3,\n                    "VBX:PicBtn": 3}, "證實"),')
rep('''_FP_FONT_PROP = {"CommandButton": 11, "ListBox": 11,
                 "VBX:VideoSoftElastic": 17,
                 "VBX:MhThreed": 11}  # 第十九輪 MODEL''',
'''_FP_FONT_PROP = {"CommandButton": 11, "ListBox": 11,
                 "VBX:VideoSoftElastic": 17,
                 "VBX:MhThreed": 11,
                 "VBX:PicBtn": 12}  # 第十九輪 MODEL; PicBtn v24-E MODEL''')
# 3) 匯出 caption/tab pid
rep('"VBX:BL3DPush": (12,)}','"VBX:BL3DPush": (12,), "VBX:PicBtn": (11,)}')
rep('"VBX:Mh3dButn": 20, "VBX:MMControl": 10}',
    '"VBX:Mh3dButn": 20, "VBX:MMControl": 10, "VBX:PicBtn": 20}')
# 4) 匯出 VBX 屬性名表 + 類別->檔案
rep("    'VBX:CGroupBox': ('Caption',",
    "    'VBX:PicBtn': ('Name', 'Index', 'Parent', 'BackColor', 'Left', 'Top', 'Width', 'Height', 'Enabled', 'Visible', 'MousePointer', 'Caption', 'FontName', 'FontSize', 'FontBold', 'FontItalic', 'FontStrikethru', 'FontUnderline', 'DragMode', 'DragIcon', '', 'Tag', 'PicUp', 'PicDown', 'Stretch'),\n    'VBX:CGroupBox': ('Caption',")
# 注意: 上行 index21 留空、22 Tag — 但 tuple 位置: 20 TabIndex 須補
src=src.replace("'DragMode', 'DragIcon', '', 'Tag', 'PicUp'",
                "'DragMode', 'DragIcon', 'TabIndex', '', 'Tag', 'PicUp'")
rep("    'VBX:CGroupBox': ('VBGP.VBX',),",
    "    'VBX:PicBtn': ('VBPICBTN.VBX',),\n    'VBX:CGroupBox': ('VBGP.VBX',),")
assert src!=orig
open(p,"w",encoding="utf-8").write(src)
print("patched",p)

# --- 第二段修法（圖片 payload 補齊 + 往返檢查器強化）---
# 重新讀取（第一段已寫入）
src=open(p,encoding="utf-8").read()
# 5) _exp_stream_pictures: 逐 occ 補、payload hash 去重、meta 欄位齊全
rep('''    out = list(existing or [])
    have = {(p.get("prop"), p.get("bytes")) for p in out
            if p.get("payload")}''',
'''    out = list(existing or [])
    # 第二十四輪 E：去重改 (prop, payload hash)，同 pid 同長度
    # 不同 payload（陣列控制項/雙圖）不再誤跳；逐 occ 補齊。
    have = {(p.get("prop"),
             hashlib.sha256(p["payload"]).hexdigest())
            for p in out if p.get("payload")}''')
rep('''        val = props.get(pid)
        if not (isinstance(val, (list, tuple)) and len(val) == 2
                and val[0] == "pic" and isinstance(val[1], int)
                and val[1] > 0):
            continue
        if (pid, val[1]) in have:
            continue
        end = occs[0][2]
        if end - val[1] < 0 or end > len(stream):
            continue
        payload = bytes(stream[end - val[1]:end])
        out.append({"prop": pid, "format": _fp_picture_format(payload),
                    "sentinel": False, "bytes": len(payload),
                    "payload": payload,
                    "source": "sequential-prop-position"})
    return out''',
'''        for _pid_off, _ff, end in occs:
            # 值 = i32 長度 + payload（循序文法錨定，逐 occ 讀長）
            try:
                ln = struct.unpack_from(
                    "<i", stream, _pid_off + 1)[0]
            except Exception:
                continue
            if ln <= 0 or end - ln < 0 or end > len(stream):
                continue
            payload = bytes(stream[end - ln:end])
            key = (pid, hashlib.sha256(payload).hexdigest())
            if key in have:
                continue
            have.add(key)
            meta = _fp_picture_meta(
                {"prop": pid, "marker": "", "sentinel": False,
                 "format": _fp_picture_format(payload),
                 "payload": payload}, with_payload=True)
            meta["source"] = "sequential-prop-position"
            out.append(meta)
    return out''')
rep("import collections\n", "import collections\nimport hashlib\n")
# 6) 控制項串流圖片補齊（VB1/VB2/VB3 共用 _fp_parse_control_stream）
rep('''    _pics = _fp_picture_spans2(stream, pos)
    out["pictures"] = [_fp_picture_meta(p, with_payload=True)
                       for p in _pics]''',
'''    _pics = _fp_picture_spans2(stream, pos)
    out["pictures"] = [_fp_picture_meta(p, with_payload=True)
                       for p in _pics]
    # 第二十四輪 E：掃描漏圖（格式驗證不過，如 Daleks Picture2
    # pic 3782）以循序屬性位置補 payload；匯出 lost 2->0 目標。
    # _exp_stream_pictures 定義於匯出段，執行期查表。
    _supp = globals().get("_exp_stream_pictures")
    if _supp is not None and out["class_name"]:
        out["pictures"] = _supp(stream, out["class_name"],
                                out["pictures"])''')
# 7) VB1 表單 head 圖片補齊（大 Picture 後的 Icon 在 512B 外）
rep('''    head_pics = [_fp_picture_meta(p, with_payload=True)
                 for p in _fp_parse_form_head_pictures(blob[15 + ln:])]
    _head_end = min([c["record_off"] for c in controls
                     if c["record_off"] > 15 + ln]
                    or [seq_end if _zero_controls else area_end])''',
'''    head_pics = [_fp_picture_meta(p, with_payload=True)
                 for p in _fp_parse_form_head_pictures(blob[15 + ln:])]
    _head_end = min([c["record_off"] for c in controls
                     if c["record_off"] > 15 + ln]
                    or [seq_end if _zero_controls else area_end])
    # 第二十四輪 E：head 掃描僅前 512B，大 Picture（36118B）後
    # 的 Icon 被漏（Dare2Dream lost=1）；循序位置補齊。
    _supp = globals().get("_exp_stream_pictures")
    if _supp is not None:
        head_pics = _supp(blob[15 + ln:_head_end], "Form", head_pics)''')
open(p,"w",encoding="utf-8").write(src)
print("patched2",p)

# --- 第三段：parse_exported_project 檢查器強化（v24-E）---
src=open(p,encoding="utf-8").read()
rep('''    for f in form_files + bas_files:
        chk("project_files_exist",
            os.path.isfile(os.path.join(out_dir, f)))''',
'''    for f in form_files + bas_files:
        chk("project_files_exist",
            os.path.isfile(os.path.join(out_dir, f)))
    # 第二十四輪 E 強化：孤兒 FRM/BAS（目錄有、專案清單無）、
    # 清單重複、BAS 程序平衡（證據：真專案 SCROLL-1/ATT 清單
    # 與檔案一一對應；IDE 實開未測，僅格式層級）
    _listed = {x.lower() for x in form_files + bas_files}
    chk("project_no_dup_files",
        len(form_files + bas_files) == len(_listed))
    for _f in files:
        if _f.lower().endswith((".frm", ".bas")):
            chk("no_orphan_frm_bas", _f.lower() in _listed)
    for _f in bas_files:
        _bp = os.path.join(out_dir, _f)
        if os.path.isfile(_bp):
            _bt = open(_bp, "rb").read().decode("latin1")
            _subs = len(re.findall(
                r"(?mi)^\\s*(?:Public\\s+|Private\\s+)?"
                r"(?:Sub|Function)\\s+\\w+", _bt))
            _ends = len(re.findall(
                r"(?mi)^\\s*End\\s+(?:Sub|Function)\\s*$", _bt))
            chk("bas_proc_balance", _subs == _ends)''')
rep('''        parsed = parse_text_frm(ftext)
        chk("frm_blocks_closed", parsed["unclosed"] == 0)''',
'''        parsed = parse_text_frm(ftext)
        # 第二十四輪 E：VERSION 與目標一致（VB6=5.00；VB2/VB3
        # 真檔 2.00，如 SCROLL-1/ATT；VB2 1.00 亦接受）、
        # VB6 Attribute VB_Name 與根表單名一致
        _vm = re.match(r"VERSION (\\d+\\.\\d+)", ftext)
        chk("frm_version_target", bool(_vm) and (
            _vm.group(1) == "5.00" if is_vbp
            else _vm.group(1) in ("1.00", "2.00")))
        if is_vbp and parsed["root"]:
            _am = re.search(
                r'Attribute VB_Name = "([^"]+)"', ftext)
            chk("frm_attribute_name", bool(_am) and
                _am.group(1) == parsed["root"]["name"])
        chk("frm_blocks_closed", parsed["unclosed"] == 0)''')
rep('''        for frx_name, ivs in spans.items():
            ivs.sort()
            for (a0, a1), (b0, _b1) in zip(ivs, ivs[1:]):
                chk("frx_records_no_overlap", a1 <= b0)
            size = os.path.getsize(os.path.join(out_dir, frx_name))
            chk("frx_records_within_file", ivs[-1][1] <= size)''',
'''        for frx_name, ivs in spans.items():
            # 第二十四輪 E：FRX 精確覆蓋（真檔 ADVSETTI/ALLTHETI/
            # SETTIME 記錄自 0 起無空洞恰覆蓋全檔）；重複參照
            # 同一記錄先去重再判空洞/覆蓋
            ivs = sorted(set(ivs))
            for (a0, a1), (b0, _b1) in zip(ivs, ivs[1:]):
                chk("frx_records_no_overlap", a1 <= b0)
                chk("frx_no_gap", a1 == b0)
            size = os.path.getsize(os.path.join(out_dir, frx_name))
            chk("frx_records_within_file", ivs[-1][1] <= size)
            chk("frx_exact_coverage",
                ivs[0][0] == 0 and ivs[-1][1] == size)''')
open(p,"w",encoding="utf-8").write(src)
print("patched3",p)
