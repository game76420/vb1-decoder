#!/usr/bin/env python3
"""由 backup_v35_decoder.py 產生 census_decoder.py（只加普查 hook）。"""
import os
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(HERE,"backup_v35_decoder.py"),encoding="utf-8").read()
anchor="""        _delta_reasons = [k for k, v in reasons.items()
                          if v > _before_reasons.get(k, 0)]"""
assert src.count(anchor)==1, src.count(anchor)
src=src.replace(anchor,anchor+"""
        if _delta_reasons:
            _CENSUS.append({"proc":proc_name,"ver":version,"seg":seg_idx,
              "reasons":list(_delta_reasons),"parts":list(parts),
              "notes":list(stmt_notes),"prev_depth":prev_depth,
              "stack_after":list(stack),"rendered":bool(rendered_parts),
              "insns":[(i["off"],hex(i["token"]),i["mnemonic"],list(i["operands"]),bool(i.get("family"))) for i in stmt]})""")
anchor2="def _vb23_pseudo_proc("
assert src.count(anchor2)==1
src=src.replace(anchor2,"_CENSUS=[]\n"+anchor2)
open(os.path.join(HERE,"census_decoder.py"),"w",encoding="utf-8").write(src)
print("ok")
