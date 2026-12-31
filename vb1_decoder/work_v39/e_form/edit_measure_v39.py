import os
p="measure_v39.py"; s=open(p,encoding="utf-8").read()
def sub(old,new,n=1):
    global s
    assert s.count(old)==n,(s.count(old),old[:70]); s=s.replace(old,new)
sub('CONS_V38 = os.environ.get("MIRROR") == "v37conservative"',
    'CONS_V38 = os.environ.get("MIRROR") == "v37conservative"\n'
    '# v39E 保守口徑 MIRROR=v38conservative: 排除 v39 顏色對映\n'
    '# (ImageMan2/vsInForm Bar38+Cap43/MhTool Fill41)、無顏色/\n'
    '# 無邊框 MODEL 補列 (VBMsg/Awk/CSFORM/CSPict)、設計圖示\n'
    '# 幾何組裝連帶, 應重現 v38 88.99% pooled 71645/81147。\n'
    'CONS_V39 = os.environ.get("MIRROR") == "v38conservative"\n'
    'V39_COLOR_CLASSES = {"VBX:ImageMan", "VBX:vsInForm",\n'
    '                     "VBX:MhTool", "VBX:VBMsg",\n'
    '                     "VBX:VideoSoftAwk", "VBX:CSFORM",\n'
    '                     "VBX:CSPict"}\n'
    'V39_GEOM_ASSEMBLY = {"VBX:CSFORM", "VBX:CSPict"}')
sub('    "VBX:MHChart": ("back_color", "fore_color"),\n}',
    '    "VBX:MHChart": ("back_color", "fore_color"),\n'
    '    # v39E MODEL 顏色槽 (保守口徑排除)\n'
    '    "VBX:ImageMan": ("back_color",),\n'
    '    "VBX:vsInForm": ("back_color", "fore_color"),\n'
    '    "VBX:MhTool": ("back_color", "fill_color"),\n}')
# geom conservative
sub('    if conf == "證實":\n        return "proven", "anchored_grammar_proven"',
    '    if CONS_V39 and _gev.get("kind") == "design-icon":\n'
    '        return (("unresolved", "geometry_none_assembly_excluded")\n'
    '                if ctl.get("class_name") in V39_GEOM_ASSEMBLY\n'
    '                else ("inferred", "anchored_or_scan_inferred"))\n'
    '    if conf == "證實":\n        return "proven", "anchored_grammar_proven"')
# color conservative: insert before _rt inferred cev band branch
sub('                    elif _rt == "inferred" and not MIRROR_V25 and \\',
    '                    elif CONS_V39 and cls in V39_GEOM_ASSEMBLY:\n'
    '                        M["color_render"].add(\n'
    '                            "unresolved", "not_drawn")\n'
    '                    elif CONS_V39 and cls in V39_COLOR_CLASSES:\n'
    '                        M["color_render"].add(\n'
    '                            "inferred", "approx_hardcoded_palette")\n'
    '                    elif _rt == "inferred" and not MIRROR_V25 and \\')
# border conservative
sub('                    elif CONS_V38 and (_v38_grammar_ctl(ctl)',
    '                    elif CONS_V39 and cls in V39_GEOM_ASSEMBLY:\n'
    '                        M["border_render"].add(\n'
    '                            "unresolved", "not_drawn")\n'
    '                    elif CONS_V39 and cls in (\n'
    '                            "VBX:VBMsg", "VBX:VideoSoftAwk"):\n'
    '                        M["border_render"].add(\n'
    '                            "inferred",\n'
    '                            "approx_hardcoded_per_class")\n'
    '                    elif CONS_V38 and (_v38_grammar_ctl(ctl)')
open(p,"w",encoding="utf-8").write(s); print("measure edited")
