#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v26 C 共用段 AST 對照：decoder/GUI _fp_* 函數與 _FP_* 常數
原始碼段是否同步（已知既有差異函數另列）。"""
import ast, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
def segments(path):
    src = open(path, encoding="utf-8").read()
    tree = ast.parse(src)
    out = {}
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and \
                node.name.startswith("_fp_"):
            out[node.name] = ast.get_source_segment(src, node)
        elif isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name) and \
                        t.id.startswith("_FP_"):
                    out[t.id] = ast.get_source_segment(src, node)
    return out
pkg = sys.argv[1] if len(sys.argv) > 1 else "pkg_after"
d = segments(os.path.join(HERE, pkg, "vb1_decoder.py"))
g = segments(os.path.join(HERE, pkg, "vb1_gui.py"))
common = sorted(set(d) & set(g))
diff = [k for k in common if d[k] != g[k]]
print(f"common {len(common)} diff {len(diff)}: {diff}")
print("decoder only", sorted(set(d) - set(g)))
print("gui only", sorted(set(g) - set(d)))
for k in ("_FP_VBX_EXTRA_MAP", "_FP_FIXED_CHROME",
          "_fp_appearance", "_fp_zorder_evidence",
          "_fp_parse_control_stream"):
    print(k, "sync" if d.get(k) == g.get(k) else "DIFF/missing")
