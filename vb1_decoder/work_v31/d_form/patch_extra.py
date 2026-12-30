import re
p='apply_patch_v31d.py'; s=open(p,encoding='utf-8').read()
extra = '''
    # J. 保守口徑標記: z 新子集回傳 2 / SSRibbon tail 新 pid 旗標
    src = rep(src,
        """                if _bs == 0 and _iconf.get("border_style") in (
                        "證實", "預設證實"):
                    return True""",
        """                if _bs == 0 and _iconf.get("border_style") in (
                        "證實", "預設證實"):
                    return 2  # v31D 新子集（保守口徑排除）""")
    src = rep(src,
        """                if (inter[0] >= _ig[0] + _pw
                        or inter[1] >= _ig[1] + _ph
                        or inter[0] + inter[2] <= _ig[0]
                        or inter[1] + inter[3] <= _ig[1]):
                    return True""",
        """                if (inter[0] >= _ig[0] + _pw
                        or inter[1] >= _ig[1] + _ph
                        or inter[0] + inter[2] <= _ig[0]
                        or inter[1] + inter[3] <= _ig[1]):
                    return 2""")
    src = rep(src,
        """                    and inter[1] >= _lg[1] + 255):
                return True""",
        """                    and inter[1] >= _lg[1] + 255):
                return 2""")
    src = rep(src,
        """        _z_proven = (_z_no_overlap or _z_ancestor or _z_notdrawn
                     or _z_nothing or _z_subset)""",
        """        _z_subset_v31 = bool(
            _z_subset and any(
                _fp_painted_subset_disjoint(ctl, _o, _inter) == 2
                for _o, _inter in zip(_ovl_others, _ovl_inters)
                if not (_pos_of[id(_o)] in _anc[pos]
                        or pos in _anc[_pos_of[id(_o)]]
                        or _fp_draws_nothing_proven(_o))))
        _z_proven = (_z_no_overlap or _z_ancestor or _z_notdrawn
                     or _z_nothing or _z_subset)""")
    src = rep(src,
        """                           else "overlap_painted_subset_"
                                "disjoint_z_irrelevant"
                           if _z_subset""",
        """                           else "overlap_painted_subset_"
                                "disjoint_v31_z_irrelevant"
                           if _z_subset_v31
                           else "overlap_painted_subset_"
                                "disjoint_z_irrelevant"
                           if _z_subset""")
    src = rep(src,
        """        autosize = props.get(0x14)
        if autosize is None:""",
        """        autosize = props.get(0x14)
        _autosize_v31d = bool(autosize is not None and any(
            _k in props for _k in (0x0E, 0x10)))
        if autosize is None:""")
    src = rep(src,
        """        return dict(kind="ssribbon", mode=mode, autosize=autosize,""",
        """        return dict(kind="ssribbon", mode=mode, autosize=autosize,
                    autosize_v31d=_autosize_v31d,""")
    return src
'''
# insert before final return src in patch_shared (the one before def patch_gui)
s = s.replace("\n    return src\n\ndef patch_gui", extra + "\ndef patch_gui", 1)
open(p,'w',encoding='utf-8').write(s)
print("ok")
