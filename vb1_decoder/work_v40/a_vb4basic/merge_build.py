#!/usr/bin/env python3
"""A+B 合併：stage_test(C/D/E/F/B) 為基底，套 A 語意表+結構化 render，
保留 B 簽名/參數名/call 身分/IID/call_stats。衝突裁決見 report.md。"""
import os, re
HERE=os.path.dirname(os.path.abspath(__file__))
stage=open(os.path.join(HERE,"..","stage_test","vb1_decoder.py")).read()
sem=open(os.path.join(HERE,"semantics_v40.py.txt")).read()
render_all=open(os.path.join(HERE,"render_v40.py.txt")).read()
# structure+try_select = render_all up to _vb4_render_proc
idx=render_all.index("def _vb4_render_proc")
structure=render_all[:idx]
render=render_all[idx:].rstrip()+"\n"

def rep(s,old,new,cnt=1):
    assert s.count(old)>=cnt,(old[:80],s.count(old))
    return s.replace(old,new,cnt)

# arg_bytes 對齊修正：vtable/method call 的 arg_bytes 含隱含 this
# 指標 4 bytes（mismatch 分布 want-got=+4 佔多數，Click handler
# want4/got0 等）；且 A 原版把對齊失敗計入 seg_bad 是 v39/B 口徑
# 外的新增嚴格條件，size model（填充/隱含指標）未定案前不應
# 否決 restored——mismatch 改為診斷計數另列，restored 回到
# BOS 嚴口徑（全 proven-oplen+語意證實+無 underflow/未解身分）。
render=rep(render,"""    def args_bytes(n):
        \"\"\"依 arg_bytes 精確消費 stack 頂端項目；不對齊明標。\"\"\"
        nonlocal assembly_mismatches
        if n == 0:
            return ""
        taken, total = [], 0
        while stack and total < n:
            expr, size = stack.pop()
            taken.append(expr)
            total += size
        if total != n:
            assembly_mismatches += 1
            mark_bad()
        return ", ".join(reversed(taken))""",
"""    def args_bytes(n, implicit=0):
        \"\"\"依 arg_bytes 消費 stack 頂端項目（implicit=隱含
        this 指標 bytes，不在表達式 stack 上）；不對齊只計
        assembly_mismatches 診斷，不否決 restored（size model
        填充規則未定案，明標）。\"\"\"
        nonlocal assembly_mismatches
        target = max(n - implicit, 0)
        if target == 0:
            return ""
        taken, total = [], 0
        while stack and total < target:
            expr, size = stack.pop()
            taken.append(expr)
            total += size
        if total != target:
            assembly_mismatches += 1
        return ", ".join(reversed(taken))""")
render=rep(render,"渲染無\n    underflow/arg_bytes 不對齊才計 restored",
           "渲染無 underflow/未解身分才計 restored\n    （arg_bytes 對齊另計診斷，見 args_bytes）")

# --- render modifications (B features into A render) ---
render=rep(render,"def _vb4_render_proc(name, proc, toks):",
           "def _vb4_render_proc(name, proc, toks, ctx=None):")
render=rep(render,'''    header = [f"' VB4 proc seg{proc['segment']} "
              f"stream {proc['start']:#x}..{proc['end']:#x} "
              f"desc {proc['desc']:#x}（程序名/簽名未解，"
              "local/global/member 為身分名非原名）",
              f"Sub {name}()  ' 簽名未解"]''',
'''    ctx = ctx or {}
    sig = proc.get("signature") or {}
    params = ctx.get("param_names") or [
        f"arg{i + 1}" for i in range(sig.get("argc", 0))]
    _ret = f" As {sig['return']}" if sig.get("return") else ""
    header = [f"' VB4 proc seg{proc['segment']} "
              f"stream {proc['start']:#x}..{proc['end']:#x} "
              f"desc {proc['desc']:#x}（{sig.get('grade', '簽名未解')}；"
              "local/global/member 為身分名非原名）",
              f"{sig.get('kind', 'Sub')} {name}"
              f"({', '.join(params)}){_ret}"]
    call_stats = ctx.setdefault("call_stats", {
        "call_far": 0, "call_far_import": 0, "call_far_wrapper": 0,
        "call_far_native": 0, "call_far_unresolved": 0,
        "method_calls": 0, "vtable_iid": 0})
    param_by_off = {10 + 4 * i: params[i].replace("ByRef ", "")
                    for i in range(len(params))}

    def lname(off):
        return param_by_off.get(off, _vb4_local_name(off))''')
# local names -> param-aware (all _vb4_local_name uses in A render are local offsets;
# lname definition itself keeps the original call)
render=render.replace("return param_by_off.get(off, _vb4_local_name(off))",
                      "return param_by_off.get(off, _VB4_LOCAL_NAME(off))")
render=render.replace("_vb4_local_name(","lname(")
render=render.replace("_VB4_LOCAL_NAME(","_vb4_local_name(")
# exit kind
render=rep(render,'line("Exit Sub  \' ExitProc")',
           'line(f"Exit {sig.get(\'kind\', \'Sub\')}  \' ExitProc")')
# call_vtable/call/call_this -> B identity + A stack sizes.
# 0x161e call_this 無結果 push（A handler 證據：di=0x1623 直接 add si,6）；
# 0x1670 B 證實 call_method；1675 call_vtable 有結果 push。
old_call='''        elif kind == "call_vtable":
            vt = ops[1] if len(ops) > 1 else 0
            line(f"Call {current_obj}.vtable_{vt:04x}"
                 f"({args_bytes(op0)})  ' arg_bytes={op0} 方法名未解")
            push(f"{current_obj}.vtable_{vt:04x}_result", 4)
        elif kind == "call":
            vt = ops[1] if len(ops) > 1 else 0
            line(f"Call {current_obj}.vtable_{vt:04x}"
                 f"({args_bytes(op0)})  ' arg_bytes={op0} 方法名未解")
            push(f"{current_obj}.vtable_{vt:04x}_result", 4)
        elif kind == "call_this":
            vt = ops[1] if len(ops) > 1 else 0
            line(f"Call this.vtable_{vt:04x}({args_bytes(op0)})"
                 f"  ' arg_bytes={op0} 方法名未解")'''
new_call='''        elif kind in ("call_vtable", "call_this"):
            vt = ops[1] if len(ops) > 1 else 0
            base = current_obj if kind == "call_vtable" else "this"
            iid = _vb4_iid_at(ctx, proc, t, ops)
            if iid:
                call_stats["vtable_iid"] += 1
            line(f"Call {base}.vtable_{vt:04x}({args_bytes(op0)})"
                 f"  ' arg_bytes={op0}"
                 + (f" IID={iid}" if iid else "")
                 + " 方法真名未解（IID+vtable 為身分）")
            if kind == "call_vtable":
                push(f"{base}.vtable_{vt:04x}_result", 4)
            # call_this(0x161e) handler 無結果 push（A 證據）
        elif kind in ("call", "call_method"):
            vt = ops[1] if len(ops) > 1 else 0
            call_stats["method_calls"] += 1
            line(f"Call {current_obj}.method_{vt:04x}"
                 f"({args_bytes(op0)})  ' arg_bytes={op0} "
                 "current-object method，方法真名未解")
            push(f"{current_obj}.method_{vt:04x}_result", 4)'''
render=rep(render,old_call,new_call)
# call_far identity (B) + A result sizes
old_far='''        elif kind == "call_far":
            args = args_all()
            line(f"Call runtime_far_{op0:04x}_"
                 f"{(ops[1] if len(ops) > 1 else 0):04x}({args})"
                 "  ' far ptr operand 載入 patch，函式身分未解")
            rsize = {0x158B: 0, 0x1595: 2, 0x15A3: 2,
                     0x15A8: 4}.get(token, 0)
            if rsize:
                push("runtime_far_result", rsize)'''
new_far='''        elif kind == "call_far":
            ident, grade = _vb4_call_far_identity(ctx, proc, t, ops)
            call_stats["call_far"] += 1
            call_stats["call_far_" + grade] += 1
            if grade == "unresolved":
                mark_bad()
            args = args_all()
            line(f"Call {ident}({args})  ' {label}，身分{grade}")
            rsize = {0x158B: 0, 0x1595: 2, 0x15A3: 2,
                     0x15A8: 4}.get(token, 0)
            if rsize:
                push(f"{ident}_result", rsize)'''
render=rep(render,old_far,new_far)
# 464f wording (B precise: current object via helper to local)
render=rep(render,'''            line(f"Set {lname(op0)} = "
                 f"runtime_obj({current_obj})  ' helper 身分未解")''',
'''            line(f"Set {lname(op0)} = {current_obj}"
                 "  ' 經 runtime helper 取得")''')
render=render.replace("args_bytes(op0)","args_bytes(op0, implicit=4)")
# completing kinds add B/A kinds
render=rep(render,'"release_string_multi", "variant_assign", "udt_copy",',
           '"release_string_multi", "variant_assign", "udt_copy",\n        "call_method", "store_obj_local_pop", "set_obj_nothing",\n        "obj_obtain_local", "runtime_call_local",')
render=rep(render,'lines = header + body + ["End Sub"]',
           'lines = header + body + [f"End {sig.get(\'kind\', \'Sub\')}"]')

# --- splice into stage ---
out=stage
# 1) semantics update after del _t that closes _VB4_SEMANTICS generic fill
anchor="del _t\n"
# find the del _t just before def _vb4_semantic
i=out.index("def _vb4_semantic")
j=out.rindex(anchor,0,i)
out=out[:j+len(anchor)]+"\n"+sem.strip()+"\n"+out[j+len(anchor):]
# 2) replace render proc (keep _vb4_iid_at/_vb4_call_far_identity before it)
i=out.index("def _vb4_render_proc")
j=out.index("\ndef _vb4_named_resources",i)
out=out[:i]+structure.rstrip()+"\n\n\n"+render.rstrip()+"\n"+out[j:]
# 3) agg keys (thunk + wrapper)
extra='''"sub_statements": 0, "sub_restored": 0,
           "assembly_mismatches": 0, "stack_residuals": 0,
           "structured_if": 0, "structured_else": 0,
           "structured_do": 0, "structured_for": 0,
           "structured_select": 0, "retained_goto": 0,
           "retained_if_goto": 0, "label_defs": 0'''
out=rep(out,'''    agg = {"tokens": 0, "proven_oplen": 0, "inferred_oplen": 0,
           "desyncs": 0, "statements": 0, "restored": 0,
           "semantic_proven": 0, "semantic_inferred": 0,
           "semantic_unknown": 0}''',
'''    agg = {"tokens": 0, "proven_oplen": 0, "inferred_oplen": 0,
           "desyncs": 0, "statements": 0, "restored": 0,
           "semantic_proven": 0, "semantic_inferred": 0,
           "semantic_unknown": 0, '''+extra+"}")
out=rep(out,'''    wrapper_agg = {"tokens": 0, "proven_oplen": 0, "desyncs": 0,
                   "semantic_proven": 0, "semantic_inferred": 0,
                   "semantic_unknown": 0, "statements": 0,
                   "restored": 0}''',
'''    wrapper_agg = {"tokens": 0, "proven_oplen": 0, "desyncs": 0,
                   "semantic_proven": 0, "semantic_inferred": 0,
                   "semantic_unknown": 0, "statements": 0,
                   "restored": 0, '''+extra+"}")
out=rep(out,'''            for k in ("semantic_proven", "semantic_inferred",
                      "semantic_unknown"):
                _agg[k] += sem[k]''',
'''            for k in ("semantic_proven", "semantic_inferred",
                      "semantic_unknown", "sub_statements",
                      "sub_restored", "assembly_mismatches",
                      "stack_residuals", "structured_if",
                      "structured_else", "structured_do",
                      "structured_for", "structured_select",
                      "retained_goto", "retained_if_goto",
                      "label_defs"):
                _agg[k] += sem.get(k, 0)''')
# 4) totals
out=rep(out,'''        "pseudo_statements": agg["statements"],
        "pseudo_restored": agg["restored"],''',
'''        "pseudo_statements": agg["statements"],
        "pseudo_restored": agg["restored"],
        "pseudo_sub_statements": agg["sub_statements"],
        "pseudo_sub_restored": agg["sub_restored"],
        "vb4_assembly_mismatches": agg["assembly_mismatches"],
        "vb4_stack_residuals": agg["stack_residuals"],
        "vb4_structured_if": agg["structured_if"],
        "vb4_structured_else": agg["structured_else"],
        "vb4_structured_do": agg["structured_do"],
        "vb4_structured_for": agg["structured_for"],
        "vb4_structured_select": agg["structured_select"],
        "vb4_retained_goto": agg["retained_goto"],
        "vb4_retained_if_goto": agg["retained_if_goto"],
        "vb4_label_defs": agg["label_defs"],
        "wrapper_pseudo_statements": wrapper_agg["statements"],
        "wrapper_pseudo_restored": wrapper_agg["restored"],
        "wrapper_pseudo_sub_statements":
            wrapper_agg["sub_statements"],
        "wrapper_pseudo_sub_restored": wrapper_agg["sub_restored"],
        "wrapper_structured_if": wrapper_agg["structured_if"],
        "wrapper_structured_else": wrapper_agg["structured_else"],
        "wrapper_structured_do": wrapper_agg["structured_do"],
        "wrapper_structured_for": wrapper_agg["structured_for"],
        "wrapper_structured_select":
            wrapper_agg["structured_select"],
        "wrapper_retained_goto": wrapper_agg["retained_goto"],
        "wrapper_retained_if_goto":
            wrapper_agg["retained_if_goto"],''')
out=rep(out,'''            "statement_basis": "BOS 0x0f92 切分；restored 需段內 "
                               "token 全 proven-oplen 且語意證實",''',
'''            "statement_basis": "BOS 0x0f92 切分（嚴口徑）；"
                               "restored 需段內 token 全 "
                               "proven-oplen 且語意證實、渲染無 "
                               "underflow/未解身分（arg_bytes 對齊"
                               "另計 vb4_assembly_mismatches 診斷）；子敘述"
                               "口徑（stack 清空切分）另列 totals，"
                               "兩口徑並列不混算",''')
os.makedirs(os.path.join(HERE,"merged"),exist_ok=True)
open(os.path.join(HERE,"merged","vb1_decoder.py"),"w").write(out)
# gui: A gui unchanged from v39; stage gui already has B/C/D/E/F -> copy stage gui
open(os.path.join(HERE,"merged","vb1_gui.py"),"w").write(
    open(os.path.join(HERE,"..","stage_test","vb1_gui.py")).read())
print("merged lines",out.count("\n"))
