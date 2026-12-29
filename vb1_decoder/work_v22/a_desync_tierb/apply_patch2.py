# VB1 epilogue + MMControl/CommonDialog 變體 fallback（decoder+GUI 共用段一致）
wrapper = '''

# 第22輪A：廠商/版本變體型別（主表走不完時才試；變體鏈整段走完
# 才採並明標 props["VARIANT"]，主表成功者不受影響）。
# MMControl prop1：VB1 MissileMaster u8 鏈 vs 主表 u16；
# CommonDialog prop5/8：SoundStage str 鏈 vs 主表 u8。
_FP_PROP_VARIANTS = {
    "VBX:MMControl": [{1: "u8"}],
    "VBX:CommonDialog": [{5: "str", 8: "str"}],
}


def _fp_parse_props(stream, class_name, want_pos=False):
    res = _fp_parse_props_once(stream, class_name, want_pos)
    if res[1]:
        return res
    for override in _FP_PROP_VARIANTS.get(class_name or "", ()):
        alt = _fp_parse_props_once(stream, class_name, want_pos, override)
        if alt[1]:
            alt[0]["VARIANT"] = {str(k): v for k, v in override.items()}
            return alt
    return res
'''
for p in ("work_v22/a_desync_tierb/vb1_decoder_v22a.py",
          "work_v22/a_desync_tierb/vb1_gui_v22a.py"):
    s = open(p, encoding="utf-8").read()
    def rep(old, new, cnt=1):
        global s
        assert old in s, (p, old[:70])
        s = s.replace(old, new, cnt)
    rep("def _fp_parse_props(stream, class_name, want_pos=False):",
        "def _fp_parse_props_once(stream, class_name, want_pos=False,\n"
        "                         _type_override=None):")
    rep('        typ = _FP_PROP_TYPES.get((cls, pid))',
        '        typ = (_type_override or {}).get(pid) or \\\n'
        '            _FP_PROP_TYPES.get((cls, pid))')
    rep("    return _ret(True, None)\n", "    return _ret(True, None)\n" + wrapper)
    open(p, "w", encoding="utf-8").write(s)
    print(p, "fp variant ok")

p = "work_v22/a_desync_tierb/vb1_decoder_v22a.py"
s = open(p, encoding="utf-8").read()
old = '            return "Return/Exit", True'
assert s.count(old) == 2, s.count(old)
s = s.replace(old, '            return "\' 程序尾清理（epilogue，非 Return/Exit）", True')
open(p, "w", encoding="utf-8").write(s)
print("vb1 epilogue ok")
