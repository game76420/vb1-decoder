#!/usr/bin/env python3
"""Vegas StatusBar 串流:MODEL(STATUS.DLL 19槽)+候選型別整鏈走完驗證。只靜態分析。"""
import importlib.util, os
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
s=importlib.util.spec_from_file_location("dec",os.path.join(HERE,"vb1_decoder.py")); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
# MODEL: 0 Name/1 Index/2 common-4 BackColor/3-6 common-6..-9 Left..Height/7 Visible/
# 8 common-21 Parent/9 common-26 Tag/10 Caption/11 FontName/12-16 FontBold..FontSize/
# 17 common-24 未解/18 Drawing Mode
add={("VBX:StatusBar",1):"u16",("VBX:StatusBar",2):"color",("VBX:StatusBar",3):"geom8",
 ("VBX:StatusBar",9):"str",("VBX:StatusBar",10):"str",("VBX:StatusBar",11):"font",
 ("VBX:StatusBar",17):"u8",("VBX:StatusBar",18):"u8"}
D._FP_PROP_TYPES.update(add)
cap=[]; orig=D._fp_appearance
def wrap(stream,cls):
    r=orig(stream,cls); cap.append((cls,r.get("parse_ok"),r.get("parse_error"),r.get("props"),stream.hex() if isinstance(stream,(bytes,bytearray)) else stream)); return r
D._fp_appearance=wrap
r=D.analyze(os.path.join(ROOT,"work_v25/e_blind/samples/G630_VEGAS/extracted/VEGAS.EXE"),
            os.path.join(ROOT,"work_v3/orig/vbrun100.dll"))
bad=[c for c in cap if not c[1]]
print("streams",len(cap),"ok",len(cap)-len(bad),"bad",len(bad))
for cls,ok,err,props,stream in bad: print("BAD",cls,err,props,stream)
sb=[c for c in cap if c[0]=="VBX:StatusBar"]
print("StatusBar",len(sb),"ok",sum(c[1] for c in sb))
for cls,ok,err,props,stream in sb: print(ok,err,props,stream)
print("totals forms/ctrl",r["totals"].get("forms"),r["totals"].get("controls_total"))
