#!/usr/bin/env python3
"""v39-D 單元測試: 模組合併 / Single caller marker / 孤兒形狀 / WinLite。
合成資料, 不執行樣本。"""
import importlib.util, os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("dec", os.path.join(HERE, "vb1_decoder.py"))
D = importlib.util.module_from_spec(s); s.loader.exec_module(D)
PASS = FAIL = 0
def chk(name, cond):
    global PASS, FAIL
    if cond:
        PASS += 1; print("PASS", name)
    else:
        FAIL += 1; print("FAIL", name)

# 模組合併: 生成名碰撞改名 + 引用 remap + init 串接 + Declare 去重
m1 = dict(name="Main", segment=7, rcdata_id=6, is_form=True,
          pseudo_basic={"(init)": ["Dim x"], "Main_Proc0": ["Sub Main_Proc0()",
                        "Call Main_Proc1", "End Sub"],
                        "Form_Load": ["Private Sub Form_Load()", "End Sub"]},
          declares=[dict(name="A", dll="K", signature="Declare A")])
m2 = dict(name="Main", segment=8, rcdata_id=6, is_form=True,
          pseudo_basic={"(init)": ["Dim y"], "Main_Proc0": ["Sub Main_Proc0()",
                        "Call Main_Proc0", "End Sub"],
                        "Timer1_Timer": ["Private Sub Timer1_Timer()", "End Sub"]},
          declares=[dict(name="A", dll="K", signature="Declare A"),
                    dict(name="B", dll="K", signature="Declare B")])
mg = D._exp_merge_modules([m1, m2])
chk("merge keys", set(mg["pseudo_basic"]) ==
    {"(init)", "Main_Proc0", "Main_Proc0_seg8", "Form_Load", "Timer1_Timer"})
chk("merge rename ref", "Sub Main_Proc0_seg8()" in mg["pseudo_basic"]["Main_Proc0_seg8"][0]
    and "Call Main_Proc0_seg8" in mg["pseudo_basic"]["Main_Proc0_seg8"][1])
chk("merge first untouched", mg["pseudo_basic"]["Main_Proc0"][1] == "Call Main_Proc1")
chk("merge init concat", mg["pseudo_basic"]["(init)"] == ["Dim x", "Dim y"])
chk("merge declares dedupe", len(mg["declares"]) == 2)
chk("merge segments", mg["merged_segments"] == [7, 8])
chk("merge single identity", D._exp_merge_modules([m1]) is m1)

# Single caller marker
def insns_single():
    return [
        {"mnemonic": "LOAD_LOCAL_SINGLE", "operands": [100]},
        {"mnemonic": "BOS", "operands": []},
        {"mnemonic": "LOAD_LOCAL_ADDR_C", "operands": [100]},
        {"mnemonic": "CALL_PROC", "operands": [1, 999]},
    ]
chk("single marker", D._vb32_caller_markers(insns_single(), 3) == [("Single", False)])
def insns_int():
    return [
        {"mnemonic": "LOAD_LOCAL_INT", "operands": [100]},
        {"mnemonic": "BOS", "operands": []},
        {"mnemonic": "LOAD_LOCAL_ADDR_C", "operands": [100]},
        {"mnemonic": "CALL_PROC", "operands": [1, 999]},
    ]
chk("int local ambiguous", D._vb32_caller_markers(insns_int(), 3) == [(None, None)])
def insns_mixed():
    return [
        {"mnemonic": "LOAD_LOCAL_SINGLE", "operands": [100]},
        {"mnemonic": "LOAD_LOCAL_VARIANT_C", "operands": [100]},
        {"mnemonic": "BOS", "operands": []},
        {"mnemonic": "LOAD_LOCAL_ADDR_C", "operands": [100]},
        {"mnemonic": "CALL_PROC", "operands": [1, 999]},
    ]
chk("mixed conflict ambiguous", D._vb32_caller_markers(insns_mixed(), 4) == [(None, None)])

# WinLite blocker 含 v39 否證
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
data = open(os.path.join(ROOT, "work_v31/c_ide_ne/samples/WINLITE.EXE"), "rb").read()
lay = D.winlite_layout(data)
chk("winlite layout", lay is not None and lay["name"] == "WinLite")
chk("winlite blocker v39", any("v39-D" in b for b in lay["blockers"]))

print(f"{PASS} PASS / {FAIL} FAIL")
sys.exit(1 if FAIL else 0)
