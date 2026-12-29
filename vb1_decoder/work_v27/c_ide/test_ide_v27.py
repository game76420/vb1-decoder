#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v27-C IDE 格式修正單元 + 負例測試。
證明：Shortcut 代碼表/token、BAS 首行、VBP 欄位、FRX $ 前綴、
strict v27 會抓舊偏差（數值 Shortcut、註解在 Attribute 前、
缺 VBP 欄位、缺 $、錯誤 CLSID、孤兒 FRX、同名無 Index）。
樣本只靜態分析；合成專案寫入暫存目錄。IDE 實開未測。"""
import importlib.util, os, shutil, struct, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import strict_checker_v27 as strict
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

tmp = tempfile.mkdtemp(prefix="ide_v27_")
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

print(f"PASS {PASS} FAIL {FAIL}")
sys.exit(1 if FAIL else 0)
