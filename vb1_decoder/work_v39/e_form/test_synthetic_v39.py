#!/usr/bin/env python3
# v39E synthetic: menu prop11/12, ff 假選單維持未解, GRAPH36 誤型撤銷
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"pkg_after"))
import vb1_gui as g
fails=[]
def chk(name,cond):
    print(("PASS " if cond else "FAIL ")+name)
    if not cond: fails.append(name)
m=g._fp_parse_menu_stream(b"\x13\xff\x03\x06&Paste\x0c\x1e\x0c\x00\x00\xff\x01\xc1\x00")
chk("menu help_context_id",m["help_context_id"]==3102 and m["event"] and not m["unknown_tail"])
m=g._fp_parse_menu_stream(bytes.fromhex("130bffff00"))
chk("menu window_list",m["window_list"] is True and not m["unknown_tail"])
m=g._fp_parse_menu_stream(bytes.fromhex("13ffff01310c"))
chk("menu ff bogus stays unknown",m["unknown_tail"]=="ffff01310c" and m["caption"] is None)
chk("GRAPH36 not color map",g._FP_COLOR_MAP["back_color"][0].get("VBX:GRAPH") is None)
chk("GRAPH36 grammar u8",g._FP_PROP_TYPES.get(("VBX:GRAPH",36))=="u8")
chk("ImageMan back2",g._FP_COLOR_MAP["back_color"][0].get("VBX:ImageMan")==2)
chk("vsInForm bar/cap",g._FP_COLOR_MAP["back_color"][0].get("VBX:vsInForm")==38 and g._FP_COLOR_MAP["fore_color"][0].get("VBX:vsInForm")==43)
chk("MhTool fill41",g._FP_COLOR_MAP["fill_color"][0].get("VBX:MhTool")==41)
print("FAILURES",fails)
sys.exit(1 if fails else 0)
