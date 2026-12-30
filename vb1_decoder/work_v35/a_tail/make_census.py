src=open("backup_v34_decoder.py",encoding="utf-8").read()
# VB23 hook after _delta_reasons computed
anchor="""        _delta_reasons = [k for k, v in reasons.items()
                          if v > _before_reasons.get(k, 0)]"""
assert src.count(anchor)==1
src=src.replace(anchor,anchor+"""
        if _delta_reasons:
            _CENSUS.append({"proc":proc_name,"ver":version,"seg":seg_idx,
              "reasons":list(_delta_reasons),"parts":list(parts),
              "notes":list(stmt_notes),"prev_depth":prev_depth,
              "stack_after":list(stack),"rendered":bool(rendered_parts),
              "insns":[(i["off"],hex(i["token"]),i["mnemonic"],list(i["operands"]),bool(i.get("family"))) for i in stmt]})""")
anchor2="def _vb23_pseudo_proc("
assert src.count(anchor2)==1
src=src.replace(anchor2,"_CENSUS=[]\n_CENSUS_VB1=[]\n"+anchor2)
# VB1 hook: after _flags line in pseudo vb1 (unique context)
anchor3="""        _flags = classify_vb1_strict(text)
        if restored:"""
assert src.count(anchor3)==1
src=src.replace(anchor3,"""        _flags = classify_vb1_strict(text)
        if not restored and "comment_only" not in _flags:
            _CENSUS_VB1.append({"proc":proc.get("name"),"text":text,
              "flags":sorted(_flags)})
        if restored:""")
open("census_decoder.py","w",encoding="utf-8").write(src)
print("ok")
