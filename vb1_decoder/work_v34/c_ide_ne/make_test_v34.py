#!/usr/bin/env python3
"""由 test_ide_v33.py 生成 test_ide_v34.py（strict v34 + v34 段）。"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(HERE, "..", "..", "work_v33", "c_ide_ne",
                      "test_ide_v33.py"), encoding="utf-8").read()
s = s.replace("strict_checker_v33", "strict_checker_v34")
s = s.replace('"gui_v33"', '"gui_v34"')
extra = '''
# --- v34-C 新增 ---
# 設計屬性字母序排序 helper
_sorted = dec._exp_sort_design_lines(
    ["TabIndex = 1", "Caption = \\"x\\"", "BeginProperty Font",
     "   Name = \\"Helv\\"", "EndProperty", "BackColor = &H0&"])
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
        'x = "a\\x85b"  \\' comment\\r\\ny = 1'))
chk("v34_string_unclosed_caught",
    not dec._exp_string_literals_closed('x = "abc\\r\\ny = 1'))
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
_buf[0x328:0x328 + 13] = b"MSVBVM50.DLL\\x00"
_scan = dec.scan_format_bytes(bytes(_buf), "synth.exe")
chk("v34_delay_import_referral",
    _scan["vb_version"] == 5 and _scan.get("referral")
    and any("delay-load" in e for e in _scan["evidence"]),
    str(_scan))
# 文字 FRM VERSION 5.00 / VBP 轉介
_scan = dec.scan_format_bytes(
    b'VERSION 5.00\\r\\nBegin VB.Form Form1\\r\\nEnd\\r\\n', "F.frm")
chk("v34_text_frm50_referral",
    _scan["vb_version"] is None and _scan.get("referral")
    and "未區分" in _scan["referral"], str(_scan))
_scan = dec.scan_format_bytes(
    b'VERSION 2.00\\r\\nBegin Form Form1\\r\\nEnd\\r\\n', "F.FRM")
chk("v34_text_frm20_no_referral",
    _scan.get("referral") is None and _scan["vb_version"] == 3,
    str(_scan))
_scan = dec.scan_format_bytes(
    b'Type=Exe\\r\\nForm=Form1.frm\\r\\nName="P"\\r\\n', "P.vbp")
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
        b'FORM1.FRM\\r\\nProjWinSize=100,373,248,215\\r\\n'
        b'ProjWinShow=2\\r\\nIconForm="Form1"\\r\\n'
        b'Title=TEST\\r\\nExeName="TEST.EXE"\\r\\n')
    open(os.path.join(_d, "FORM1.FRM"), "wb").write(
        b"VERSION 2.00\\r\\nBegin Form Form1\\r\\n"
        b"   TabIndex = 1\\r\\n"
        b'   Caption = "x"\\r\\n'
        b"   Begin CommandButton Command1\\r\\n"
        b"      Index = abc\\r\\n"
        b"      Icon = FORM1.FRX:0010\\r\\n"
        b"      Picture = FORM1.FRX:0000\\r\\n"
        b"   End\\r\\nEnd\\r\\n"
        b'Private Sub Form_Load()\\r\\n   x = "unclosed\\r\\n'
        b"End Sub\\r\\n")
    open(os.path.join(_d, "FORM1.FRX"), "wb").write(b"\\x00" * 64)
    _sc = strict.check_project(_d)
    for _k in ("frm_design_props_alpha", "frm_index_integer",
               "code_string_literals_closed", "mak_meta_quoted",
               "frx_offset_monotonic"):
        _c = _sc["checks"].get(_k, {"ok": 0, "total": 0})
        chk("strict_v34_" + _k + "_caught",
            _c["total"] >= 1 and _c["ok"] < _c["total"], str(_c))
    _d2 = os.path.join(_tmp9, "v34vbp"); os.makedirs(_d2)
    open(os.path.join(_d2, "TEST.vbp"), "wb").write(
        b'Type=Exe\\r\\nForm=Form1.frm\\r\\n'
        b'CompilationType="0"\\r\\n')
    open(os.path.join(_d2, "Form1.frm"), "wb").write(
        b"VERSION 5.00\\r\\nBegin VB.Form Form1\\r\\n"
        b"   BeginProperty Font\\r\\n"
        b"      Size = 9.75\\r\\n"
        b'      Name = "Helv"\\r\\n'
        b"      Charset = 0\\r\\n      Weight = 400\\r\\n"
        b"      Underline = 0\\r\\n      Italic = 0\\r\\n"
        b"      Strikethrough = 0\\r\\n   EndProperty\\r\\n"
        b"End\\r\\n"
        b'Attribute VB_Name = "Form1"\\r\\n')
    _sc = strict.check_project(_d2)
    for _k in ("vbp_field_value_format", "frm_font_field_order"):
        _c = _sc["checks"].get(_k, {"ok": 0, "total": 0})
        chk("strict_v34_" + _k + "_caught",
            _c["total"] >= 1 and _c["ok"] < _c["total"], str(_c))
finally:
    shutil.rmtree(_tmp9, ignore_errors=True)

'''
marker = 'print(f"PASS {PASS} FAIL {FAIL}")'
assert s.count(marker) == 1
s = s.replace(marker, extra + marker)
open(os.path.join(HERE, "test_ide_v34.py"), "w",
     encoding="utf-8").write(s)
print("test_ide_v34.py written")
