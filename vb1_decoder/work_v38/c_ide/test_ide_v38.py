#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v38-C IDE（v29 起累積） 格式修正 + PKLite NE 解包單元/真樣本 + 負例測試。
證明：Shortcut 代碼表/token、BAS 首行、VBP 欄位、FRX $ 前綴、
strict v27 會抓舊偏差（數值 Shortcut、註解在 Attribute 前、
缺 VBP 欄位、缺 $、錯誤 CLSID、孤兒 FRX、同名無 Index）。
樣本只靜態分析；合成專案寫入暫存目錄。IDE 實開未測。"""
import importlib.util, os, shutil, struct, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import strict_checker_v38 as strict
spec = importlib.util.spec_from_file_location(
    "dec", os.path.join(HERE, "vb1_decoder.py"))
dec = importlib.util.module_from_spec(spec); spec.loader.exec_module(dec)
PASS = FAIL = 0
def chk(name, ok, extra=""):
    global PASS, FAIL
    if ok: PASS += 1
    else:
        FAIL += 1; print("FAIL", name, extra)

# 1) Shortcut 全代碼表（MenuAccelConstants）
expect_name = {1:"Ctrl+A",26:"Ctrl+Z",27:"F1",35:"F9",36:"F11",
    37:"F12",38:"Ctrl+F1",48:"Ctrl+F12",49:"Shift+F1",59:"Shift+F12",
    60:"Shift+Ctrl+F1",70:"Shift+Ctrl+F12",71:"Ctrl+Ins",
    72:"Shift+Ins",73:"Del",74:"Shift+Del",75:"Alt+Bksp"}
for c, n in expect_name.items():
    chk(f"shortcut_name_{c}", dec._fp_shortcut_name(c) == n,
        dec._fp_shortcut_name(c))
expect_tok = {1:"^A",26:"^Z",27:"{F1}",35:"{F9}",36:"{F11}",
    37:"{F12}",38:"^{F1}",48:"^{F12}",49:"+{F1}",59:"+{F12}",
    60:"+^{F1}",70:"+^{F12}",71:"^{INSERT}",72:"+{INSERT}",
    73:"{DEL}",74:"+{DEL}",75:"%{BKSP}"}
for c, t in expect_tok.items():
    chk(f"shortcut_tok_{c}", dec._exp_shortcut_token(c) == t,
        dec._exp_shortcut_token(c))
# F10 系列不存在：無任何代碼對映 F10
chk("shortcut_no_f10", all(
    "F10" not in (dec._fp_shortcut_name(c) or "")
    and "F10" not in (dec._exp_shortcut_token(c) or "")
    for c in range(1, 80)))
for c in (0, 76, 77, 78, 79, 200, None):
    chk(f"shortcut_unknown_{c}", dec._exp_shortcut_token(c) is None)
chk("shortcut_all_1_75", all(dec._exp_shortcut_token(c)
                             for c in range(1, 76)))

# 2) FRX $ 前綴（_ExpFrx 單元）
frx = dec._ExpFrx("Form1.frx", True)
ref_cap = frx.add_string(b"x" * 300, "Label", "Caption", "caption")
ref_txt = frx.add_string(b"a\r\nb", "TextBox", "Text", "text")
chk("frx_caption_dollar", ref_cap.startswith('$"Form1.frx":'), ref_cap)
chk("frx_text_no_dollar", ref_txt.startswith('"Form1.frx":'), ref_txt)
frx3 = dec._ExpFrx("FORM1.FRX", False)
chk("frx_vb3_bare", frx3.add_string(
    b"x" * 300, "Label", "Caption", "caption").startswith("FORM1.FRX:"))

# 3) 非有限浮點 / FontSize 整數化
chk("fmt_nan_comment",
    dec._exp_fmt_value(3, "Form", 0, "X", float("nan"))[1] == "comment")
chk("fmt_inf_comment",
    dec._exp_fmt_value(3, "Form", 0, "X", float("inf"))[1] == "comment")
chk("fmt_num_int", dec._exp_fmt_num(12.0) == "12"
    and dec._exp_fmt_num(9.75) == "9.75")

# 4) 合成 VB6 專案：正例全過 + 負例逐項被抓
def make_project(d, mutate=None):
    if os.path.isdir(d): shutil.rmtree(d)
    os.makedirs(d)
    # FRX: caption-string 記錄（u32 len + bytes）
    payload = b"x" * 300
    frx_data = struct.pack("<I", len(payload)) + payload
    open(os.path.join(d, "Form1.frx"), "wb").write(frx_data)
    frm = [
        "VERSION 5.00",
        "Begin VB.Form Form1",
        '   Caption         =   $"Form1.frx":0000',
        "   Begin VB.Menu mnuFile",
        '      Caption         =   "&File"',
        "      Shortcut        =   ^X",
        "   End",
        "   Begin VB.Menu mnuHelp",
        '      Caption         =   "&Help"',
        "      Shortcut        =   +{F1}",
        "   End",
        "End",
        'Attribute VB_Name = "Form1"',
        "Attribute VB_GlobalNameSpace = False",
        "Attribute VB_Creatable = False",
        "Attribute VB_PredeclaredId = True",
        "Attribute VB_Exposed = False",
        "Option Explicit",
    ]
    bas = ['Attribute VB_Name = "Module1"',
           "' [exported by vb1_decoder: pseudo-Basic]",
           "Public Sub Main()", "End Sub"]
    vbp = ['Type=Exe', 'Form=Form1.frm', 'Module=Module1; Module1.bas',
           'IconForm="Form1"', 'Startup="Form1"', 'HelpFile=""',
           'Title="T"', 'ExeName32="T.EXE"', 'Command32=""',
           'Name="T"', 'HelpContextID="0"', 'CompatibleMode="0"',
           "MajorVer=1", "MinorVer=0", "RevisionVer=0",
           "AutoIncrementVer=0", "ServerSupportFiles=0",
           "CompilationType=0", "OptimizationType=0",
           "FavorPentiumPro(tm)=0", "CodeViewDebugInfo=0",
           "NoAliasing=0", "BoundsCheck=0", "OverflowCheck=0",
           "FlPointCheck=0", "FDIVCheck=0", "UnroundedFP=0",
           "StartMode=0", "Unattended=0", "Retained=0",
           "ThreadPerObject=0", "MaxNumberOfThreads=1",
           "[MS Transaction Server]", "AutoRefresh=1"]
    if mutate == "numeric_shortcut":
        frm = [ln.replace("^X", "24") for ln in frm]
    elif mutate == "missing_dollar":
        frm = [ln.replace('$"Form1.frx"', '"Form1.frx"') for ln in frm]
    elif mutate == "bas_comment_first":
        bas = [bas[1], bas[0]] + bas[2:]
    elif mutate == "vbp_missing_field":
        vbp = [ln for ln in vbp if not ln.startswith("Command32")]
    elif mutate == "orphan_frx":
        open(os.path.join(d, "Orphan.frx"), "wb").write(b"\x00" * 8)
    elif mutate == "dup_no_index":
        frm = frm[:3] + ["   Begin VB.Label Label1", "   End",
                         "   Begin VB.Label Label1", "   End"] + frm[3:]
    elif mutate == "bad_clsid_picture":
        # 圖片記錄用 v26 誤 CLSID，strict v27 必須抓
        pic = b"BM" + b"\x00" * 60
        bad = bytes.fromhex("0435e30b918fce11e3d900aa004bb851")
        rec = struct.pack("<I", 16 + len(pic)) + bad + pic
        open(os.path.join(d, "Form1.frx"), "wb").write(frx_data + rec)
        frm = frm[:3] + [
            '   Picture         =   "Form1.frx":%04X' % len(frx_data)
        ] + frm[3:]
    for name, lines in (("Form1.frm", frm), ("Module1.bas", bas),
                        ("T.vbp", vbp)):
        open(os.path.join(d, name), "wb").write(
            ("\r\n".join(lines) + "\r\n").encode("latin1"))
    return d

tmp = tempfile.mkdtemp(prefix="ide_v28_")
try:
    good = make_project(os.path.join(tmp, "good"))
    sc = strict.check_project(good)
    fails = {k: v for k, v in sc["checks"].items() if v["ok"] < v["total"]}
    chk("synthetic_good_strict", not fails, str(fails) + str(sc["errors"]))
    rt = dec.parse_exported_project(good)
    rfails = {k: v for k, v in rt["checks"].items() if v["ok"] < v["total"]}
    chk("synthetic_good_roundtrip", not rfails,
        str(rfails) + str(rt["errors"]))
    neg_expect = {
        "numeric_shortcut": "frm_shortcut_token_format",
        "missing_dollar": "frx_string_dollar_prefix",
        "bas_comment_first": "bas_attribute_first_line",
        "vbp_missing_field": "vbp_designer_field_Command32",
        "orphan_frx": "frx_no_orphan",
        "dup_no_index": "frm_dup_name_index_valid",
        "bad_clsid_picture": "frx_record_parse",
    }
    for mut, check_name in neg_expect.items():
        d = make_project(os.path.join(tmp, mut), mut)
        sc = strict.check_project(d)
        c = sc["checks"].get(check_name, {"ok": 0, "total": 0})
        chk(f"negative_{mut}", c["total"] > 0 and c["ok"] < c["total"],
            f"{check_name}={c} errors={sc['errors'][:3]}")
finally:
    shutil.rmtree(tmp, ignore_errors=True)


# 5) v28-C 編碼：cp950 中文 + latin1 位元組保留 + 回讀一致
enc, rep = dec._exp_encode_text("中文註解 © ° ÿ")
chk("encoding_cp950", rep == 0 and b"\xa4\xa4" in enc
    and enc.endswith(b"\xa9 \xb0 \xff"), repr(enc))
chk("encoding_roundtrip",
    dec._exp_decode_text(enc) == "中文註解 © ° ÿ")
chk("encoding_no_qmark",
    b"????" not in dec._exp_encode_text("推定標籤保留")[0])

# 6) v28-C PKLite NE：合成暫存尾 + 真樣本解包 + 未解明標
# 合成串流：literal 'A' + 結束標記，暫存尾 'XY' append
plain, consumed, saved = dec._pklite_ne_decompress(
    bytes([0x82]) + b"XY" + bytes([0x00, 0x90, 0xBE, 0x00]), 100)
chk("pklite_synthetic_saved_tail",
    plain == b"AXY" and saved == 2 and consumed == 7,
    f"{plain} {consumed} {saved}")
for _name, _nseg in (("PKUNINST.EXE", 2), ("PKZIPW.EXE", 11),
                     ("pk250w16.exe", 4)):
    _p = os.path.join(HERE, "..", "..", "work_v28", "c_ide", "samples", _name)
    if not os.path.isfile(_p):
        print("SKIP sample", _name); continue
    _data = open(_p, "rb").read()
    _det = dec.detect_ne_packer(_data)
    chk(f"pklite_detect_{_name}",
        _det["name"] == "PKLite NE" and _det["unpackable"])
    _out, _info = dec.unpack_ne_packed(_data)
    _packed = [x for x in _info["segments"]
               if x["method"] == "pklite-ne-lz"]
    chk(f"pklite_unpack_{_name}",
        len(_packed) == _nseg
        and all(x["stream_exact"] for x in _packed)
        and _info["self_loading_cleared"]
        and dec._ne_segment_anomalies(_out, dec._ne_parse(_out)) == [],
        str(_info["segments"]))
    # reloc 表 XOR 解碼後型別/旗標合理
    _ne = dec._ne_parse(_out); _sane = _tot = 0
    for _seg in _ne["segments"]:
        if _seg["offset"] and _seg["flags"] & 0x100:
            _at = _seg["offset"] + _seg["length"]
            _cnt = struct.unpack_from("<H", _out, _at)[0]
            for _i in range(_cnt):
                _typ, _flg = _out[_at + 2 + _i * 8], _out[_at + 3 + _i * 8]
                _tot += 1
                if _typ in (0, 2, 3, 5, 11) and not _flg & ~7:
                    _sane += 1
    chk(f"pklite_reloc_sane_{_name}", _tot > 0 and _sane == _tot,
        f"{_sane}/{_tot}")
# Shrinker NE 真樣本解包（v29-C DEFLATE）+ WinLite 僅偵測
_p = os.path.join(HERE, "..", "..", "work_v28", "c_ide", "samples",
                  "SHRINK16.DLL")
if os.path.isfile(_p):
    _data = open(_p, "rb").read()
    _det = dec.detect_ne_packer(_data)
    chk("shrinker_detect", _det["name"] == "Shrinker NE"
        and _det["unpackable"] and _det["verified"])
    _out, _info = dec.unpack_ne_packed(_data)
    _packed = [x for x in _info["segments"]
               if x["method"] == "shrinker-deflate"]
    chk("shrinker_unpack_segments", len(_packed) == 4
        and all(x["stream_exact"] and x["bytes"] == x["alloc"]
                for x in _packed), str(_info["segments"]))
    chk("shrinker_unpack_rebuild",
        _info["self_loading_cleared"]
        and dec._ne_segment_anomalies(_out, dec._ne_parse(_out)) == [])
    _ne = dec._ne_parse(_out); _sane = _tot = 0
    for _seg in _ne["segments"]:
        if _seg["offset"] and _seg["flags"] & 0x100:
            _at = _seg["offset"] + _seg["length"]
            _cnt = struct.unpack_from("<H", _out, _at)[0]
            for _i in range(_cnt):
                _typ, _flg = _out[_at + 2 + _i * 8], _out[_at + 3 + _i * 8]
                _tot += 1
                if _typ in (0, 2, 3, 5, 11) and not _flg & ~7:
                    _sane += 1
    chk("shrinker_reloc_sane", _tot == 40 and _sane == _tot,
        f"{_sane}/{_tot}")
    # 合成: 截斷封裝 segment 應 raise 明標
    try:
        dec.unpack_shrinker_ne(_data[:40000])
        chk("shrinker_truncated_raises", False)
    except ValueError:
        chk("shrinker_truncated_raises", True)
else:
    print("SKIP sample SHRINK16.DLL")
_p = os.path.join(HERE, "..", "..", "work_v28", "c_ide", "samples",
                  "WINLITE.EXE")
if os.path.isfile(_p):
    _data = open(_p, "rb").read()
    chk("ne_detect_only_WINLITE.EXE",
        not dec.detect_ne_packer(_data)["unpackable"])
    try:
        dec.unpack_ne_packed(_data)
        chk("ne_unpack_raises_WINLITE.EXE", False)
    except ValueError as _e:
        chk("ne_unpack_raises_WINLITE.EXE", "未解" in str(_e), str(_e))

# v29-C: MAK 8.3 檔名 / 長行折行 / 負尺寸
_used = set()
_f1 = dec._exp_filename("OrderForm", ".FRM", _used, False)
_used.add(_f1.lower())
_f2 = dec._exp_filename("OrderForm2", ".FRM", _used, False)
chk("mak83_truncate", _f1 == "OrderFor.FRM" and _f2 == "OrderFo2.FRM",
    _f1 + " " + _f2)
chk("vb6_long_name_kept",
    dec._exp_filename("OrderForm", ".frm", set(), True)
    == "OrderForm.frm")
_long = 'x = "' + "a" * 600 + '" & "' + "b" * 600 + '"'
_wrapped = dec._exp_wrap_code_line(_long)
chk("wrap_long_line", all(len(x) <= 1000 for x in _wrapped)
    and _wrapped[0].endswith(" _"), str([len(x) for x in _wrapped]))
_long2 = 'y = "' + "c" * 1500 + '"'
_wrapped2 = dec._exp_wrap_code_line(_long2)
chk("wrap_long_string", all(len(x) <= 1000 for x in _wrapped2),
    str([len(x) for x in _wrapped2]))
chk("wrap_short_unchanged",
    dec._exp_wrap_code_line("x = 1") == ["x = 1"])

# 7) strict v28 負例：???? 降級 / Menu 非法屬性 / 超長行
tmp2 = tempfile.mkdtemp(prefix="ide_v28b_")
try:
    for mut, check_name in (("qmark", "text_no_qmark_run"),
                            ("menu_prop", "menu_prop_known"),
                            ("long_line", "text_line_length")):
        d = make_project(os.path.join(tmp2, mut))
        fp = os.path.join(d, "Form1.frm")
        raw = open(fp, "rb").read()
        if mut == "qmark":
            raw = raw.replace(b"Option Explicit",
                              b"' ????\r\nOption Explicit")
        elif mut == "menu_prop":
            raw = raw.replace(b"Shortcut        =   ^X",
                              b"BackColor       =   &HFF&")
        else:
            raw = raw.replace(b"Option Explicit",
                              b"' " + b"x" * 1100 + b"\r\nOption Explicit")
        open(fp, "wb").write(raw)
        sc = strict.check_project(d)
        c = sc["checks"].get(check_name, {"ok": 0, "total": 0})
        chk(f"negative_v28_{mut}",
            c["total"] > 0 and c["ok"] < c["total"],
            f"{check_name}={c}")
finally:
    shutil.rmtree(tmp2, ignore_errors=True)

# v29-C strict 負例：MAK 非 8.3 / Object 行格式 / Type 不平衡
tmp3 = tempfile.mkdtemp(prefix="ide_v29_")
try:
    d = os.path.join(tmp3, "mak83"); os.makedirs(d)
    open(os.path.join(d, "OrderForm.FRM"), "wb").write(
        b"VERSION 2.00\r\nBegin Form OrderForm\r\nEnd\r\n")
    open(os.path.join(d, "TEST.MAK"), "wb").write(
        b'OrderForm.FRM\r\nProjWinSize=100,373,248,215\r\n'
        b'ProjWinShow=2\r\nTitle="TEST"\r\nExeName="TEST.EXE"\r\n')
    sc = strict.check_project(d)
    c = sc["checks"].get("mak_filename_83", {"ok": 0, "total": 0})
    chk("negative_v29_mak83", c["total"] > 0 and c["ok"] < c["total"],
        str(c))
    d2 = make_project(os.path.join(tmp3, "objfmt"))
    fp = os.path.join(d2, "Form1.frm")
    raw = open(fp, "rb").read().replace(
        b"VERSION 5.00",
        b'VERSION 5.00\r\nObject = "{F9043C88-F6F2-101A-A3C9-'
        b'08002B2F49FB}#1.2#0; COMDLG32.OCX"')
    open(fp, "wb").write(raw)
    sc = strict.check_project(d2)
    c = sc["checks"].get("frm_object_line_format",
                         {"ok": 0, "total": 0})
    chk("negative_v29_object_format",
        c["total"] > 0 and c["ok"] < c["total"], str(c))
    d3 = make_project(os.path.join(tmp3, "typebal"))
    fp = os.path.join(d3, "Module1.bas")
    raw = open(fp, "rb").read() + b"Type Foo\r\n X As Integer\r\n"
    open(fp, "wb").write(raw)
    sc = strict.check_project(d3)
    c = sc["checks"].get("bas_type_enum_balance",
                         {"ok": 0, "total": 0})
    chk("negative_v29_type_balance",
        c["total"] > 0 and c["ok"] < c["total"], str(c))
finally:
    shutil.rmtree(tmp3, ignore_errors=True)

# v30-C: Shrinker 多真樣本（資源尾段搬移）/ WinLite 佈局 /
# MSLANGLOAD 非 packer / strict 容器 TabIndex + VBX 前綴重複
def _res_bytes(data):
    ne = dec._ne_parse(data); out = []
    if ne["resource_tab"] and not (
            ne.get("resident_tab")
            and ne["resource_tab"] >= ne["resident_tab"]):
        p = ne["resource_tab"]
        shift = struct.unpack_from("<H", data, p)[0]; p += 2
        while p + 8 <= len(data):
            t, c = struct.unpack_from("<HH", data, p); p += 8
            if t == 0:
                break
            for _ in range(c):
                sec, ln, fl, rid, _r = struct.unpack_from(
                    "<HHHHI", data, p); p += 12
                if sec:
                    out.append((t, rid, data[sec << shift:
                                             (sec << shift)
                                             + (ln << shift)]))
    return out

for _rel, _nres, _ndef in (
        (("work_v29", "e_blind", "samples", "win3_ChinSoli",
          "extracted", "CHINASOL.EXE"), 30, 16),
        (("work_v29", "e_blind", "samples", "win3_ChinSoli",
          "extracted", "chsol.dll"), 78, 2)):
    _p = os.path.join(HERE, "..", "..", *_rel)
    if not os.path.isfile(_p):
        print("SKIP sample", _rel[-1]); continue
    _data = open(_p, "rb").read()
    _out, _info = dec.unpack_ne_packed(_data)
    _packed = [x for x in _info["segments"]
               if x["method"] == "shrinker-deflate"]
    chk(f"shrinker_v30_{_rel[-1]}_deflate",
        len(_packed) == _ndef
        and all(x["stream_exact"] and x["bytes"] == x["alloc"]
                for x in _packed), str(_info["segments"]))
    chk(f"shrinker_v30_{_rel[-1]}_resources",
        _info["resources_moved"] == _nres
        and _res_bytes(_data) == _res_bytes(_out)
        and dec.detect_ne_packer(_out) is None,
        str(_info.get("resources_moved")))

_p = os.path.join(HERE, "..", "..", "work_v28", "c_ide", "samples",
                  "WINLITE.EXE")
if os.path.isfile(_p):
    _data = open(_p, "rb").read()
    _det = dec.detect_ne_packer(_data)
    chk("winlite_boilerplate_evidence",
        _det["name"] == "WinLite"
        and "boilerplate" in _det["evidence"]
        and "identity" in _det["evidence"], _det["evidence"])
    _lay = dec.winlite_layout(_data)
    _seg = {x["index"]: x for x in _lay["segments"]}
    chk("winlite_layout",
        _seg[2]["file_space_inferred"] == 15472
        and _seg[2]["declared_length"] == 24128
        and _seg[3]["file_space_inferred"] == 6128
        and _seg[3]["declared_length"] == 52668
        and len(_lay["resources"]) == 10
        and len(_lay["blockers"]) == 4, str(_lay)[:200])
    chk("winlite_layout_none_for_other",
        dec.winlite_layout(b"MZ" + b"\0" * 200) is None)
    # v31-C: 明文 reloc 表定位 + Armor 解密區間盤點
    chk("winlite_reloc_seg1",
        _seg[1]["reloc_count"] == 15
        and _seg[1]["reloc_table_off"] == 3929
        and _seg[1]["trailer_bytes"] == 29, str(_seg[1]))
    chk("winlite_reloc_seg2",
        _seg[2]["reloc_count"] == 78
        and _seg[2]["stream_end_inferred"] == 14837
        and _seg[2]["trailer_bytes"] == 9, str(_seg[2]))
    chk("winlite_armor_region",
        _lay["armor"]["decrypt_start"] == 0x58
        and _lay["armor"]["decrypt_count"] == 3409
        and _lay["armor"]["decrypt_end"] == 0xDA9
        and _lay["armor"]["load_app_seg"] == 0x847,
        str(_lay["armor"]))

_p = os.path.join(HERE, "..", "..", "work_v28", "e_blind", "samples",
                  "win3_winfit", "extracted", "winfit.dll")
if os.path.isfile(_p):
    _data = open(_p, "rb").read()
    _det = dec.detect_ne_packer(_data)
    chk("mslangload_not_packer",
        _det["name"] == "NE self-loading（MSLANGLOAD）"
        and _det.get("packer") is False, str(_det))
    try:
        dec.unpack_ne_packed(_data)
        chk("mslangload_unpack_raises", False)
    except ValueError as _e:
        chk("mslangload_unpack_raises", "非封裝" in str(_e), str(_e))

tmp4 = tempfile.mkdtemp(prefix="ide_v30_")
try:
    # 跨容器 TabIndex 重複合法 / 同容器重複被抓
    d = os.path.join(tmp4, "tab"); os.makedirs(d)
    open(os.path.join(d, "Form1.FRM"), "wb").write(
        b"VERSION 2.00\r\nBegin Form Form1\r\n"
        b"   Begin PictureBox Pic1\r\n      TabIndex = 0\r\n"
        b"      Begin TextBox Text1\r\n         TabIndex = 1\r\n"
        b"      End\r\n   End\r\n"
        b"   Begin Label Label1\r\n      TabIndex = 1\r\n"
        b"   End\r\nEnd\r\n")
    open(os.path.join(d, "TEST.MAK"), "wb").write(
        b'Form1.FRM\r\nProjWinSize=100,373,248,215\r\n'
        b'ProjWinShow=2\r\nTitle="TEST"\r\nExeName="TEST.EXE"\r\n')
    sc = strict.check_project(d)
    c = sc["checks"].get("frm_tabindex_unique",
                         {"ok": 0, "total": 0})
    chk("strict_tabindex_container_scope_ok",
        c["total"] == 1 and c["ok"] == 1, str(c))
    fp = os.path.join(d, "Form1.FRM")
    raw = open(fp, "rb").read().replace(
        b"Begin Label Label1\r\n      TabIndex = 1",
        b"Begin Label Label1\r\n      TabIndex = 0")
    open(fp, "wb").write(raw)
    sc = strict.check_project(d)
    c = sc["checks"].get("frm_tabindex_unique",
                         {"ok": 0, "total": 0})
    chk("strict_tabindex_same_container_dup_caught",
        c["total"] == 1 and c["ok"] == 0, str(c))
    # MAK VBX 前綴重複被抓
    d2 = os.path.join(tmp4, "vbx"); os.makedirs(d2)
    open(os.path.join(d2, "Form1.FRM"), "wb").write(
        b"VERSION 2.00\r\nBegin Form Form1\r\nEnd\r\n")
    open(os.path.join(d2, "TEST.MAK"), "wb").write(
        b'Form1.FRM\r\nW3DLABEL.VBX\r\n3DLABEL.VBX\r\n'
        b'ProjWinSize=100,373,248,215\r\nProjWinShow=2\r\n'
        b'Title="TEST"\r\nExeName="TEST.EXE"\r\n')
    sc = strict.check_project(d2)
    c = sc["checks"].get("mak_vbx_no_prefix_dup",
                         {"ok": 0, "total": 0})
    chk("strict_vbx_prefix_dup_caught",
        c["total"] == 1 and c["ok"] == 0, str(c))
    # v31-C strict 新檢查負例：未定義顏色常數/幾何非數值/
    # 程序名重複/模組在表單前
    d3 = os.path.join(tmp4, "v31"); os.makedirs(d3)
    open(os.path.join(d3, "Form1.FRM"), "wb").write(
        b"VERSION 2.00\r\nBegin Form Form1\r\n"
        b"   BackColor = NOSUCHCONST\r\n   Left = abc\r\n"
        b"End\r\nSub Foo()\r\nEnd Sub\r\n"
        b"Sub Foo()\r\nEnd Sub\r\n")
    open(os.path.join(d3, "TEST.MAK"), "wb").write(
        b'Module1.BAS\r\nForm1.FRM\r\n'
        b'ProjWinSize=100,373,248,215\r\nProjWinShow=2\r\n'
        b'Title="TEST"\r\nExeName="TEST.EXE"\r\n')
    open(os.path.join(d3, "Module1.BAS"), "wb").write(
        b"Const OTHER = 1\r\n")
    sc = strict.check_project(d3)
    for _k in ("frm_color_const_defined", "geom_prop_numeric",
               "proc_names_unique", "project_forms_before_modules"):
        c = sc["checks"].get(_k, {"ok": 0, "total": 0})
        chk("strict_v31_" + _k + "_caught",
            c["total"] >= 1 and c["ok"] < c["total"], str(c))
    # 正例：常數有定義則通過
    open(os.path.join(d3, "Module1.BAS"), "wb").write(
        b"Const NOSUCHCONST = 192\r\n")
    sc = strict.check_project(d3)
    c = sc["checks"].get("frm_color_const_defined",
                         {"ok": 0, "total": 0})
    chk("strict_v31_color_const_defined_ok",
        c["total"] == 1 and c["ok"] == 1, str(c))
finally:
    shutil.rmtree(tmp4, ignore_errors=True)

# v31-C: code 段 VERSION.prop 不得覆寫 FRM 版本（ACCIS 證據）
chk("parse_text_frm_version_not_overwritten",
    dec.parse_text_frm(
        "VERSION 5.00\nBegin VB.Form F\nEnd\n"
        "Sub X()\nVERSION.prop_0370 = ACCIS_VERSION\n"
        "End Sub\n")["version"] == "5.00")

# v32-C: strict 新檢查負例（縮排/字串引號/數值/Font旗標）+ WinLite stream_stats
_tmp5 = tempfile.mkdtemp()
try:
    _d = os.path.join(_tmp5, "v32"); os.makedirs(_d)
    open(os.path.join(_d, "TEST.MAK"), "wb").write(
        b'FORM1.FRM\r\nProjWinSize=100,373,248,215\r\n'
        b'ProjWinShow=2\r\nTitle="TEST"\r\nExeName="TEST.EXE"\r\n')
    open(os.path.join(_d, "FORM1.FRM"), "wb").write(
        b"VERSION 2.00\r\nBegin Form Form1\r\n"
        b"   Caption = 0\r\n"          # 字串型+整數：應抓
        b"  Interval = \"x\"\r\n"      # 縮排錯+數值型非整數：應抓
        b"   FontBold = 1\r\n"          # Font 旗標非 -1/0：應抓
        b"   FontSize = 0\r\n"          # FontSize 非正：應抓
        b"End\r\n")
    _sc = strict.check_project(_d)
    for _k in ("string_prop_quoted", "numeric_prop_integer",
               "font_flag_boolean", "font_size_numeric",
               "frm_indent_depth"):
        _c = _sc["checks"].get(_k, {"ok": 0, "total": 0})
        chk("strict_v32_" + _k + "_caught",
            _c["total"] >= 1 and _c["ok"] < _c["total"], str(_c))
finally:
    shutil.rmtree(_tmp5, ignore_errors=True)
_wl = os.path.join(HERE, "..", "..", "work_v31", "c_ide_ne",
                   "samples", "WINLITE.EXE")
if os.path.isfile(_wl):
    _lay = dec.winlite_layout(open(_wl, "rb").read())
    chk("winlite_stream_stats",
        _lay is not None and all(
            s.get("stream_stats") and s["stream_stats"]["bytes"] > 0
            for s in _lay["segments"]),
        str(_lay and [s.get("stream_stats")
                      for s in _lay["segments"]]))

# v33-C: VB5/VB6 轉介（合成 PE import MSVBVM60/50）+ 設計段
# 註解搬移 + strict v33 新檢查負例
def _synth_pe(dll_name):
    buf = bytearray(0x400)
    buf[0:2] = b"MZ"
    struct.pack_into("<I", buf, 0x3C, 0x80)
    buf[0x80:0x84] = b"PE\x00\x00"
    struct.pack_into("<HH", buf, 0x84, 0x14C, 1)      # machine, nsec
    struct.pack_into("<H", buf, 0x94, 224)             # opt_size
    opt = 0x98
    struct.pack_into("<H", buf, opt, 0x10B)            # PE32
    struct.pack_into("<II", buf, opt + 96 + 8, 0x1000, 40)  # import dir
    sec = opt + 224
    buf[sec:sec + 5] = b".text"
    struct.pack_into("<IIII", buf, sec + 8, 0x200, 0x1000, 0x200, 0x200)
    struct.pack_into("<IIIII", buf, 0x200, 0, 0, 0, 0x1028, 0)
    buf[0x228:0x228 + len(dll_name) + 1] = dll_name.encode() + b"\x00"
    return bytes(buf)

for _dll, _ver in (("MSVBVM60.DLL", 6), ("MSVBVM50.DLL", 5)):
    _scan = dec.scan_format_bytes(_synth_pe(_dll), "synth.exe")
    chk(f"vb{_ver}_scan_referral",
        _scan["vb_version"] == _ver and _scan.get("referral")
        and "張書維的 VB6 反編譯器" in _scan["referral"]
        and "https://github.com/game76420/vb6-decompiler"
        in _scan["referral"], str(_scan.get("referral")))
    chk(f"vb{_ver}_render_scan_referral",
        "轉介：" in dec.render_scan(_scan)
        and "vb6-decompiler" in dec.render_scan(_scan))
    _pe = dec.analyze_pe_dll_bytes(_synth_pe(_dll), "synth.ocx")
    chk(f"vb{_ver}_pe_dll_referral",
        _pe is not None and _pe.get("referral")
        and "vb6-decompiler" in dec.render_pe_dll(_pe),
        str(_pe and _pe.get("referral")))
chk("vb56_referral_none_for_vb3", dec.vb56_referral_text(3) is None)
_scan_ne = dec.scan_format_bytes(b"MZ" + b"\x00" * 100, "x.exe")
chk("non_vb_no_referral", _scan_ne.get("referral") is None)

# GUI 轉介 helper（純邏輯 import，不開視窗）
_spec_g = importlib.util.spec_from_file_location(
    "gui_v34", os.path.join(HERE, "vb1_gui.py"))
_gui = importlib.util.module_from_spec(_spec_g)
_spec_g.loader.exec_module(_gui)
_tmp6 = tempfile.mkdtemp()
try:
    _p = os.path.join(_tmp6, "synth6.exe")
    open(_p, "wb").write(_synth_pe("MSVBVM60.DLL"))
    _ref = _gui.vb56_referral_for_path(_p)
    chk("gui_vb6_referral", bool(_ref)
        and "張書維的 VB6 反編譯器" in _ref
        and "https://github.com/game76420/vb6-decompiler" in _ref,
        str(_ref))
    chk("gui_non_vb1_message_referral",
        "vb6-decompiler" in _gui.non_vb1_message(_p))
    chk("gui_referral_missing_file",
        _gui.vb56_referral_for_path(
            os.path.join(_tmp6, "nope.exe")) is None)
finally:
    shutil.rmtree(_tmp6, ignore_errors=True)

# strict v33 負例：設計段註解/FRX offset 短/顏色格式/
# VBP Type 非首行/MAK 尾段不連續/Attribute 值格式
_tmp7 = tempfile.mkdtemp()
try:
    _d = os.path.join(_tmp7, "v33"); os.makedirs(_d)
    open(os.path.join(_d, "TEST.MAK"), "wb").write(
        b'FORM1.FRM\r\nProjWinSize=100,373,248,215\r\n'
        b'Title="TEST"\r\nProjWinShow=2\r\n'
        b'IconForm="Form1"\r\nExeName="TEST.EXE"\r\n')
    open(os.path.join(_d, "FORM1.FRM"), "wb").write(
        b"VERSION 2.00\r\nBegin Form Form1\r\n"
        b"   ' [unresolved] prop_1 = 0\r\n"
        b"   BackColor = &HFF&\r\n"
        b"   Icon = FORM1.FRX:0\r\n"
        b"End\r\n")
    open(os.path.join(_d, "FORM1.FRX"), "wb").write(
        struct.pack("<I", 0))
    _sc = strict.check_project(_d)
    for _k in ("frm_no_design_comment_lines",
               "frx_offset_min4_digits",
               "color_hex_8digit_ampersand",
               "mak_meta_tail_consecutive"):
        _c = _sc["checks"].get(_k, {"ok": 0, "total": 0})
        chk("strict_v33_" + _k + "_caught",
            _c["total"] >= 1 and _c["ok"] < _c["total"], str(_c))
    _d2 = os.path.join(_tmp7, "v33vbp"); os.makedirs(_d2)
    open(os.path.join(_d2, "TEST.vbp"), "wb").write(
        b'Form=Form1.frm\r\nType=Exe\r\n')
    open(os.path.join(_d2, "Form1.frm"), "wb").write(
        b"VERSION 5.00\r\nBegin VB.Form Form1\r\nEnd\r\n"
        b'Attribute VB_Name = "Form1"\r\n'
        b"Attribute VB_GlobalNameSpace = True\r\n")
    _sc = strict.check_project(_d2)
    for _k in ("vbp_type_first_line", "frm_attribute_value_format"):
        _c = _sc["checks"].get(_k, {"ok": 0, "total": 0})
        chk("strict_v33_" + _k + "_caught",
            _c["total"] >= 1 and _c["ok"] < _c["total"], str(_c))
finally:
    shutil.rmtree(_tmp7, ignore_errors=True)


# --- v34-C 新增 ---
# 設計屬性字母序排序 helper
_sorted = dec._exp_sort_design_lines(
    ["TabIndex = 1", "Caption = \"x\"", "BeginProperty Font",
     "   Name = \"Helv\"", "EndProperty", "BackColor = &H0&"])
chk("v34_alpha_sort",
    [ln.split("=")[0].strip() for ln in _sorted
     if "=" in ln and not ln.startswith("   ")] ==
    ["BackColor", "Caption", "TabIndex"], str(_sorted))
chk("v34_alpha_font_block_intact",
    _sorted.index("BeginProperty Font") + 2 ==
    _sorted.index("EndProperty"), str(_sorted))
# 字串字面值閉合 + 0x85 非行界（ENCRYP 根因）
chk("v34_string_closed_85",
    dec._exp_string_literals_closed(
        'x = "a\x85b"  \' comment\r\ny = 1'))
chk("v34_string_unclosed_caught",
    not dec._exp_string_literals_closed('x = "abc\r\ny = 1'))
# FRX remap：字母序後參照序重排（VB6 引號參照形）
class _FakeFrx:
    filename = "F.frx"
    data = bytearray(b"A" * 10 + b"B" * 20)
    entries = [{"offset": 0, "record_bytes": 10},
               {"offset": 10, "record_bytes": 20}]
_f = _FakeFrx()
_out = dec._exp_remap_frx(
    ['Icon = "F.frx":000A', 'Picture = "F.frx":0000'], _f)
chk("v34_frx_remap_quoted",
    _out == ['Icon = "F.frx":0000', 'Picture = "F.frx":0014']
    and bytes(_f.data) == b"B" * 20 + b"A" * 10, str(_out))
# VBX 前綴 cohort / CommonDialog 對映
chk("v34_commondialog_map",
    dec._EXP_VBX_CLASS_FILES.get("VBX:CommonDialog") ==
    ("CMDIALOG.VBX",))
# referral_url 結構欄位 + 無後綴 import 正規化
_scan = dec.scan_format_bytes(_synth_pe("MSVBVM60"), "synth.exe")
chk("v34_noext_import_referral",
    _scan["vb_version"] == 6
    and _scan.get("referral_url") ==
    "https://github.com/game76420/vb6-decompiler", str(_scan))
# delay-load import 合成 PE：import 目錄空、delay 目錄指向
# ImgDelayDescr（attributes=1 RVA 形）
_buf = bytearray(_synth_pe("KERNEL32.DLL"))
_opt = 0x98
struct.pack_into("<II", _buf, _opt + 96 + 13 * 8, 0x1100, 64)
struct.pack_into("<II", _buf, 0x300, 1, 0x1128)
_buf[0x328:0x328 + 13] = b"MSVBVM50.DLL\x00"
_scan = dec.scan_format_bytes(bytes(_buf), "synth.exe")
chk("v34_delay_import_referral",
    _scan["vb_version"] == 5 and _scan.get("referral")
    and any("delay-load" in e for e in _scan["evidence"]),
    str(_scan))
# 文字 FRM VERSION 5.00 / VBP 轉介
_scan = dec.scan_format_bytes(
    b'VERSION 5.00\r\nBegin VB.Form Form1\r\nEnd\r\n', "F.frm")
chk("v34_text_frm50_referral",
    _scan["vb_version"] is None and _scan.get("referral")
    and "未區分" in _scan["referral"], str(_scan))
_scan = dec.scan_format_bytes(
    b'VERSION 2.00\r\nBegin Form Form1\r\nEnd\r\n', "F.FRM")
chk("v34_text_frm20_no_referral",
    _scan.get("referral") is None and _scan["vb_version"] == 3,
    str(_scan))
_scan = dec.scan_format_bytes(
    b'Type=Exe\r\nForm=Form1.frm\r\nName="P"\r\n', "P.vbp")
chk("v34_vbp_referral",
    _scan["format"] == "vbp-project" and _scan.get("referral"),
    str(_scan))
# VB4 明示不轉介
_scan = dec.scan_format_bytes(_synth_pe("VB40032.DLL"), "synth.exe")
chk("v34_vb4_no_referral_explicit",
    _scan["vb_version"] == 4 and _scan.get("referral") is None
    and any("VB4" in e and "未驗證" in e
            for e in _scan["evidence"]), str(_scan))
# GUI 精確版本 + VB4 訊息
_tmp8 = tempfile.mkdtemp()
try:
    _p5 = os.path.join(_tmp8, "synth5.exe")
    open(_p5, "wb").write(_synth_pe("MSVBVM50.DLL"))
    _v, _r, _u = _gui.vb56_scan_for_path(_p5)
    chk("v34_gui_exact_version",
        _v == 5 and _u and "VB5 程式" in
        _gui.non_vb1_message(_p5), str((_v, _u)))
    _p4 = os.path.join(_tmp8, "synth4.exe")
    open(_p4, "wb").write(_synth_pe("VB40032.DLL"))
    chk("v34_gui_vb4_message",
        "VB4 程式" in _gui.non_vb1_message(_p4)
        and "未驗證" in _gui.non_vb1_message(_p4))
finally:
    shutil.rmtree(_tmp8, ignore_errors=True)
# strict v34 負例：非字母序/Index 非整數/未閉合字串/
# MAK meta 未引號/VBP 欄值引號/Font 欄序/FRX 非單調
_tmp9 = tempfile.mkdtemp()
try:
    _d = os.path.join(_tmp9, "v34"); os.makedirs(_d)
    open(os.path.join(_d, "TEST.MAK"), "wb").write(
        b'FORM1.FRM\r\nProjWinSize=100,373,248,215\r\n'
        b'ProjWinShow=2\r\nIconForm="Form1"\r\n'
        b'Title=TEST\r\nExeName="TEST.EXE"\r\n')
    open(os.path.join(_d, "FORM1.FRM"), "wb").write(
        b"VERSION 2.00\r\nBegin Form Form1\r\n"
        b"   TabIndex = 1\r\n"
        b'   Caption = "x"\r\n'
        b"   Begin CommandButton Command1\r\n"
        b"      Index = abc\r\n"
        b"      Icon = FORM1.FRX:0010\r\n"
        b"      Picture = FORM1.FRX:0000\r\n"
        b"   End\r\nEnd\r\n"
        b'Private Sub Form_Load()\r\n   x = "unclosed\r\n'
        b"End Sub\r\n")
    open(os.path.join(_d, "FORM1.FRX"), "wb").write(b"\x00" * 64)
    _sc = strict.check_project(_d)
    for _k in ("frm_design_props_alpha", "frm_index_integer",
               "code_string_literals_closed", "mak_meta_quoted",
               "frx_offset_monotonic"):
        _c = _sc["checks"].get(_k, {"ok": 0, "total": 0})
        chk("strict_v34_" + _k + "_caught",
            _c["total"] >= 1 and _c["ok"] < _c["total"], str(_c))
    _d2 = os.path.join(_tmp9, "v34vbp"); os.makedirs(_d2)
    open(os.path.join(_d2, "TEST.vbp"), "wb").write(
        b'Type=Exe\r\nForm=Form1.frm\r\n'
        b'CompilationType="0"\r\n')
    open(os.path.join(_d2, "Form1.frm"), "wb").write(
        b"VERSION 5.00\r\nBegin VB.Form Form1\r\n"
        b"   BeginProperty Font\r\n"
        b"      Size = 9.75\r\n"
        b'      Name = "Helv"\r\n'
        b"      Charset = 0\r\n      Weight = 400\r\n"
        b"      Underline = 0\r\n      Italic = 0\r\n"
        b"      Strikethrough = 0\r\n   EndProperty\r\n"
        b"End\r\n"
        b'Attribute VB_Name = "Form1"\r\n')
    _sc = strict.check_project(_d2)
    for _k in ("vbp_field_value_format", "frm_font_field_order"):
        _c = _sc["checks"].get(_k, {"ok": 0, "total": 0})
        chk("strict_v34_" + _k + "_caught",
            _c["total"] >= 1 and _c["ok"] < _c["total"], str(_c))
finally:
    shutil.rmtree(_tmp9, ignore_errors=True)


# --- v35-C 新增 ---
# designer 對齊填充（含 Font 內行、>16 推定 fallback、註解不動）
chk("v35_pad_design",
    dec._exp_pad_design_lines(
        ['Caption = "x"', '   Name = "Helv"',
         'VeryLongPropertyName = 1', "' comment = x",
         'BeginProperty Font']) ==
    ['Caption         =   "x"', '   Name            =   "Helv"',
     'VeryLongPropertyName =   1', "' comment = x",
     'BeginProperty Font'],
    str(dec._exp_pad_design_lines(['Caption = "x"'])))
# 生成 LinkTopic designer 預設 Form1（原始碼層；匯出驗證另計）
_src = open(os.path.join(HERE, "vb1_decoder.py"), encoding="utf-8").read()
chk("v35_linktopic_generated_form1",
    '\'LinkTopic = "Form1"\'' in _src
    and 'LinkTopic = "{form_name}"' not in _src)
# 文字 designer/project 辨識
for _name, _data, _fn, _kind, _ver in (
    ("frm40", b'VERSION 4.00\r\nBegin VB.Form frmAbout \r\nEnd\r\n',
     "F.frm", "vb4", 4),
    ("cls", b'VERSION 1.0 CLASS\r\nBEGIN\r\n  MultiUse = -1\r\nEND\r\n',
     "C.cls", "vb456", None),
    ("vbg", b'VBGROUP 5.0\r\nProject=P.vbp\r\n', "G.vbg", "vb56", None),
    ("vbp_vb4", b'Form=Form1.frm\r\nModule=M; M.bas\r\nProjWinSize=1,2,3,4\r\n',
     "P.vbp", "vb4", 4),
    ("vbp_vb56", b'Type=Exe\r\nForm=Form1.frm\r\n', "P.vbp", "vb56", None),
):
    _scan = dec.scan_format_bytes(_data, _fn)
    chk("v35_scan_" + _name,
        _scan.get("referral_kind") == _kind
        and _scan.get("vb_version") == _ver, str(_scan))
    if _kind == "vb4":
        chk("v35_scan_" + _name + "_no_url",
            _scan.get("referral_url") is None, str(_scan))
_scan = dec.scan_format_bytes(
    b'FORM1.FRM\r\nProjWinSize=1,2,3,4\r\nProjWinShow=2\r\n', "P.MAK")
chk("v35_scan_mak", _scan["format"] == "mak-project"
    and _scan.get("referral_label") == "VB2/VB3", str(_scan))
# .NET 不轉介 VB6
_scan = dec.scan_format_bytes(_synth_pe("mscoree.dll"), "N.exe")
chk("v35_dotnet_no_vb6_referral",
    _scan.get("referral_kind") == "dotnet"
    and _scan.get("referral_url") is None
    and _scan.get("vb_version") is None
    and "不適用" in (_scan.get("referral") or ""), str(_scan))
# VB5! header：入口 push 指向 header、無 runtime import
_buf = bytearray(_synth_pe("KERNEL32.DLL"))
_opt = 0x98
struct.pack_into("<I", _buf, _opt + 16, 0x1000)       # entry RVA
struct.pack_into("<I", _buf, _opt + 28, 0x400000)     # image base
_buf[0x200] = 0x68                                    # push imm32
struct.pack_into("<I", _buf, 0x201, 0x400000 + 0x1080)
_buf[0x280:0x284] = b"VB5!"
struct.pack_into("<H", _buf, 0x284, 9782)
_buf[0x286:0x288] = b"*\x00"
struct.pack_into("<III", _buf, 0x280 + 40,
                 0x401090, 0x4010A0, 0x4010B0)
_scan = dec.scan_format_bytes(bytes(_buf), "H.exe")
chk("v35_vb5_header_referral_undifferentiated",
    _scan.get("referral_kind") == "vb56"
    and _scan.get("vb_version") is None
    and _scan.get("vb_header", {}).get("via") == "entry-push"
    and "未區分" in (_scan.get("referral") or ""), str(_scan))
# 隨機 VB5! 字串（lang 欄無效）不誤判
_buf2 = bytearray(_synth_pe("KERNEL32.DLL"))
_buf2[0x280:0x284] = b"VB5!"
_scan = dec.scan_format_bytes(bytes(_buf2), "R.exe")
chk("v35_random_vb5_no_referral",
    _scan.get("referral_kind") is None
    and _scan.get("vb_header") is None, str(_scan))
# bound import runtime 名
_buf3 = bytearray(_synth_pe("KERNEL32.DLL"))
struct.pack_into("<II", _buf3, _opt + 96 + 11 * 8, 0x1100, 64)
struct.pack_into("<IHH", _buf3, 0x300, 12345, 0x20, 0)
_buf3[0x320:0x320 + 13] = b"MSVBVM60.DLL\x00"
_scan = dec.scan_format_bytes(bytes(_buf3), "B.exe")
chk("v35_bound_import_referral",
    _scan.get("vb_version") == 6
    and any("bound import" in e for e in _scan["evidence"]),
    str(_scan))
# GUI：.NET / VB4 FRM 訊息不誤標 VB5/VB6
_tmp10 = tempfile.mkdtemp()
try:
    _pn = os.path.join(_tmp10, "n.exe")
    open(_pn, "wb").write(_synth_pe("mscoree.dll"))
    chk("v35_gui_dotnet_message",
        ".NET 程式" in _gui.non_vb1_message(_pn)
        and _gui.vb56_scan_for_path(_pn) == (None, None, None))
    _pf = os.path.join(_tmp10, "f.frm")
    open(_pf, "wb").write(
        b'VERSION 4.00\r\nBegin VB.Form frmAbout \r\nEnd\r\n')
    chk("v35_gui_vb4_frm",
        _gui.vb4_for_path(_pf)
        and "VB4" in _gui.non_vb1_message(_pf))
finally:
    shutil.rmtree(_tmp10, ignore_errors=True)
# strict v35 負例：未對齊/列舉超域/布林擴列；正例 VBX 不誤抓
_tmp11 = tempfile.mkdtemp()
try:
    _d = os.path.join(_tmp11, "v35"); os.makedirs(_d)
    open(os.path.join(_d, "TEST.MAK"), "wb").write(
        b'FORM1.FRM\r\nProjWinSize=1,2,3,4\r\nProjWinShow=2\r\n'
        b'IconForm="Form1"\r\nTitle="T"\r\nExeName="T.EXE"\r\n')
    open(os.path.join(_d, "FORM1.FRM"), "wb").write(
        b"VERSION 2.00\r\nBegin Form Form1\r\n"
        b'   Caption = "x"\r\n'
        b"   BorderStyle     =   9\r\n"
        b"   KeyPreview      =   1\r\n"
        b"   Begin SSPanel Panel1\r\n"
        b"      Alignment       =   8\r\n"
        b"   End\r\n"
        b"   Begin Shape Shape1\r\n"
        b"      BorderStyle     =   6\r\n"
        b"   End\r\nEnd\r\n")
    _sc = strict.check_project(_d)
    for _k in ("frm_design_prop_alignment", "frm_enum_value_range",
               "frm_boolean_value"):
        _c = _sc["checks"].get(_k, {"ok": 0, "total": 0})
        chk("strict_v35_" + _k + "_caught",
            _c["total"] >= 1 and _c["ok"] < _c["total"], str(_c))
    _c = _sc["checks"]["frm_enum_value_range"]
    chk("strict_v35_enum_vbx_shape_not_false",
        _c["ok"] == 1 and _c["total"] == 2, str(_c))
finally:
    shutil.rmtree(_tmp11, ignore_errors=True)


# v36-C: IDE 風險盤點 (原版值保留) + strict 修正/新欄位負例
_frm36 = ("VERSION 2.00\nBegin Form Progress\n"
    "   Begin Label Progress\n      TabIndex        =   1\n   End\n"
    "   Begin TextBox Text\n      Index           =   0\n"
    "      TabIndex        =   1\n   End\n"
    "   Begin Menu Option\n      Caption         =   \"&Options\"\n   End\n"
    "   Begin Label Name\n      TabIndex        =   2\n   End\n"
    "   Begin Label Dup\n      TabIndex        =   3\n   End\n"
    "   Begin Label Dup\n      TabIndex        =   4\n   End\nEnd\n")
_risks = dec._exp_ide_risks([("P.FRM", _frm36)])
_kinds = [r["kind"] for r in _risks]
for _k in ("tabindex_dup", "contextual_name", "reserved_name",
           "form_control_same_name", "dup_name_no_index"):
    chk("v36_ide_risk_" + _k, _k in _kinds, str(_risks))
chk("v36_ide_risk_contextual_x2",
    _kinds.count("contextual_name") == 2, str(_kinds))
_tmp12 = tempfile.mkdtemp()
try:
    _d = os.path.join(_tmp12, "v36"); os.makedirs(_d)
    open(os.path.join(_d, "TEST.MAK"), "wb").write(
        b'PROGRESS.FRM\r\nProjWinSize=1,2,3,4\r\nProjWinShow=2\r\n'
        b'IconForm="Progress"\r\nTitle="T"\r\nExeName="T.EXE"\r\n')
    open(os.path.join(_d, "PROGRESS.FRM"), "wb").write(
        b"VERSION 2.00\r\nBegin Form Progress\r\n"
        b"   LinkMode        =   9\r\n"
        b"   Begin Label Progress\r\n"
        b"      BorderStyle     =   3\r\n"
        b"      TabIndex        =   0\r\n   End\r\n"
        b"   Begin TextBox Text\r\n"
        b"      Index           =   0\r\n"
        b"      TabIndex        =   1\r\n   End\r\n"
        b"   Begin Menu Option\r\n"
        b'      Caption         =   "&Options"\r\n   End\r\n'
        b"   Begin CheckBox Check1\r\n"
        b"      TabIndex        =   2\r\n"
        b"      Value           =   5\r\n   End\r\n"
        b"   Begin SSCheck SSCheck1\r\n"
        b"      TabIndex        =   3\r\n"
        b"      Value           =   255\r\n   End\r\n"
        b"   Begin Timer Timer1\r\n"
        b"      Interval        =   -1\r\n   End\r\nEnd\r\n")
    _sc = strict.check_project(_d)
    def _chk36(k):
        return _sc["checks"].get(k, {"ok": 0, "total": 0})
    # Text/Option 原版證據: 不再 reserved 失敗; 表單/Label 同名
    # 不誤計 dup_name_has_index
    chk("strict_v36_reserved_text_option_ok",
        _chk36("begin_name_not_reserved")["ok"]
        == _chk36("begin_name_not_reserved")["total"],
        str(_sc["errors"]))
    chk("strict_v36_dup_root_name_ok",
        _chk36("dup_name_has_index")["ok"]
        == _chk36("dup_name_has_index")["total"],
        str(_sc["errors"]))
    for _k in ("frm_borderstyle_range", "frm_linkmode_range",
               "frm_value_range", "frm_nonnegative_prop"):
        _c = _chk36(_k)
        chk("strict_v36_" + _k + "_caught",
            _c["total"] >= 1 and _c["ok"] < _c["total"], str(_c))
    # SSCheck Value=255 (VBX) 不誤抓: value_range 只計 CheckBox 1 項
    chk("strict_v36_value_vbx_not_false",
        _chk36("frm_value_range") == {"ok": 0, "total": 1},
        str(_chk36("frm_value_range")))
finally:
    shutil.rmtree(_tmp12, ignore_errors=True)


# 13) v37-C: IDE 風險新種類 + strict 新檢查負例
_frm37 = ("VERSION 2.00\nBegin Form Form1\n"
    "   Begin TextBox Text1\n      Index           =   0\n"
    "      TabIndex        =   -1\n   End\n"
    "   Begin TextBox Text1\n      Index           =   0\n"
    "      TabIndex        =   1\n   End\n"
    "   Begin Label 9Bad\n      TabIndex        =   2\n   End\n"
    "End\nSub Foo()\nEnd Sub\nSub Foo()\nEnd Sub\n"
    + "'" + "x" * 1100 + "\n")
_kinds37 = [r["kind"] for r in dec._exp_ide_risks([("F.FRM", _frm37)])]
for _k in ("tabindex_negative", "index_dup", "invalid_name",
           "duplicate_proc", "long_line"):
    chk("ide_risk_v37_" + _k, _k in _kinds37, str(_kinds37))
chk("ide_risk_v37_no_gap_kind",
    "tabindex_gap" not in _kinds37, str(_kinds37))
_tmp13 = tempfile.mkdtemp()
try:
    _d = os.path.join(_tmp13, "v37"); os.makedirs(_d)
    open(os.path.join(_d, "TEST.MAK"), "wb").write(
        b'FORM1.FRM\r\nProjWinSize=1,2,3,4\r\nProjWinShow=2\r\n'
        b'IconForm="Form1"\r\nTitle="T"\r\nExeName="T.EXE"\r\n')
    open(os.path.join(_d, "FORM1.FRM"), "wb").write(
        b"VERSION 2.00\r\nBegin Form Form1\r\n"
        b"   Begin TextBox Text1\r\n"
        b"      Index           =   0\r\n"
        b"      TabIndex        =   -1\r\n"
        b"      MaxLength       =   70000\r\n   End\r\n"
        b"   Begin TextBox Text1\r\n"
        b"      Index           =   0\r\n"
        b"      TabIndex        =   1\r\n   End\r\n"
        b"   Begin Timer Timer1\r\n"
        b"      Interval        =   70000\r\n   End\r\nEnd\r\n")
    _sc = strict.check_project(_d)
    def _chk37(k):
        return _sc["checks"].get(k, {"ok": 0, "total": 0})
    for _k in ("frm_tabindex_nonneg", "frm_index_unique",
               "frm_interval_max", "frm_maxlength_max"):
        _c = _chk37(_k)
        chk("strict_v37_" + _k + "_caught",
            _c["total"] >= 1 and _c["ok"] < _c["total"], str(_c))
    chk("strict_v37_index_nonneg_ok",
        _chk37("frm_index_nonneg") == {"ok": 2, "total": 2},
        str(_chk37("frm_index_nonneg")))
    chk("strict_v37_line_length_ok",
        _chk37("frm_line_length") == {"ok": 1, "total": 1},
        str(_chk37("frm_line_length")))
    chk("strict_v37_control_name_count_ok",
        _chk37("frm_control_name_count") == {"ok": 1, "total": 1},
        str(_chk37("frm_control_name_count")))
finally:
    shutil.rmtree(_tmp13, ignore_errors=True)



# 14) v38-C: IDE 風險新種類 + strict 新檢查負例 + 轉介擴項
_frm38 = ("VERSION 2.00\nBegin Form Form1\n"
    "   Begin HScrollBar H1\n      Min             =   10\n"
    "      Max             =   20\n      Value           =   99\n"
    "      TabIndex        =   0\n   End\n"
    "   Begin HScrollBar H2\n      Min             =   25\n"
    "      Max             =   8\n      Value           =   25\n"
    "      TabIndex        =   1\n   End\n"
    "   Begin TextBox Text1\n      PasswordChar    =   1\n"
    "      TabIndex        =   2\n   End\n"
    "   Begin Label FlashLabels\n      Index           =   0\n"
    "      TabIndex        =   3\n   End\n"
    "End\nSub FlashLabels(Index)\nEnd Sub\n")
_k38 = [r["kind"] for r in
        dec._exp_ide_risks([("F.FRM", _frm38)], ["Form1", "Text1"])]
for _k in ("scrollbar_value_out_of_range", "passwordchar_unquoted",
           "proc_control_same_name", "form_module_same_name",
           "control_module_same_name"):
    chk("ide_risk_v38_" + _k, _k in _k38, str(_k38))
chk("ide_risk_v38_inverted_scrollbar_not_risk",
    _k38.count("scrollbar_value_out_of_range") == 1, str(_k38))
_tmp14 = tempfile.mkdtemp()
try:
    _d = os.path.join(_tmp14, "v38"); os.makedirs(_d)
    open(os.path.join(_d, "TEST.MAK"), "wb").write(
        b'FORM1.FRM\r\nMODULE1.BAS\r\nProjWinSize=1,2,3,4\r\n'
        b'ProjWinShow=2\r\nIconForm="Form1"\r\nTitle="T"\r\n'
        b'ExeName="T.EXE"\r\n')
    open(os.path.join(_d, "FORM1.FRM"), "wb").write(
        b"VERSION 2.00\r\nBegin Form Form1\r\n"
        b"   Begin HScrollBar H1\r\n"
        b"      Min             =   10\r\n"
        b"      Max             =   20\r\n"
        b"      Value           =   40000\r\n"
        b"      SmallChange     =   0\r\n"
        b"      TabIndex        =   40000\r\n   End\r\n"
        b"   Begin Label Module1\r\n"
        b"      BeginProperty Font \r\n"
        b"         Charset         =   999\r\n"
        b"      EndProperty\r\n"
        b"      Index           =   40000\r\n"
        b"      TabIndex        =   1\r\n   End\r\n"
        b"   Begin PictureBox P1\r\n"
        b"      DrawWidth       =   0\r\n"
        b"      TabIndex        =   2\r\n   End\r\n"
        b"   Begin Shape S1\r\n"
        b"      BorderWidth     =   0\r\n"
        b"      TabIndex        =   3\r\n   End\r\nEnd\r\n")
    open(os.path.join(_d, "MODULE1.BAS"), "wb").write(
        b"Sub Main()\r\nEnd Sub\r\n")
    _sc = strict.check_project(_d)
    def _chk38(k):
        return _sc["checks"].get(k, {"ok": 0, "total": 0})
    for _k in ("frm_scrollbar_value_in_range",
               "frm_scrollbar_minmax_int16",
               "frm_scrollbar_change_range", "font_charset_range",
               "frm_tabindex_max", "frm_index_max",
               "frm_drawwidth_range", "frm_borderwidth_range",
               "proj_control_module_name_unique"):
        _c = _chk38(_k)
        chk("strict_v38_" + _k + "_caught",
            _c["total"] >= 1 and _c["ok"] < _c["total"], str(_c))
    chk("strict_v38_form_module_unique_ok",
        _chk38("proj_form_module_name_unique") == {"ok": 1, "total": 1},
        str(_chk38("proj_form_module_name_unique")))
finally:
    shutil.rmtree(_tmp14, ignore_errors=True)
# 轉介擴項: 文字 .bas / .ctl / FRM 長 Object 段
_scan = dec.scan_format_bytes(
    b'Attribute VB_Name = "Module1"\r\nSub Main()\r\nEnd Sub\r\n',
    "Module1.bas")
chk("v38_text_bas_referral",
    _scan["format"] == "text-bas"
    and _scan.get("referral_kind") == "vb456"
    and _scan.get("referral_url") == dec.VB6_DECOMPILER_REPO,
    str(_scan))
_scan = dec.scan_format_bytes(
    b"VERSION 5.00\r\nBegin VB.UserControl MyCtl\r\nEnd\r\n",
    "MyCtl.ctl")
chk("v38_ctl_referral", _scan.get("referral_kind") == "vb56",
    str(_scan))
_scan = dec.scan_format_bytes(
    b"VERSION 5.00\r\n" + b'Object = "{X}#1.0#0"; "Y.OCX"\r\n' * 300
    + b"Begin VB.Form Form1\r\nEnd\r\n", "Form1.frm")
chk("v38_frm_long_object_referral",
    _scan.get("referral_kind") == "vb56", str(_scan))
chk("v38_detect_vb40016",
    dec.detect_vb_version(["VB40016"]) == (None, "VB40016"),
    str(dec.detect_vb_version(["VB40016"])))


print(f"PASS {PASS} FAIL {FAIL}")
sys.exit(1 if FAIL else 0)
