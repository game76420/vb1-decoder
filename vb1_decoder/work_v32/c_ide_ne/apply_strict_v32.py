#!/usr/bin/env python3
"""v32-C strict 擴項套用（137->143 種）。依據 172 支匯出稽核
（audit2_v32.py）：縮排 3*depth 全數、字串型屬性引號/FRX、
數值型屬性整數、Font 旗標 -1/0、FontSize 正數、ShadowColor
hex、Scale 幾何數值。Caption=0 4 例由解碼器修正後消失。"""
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "strict_checker_v32.py"
t = open(p, encoding="utf-8").read()
t = t.replace('"""匯出專案嚴格結構檢查器（v31-C 版',
 '"""匯出專案嚴格結構檢查器（v32-C 版，143 種：v32 擴項縮排\n3*depth、字串型屬性引號、數值型屬性整數、Font 旗標/大小、\nShadowColor、Scale 幾何；依據 172 支稽核。IDE 實開未測。\n（v31-C 版', 1)

# Begin 縮排檢查
old = '''            m=re.match(r"Begin\\s+(\\S+)\\s+(\\S+)\\s*$",s)
            if m:
                cls,name=m.group(1),m.group(2)'''
new = '''            m=re.match(r"Begin\\s+(\\S+)\\s+(\\S+)\\s*$",s)
            if m:
                cls,name=m.group(1),m.group(2)
                chk("frm_indent_depth",
                    len(ln)-len(ln.lstrip(" "))==3*depth,
                    f"{fname} Begin indent depth={depth}")'''
assert t.count(old)==1; t=t.replace(old,new)

# 屬性縮排 + 新屬性型別檢查（插在 geom 檢查後）
old2 = '''                if prop in ("BackColor","ForeColor","FillColor",
                            "BorderColor"):'''
new2 = '''                chk("frm_indent_depth",
                    len(ln)-len(ln.lstrip(" "))==3*len(stack),
                    f"{fname} prop indent {prop}")
                if prop in ("Caption","Text","Tag","LinkTopic",
                            "FontName"):
                    chk("string_prop_quoted",
                        bool(re.match(r'^"(?:[^"]|"")*"\\s*(\\'.*)?$',
                                      val))
                        or ".frx" in val.lower(),
                        f"{fname} {prop}={val[:40]}")
                if prop in ("Interval","MaxLength","HelpContextID",
                            "BackStyle","X1","X2","Y1","Y2","Min",
                            "Max","Value","SmallChange",
                            "LargeChange"):
                    chk("numeric_prop_integer",
                        bool(re.fullmatch(r"-?\\d+",_v0)),
                        f"{fname} {prop}={_v0[:30]}")
                if prop in ("FontBold","FontItalic","FontStrikethru",
                            "FontUnderline"):
                    chk("font_flag_boolean",_v0 in ("-1","0"),
                        f"{fname} {prop}={_v0[:20]}")
                if prop=="FontSize":
                    chk("font_size_numeric",
                        bool(re.fullmatch(r"\\d+(\\.\\d+)?",_v0))
                        and float(_v0)>0,
                        f"{fname} FontSize={_v0[:20]}")
                if prop in ("ScaleLeft","ScaleTop","ScaleWidth",
                            "ScaleHeight"):
                    chk("scale_geom_numeric",
                        bool(re.fullmatch(r"-?\\d+(\\.\\d+)?",_v0)),
                        f"{fname} {prop}={_v0[:30]}")
                if prop in ("BackColor","ForeColor","FillColor",
                            "BorderColor","ShadowColor"):'''
assert t.count(old2)==1; t=t.replace(old2,new2)
open(p,"w",encoding="utf-8").write(t)
print("applied strict v32 to",p)
