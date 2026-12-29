src=open('vb1_decoder.py',encoding='utf-8').read()
def rep(o,n):
 global src; assert o in src,o[:70]; src=src.replace(o,n,1)
# pic types
rep('_fp_pt(["VBX:SSRibbon"], [18, 23], "i32")',
    '# 第二十四輪 B：SSRibbon PictureDn(18)/PictureDisabled(23) 與\n'
    '# Label3D PictureUp/Down(27/28) 為 pic 型別（i32 長度+payload；\n'
    '# 舊 i32 誤型使 SSRibbon 串流在 BMP payload 處走不完、EV 未解，\n'
    '# PictureDn=382 恰等 payload 長度；Label3D 值 0 為無圖哨兵）\n'
    '_fp_pt(["VBX:SSRibbon"], [18, 23], "pic")')
rep('_fp_pt(["VBX:Label3D"], [27, 28], "i32")',
    '_fp_pt(["VBX:Label3D"], [27, 28], "pic")')
# MODEL pic name before generic Picture
rep('''    if _FP_PROP_TYPES.get((cls, pid)) == "pic":
        return "Picture", None
    names = _EXP_VBX_PROP_NAMES.get(cls)''',
'''    names = _EXP_VBX_PROP_NAMES.get(cls)
    if names and isinstance(pid, int) and 0 <= pid < len(names) \\
            and names[pid] and _FP_PROP_TYPES.get((cls, pid)) == "pic":
        return names[pid], None  # MODEL 圖片真名優先（PictureUp 等）
    if _FP_PROP_TYPES.get((cls, pid)) == "pic":
        return "Picture", None''')
# stats resolved
rep('''        self.name_known = 0  # 名稱已解析（含 runtime-only/哨兵註解保留）''',
'''        self.name_known = 0  # 名稱已解析（含 runtime-only/哨兵註解保留）
        # 第二十四輪 B：逐類定案（非設計屬性/哨兵/結構旗標），
        # 分母 parsed_props 不變，與真名匯出率分開揭露
        self.resolved_props = 0
        self.resolved_by_kind = {}''')
rep('''        d["prop_name_known_ratio"] = (
            round(self.name_known / self.parsed_props, 4)
            if self.parsed_props else None)
        return d''',
'''        d["prop_name_known_ratio"] = (
            round(self.name_known / self.parsed_props, 4)
            if self.parsed_props else None)
        d["prop_resolved_ratio"] = (
            round((self.exported_named + self.resolved_props)
                  / self.parsed_props, 4) if self.parsed_props else None)
        return d''')
open('vb1_decoder.py','w',encoding='utf-8').write(src); print('ok')
