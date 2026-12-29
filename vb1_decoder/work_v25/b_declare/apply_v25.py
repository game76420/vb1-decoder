import pathlib
p = pathlib.Path(__file__).with_name('vb1_decoder.py')
s = p.read_text(encoding='utf-8')

def rep(old, new, count=1):
    global s
    assert old in s, old[:120]
    s = s.replace(old, new, count)

# ---- VBX type tables (v25 B) ----
rep('''_fp_pt(["VBX:VBMailslots"], [3], "u8")
''', '''_fp_pt(["VBX:VBMailslots"], [3], "u8")
# 第二十五輪 B：VBX EV 未解串流整鏈走完定案（38 支子集串流
# 逐類驗證，work_v25/b_declare/vbx_streams.json）。
# SSRibbon16=GroupAllowAllUp（MODEL 序號，值 0/255，4/4 走完）；
# SSPanel40/ctCHECK8（Visible 槽）單例整鏈走完、值域合理；
# HMeter12/13=PartsInControl/PartsComplete（MODEL，100/0）；
# MhState geom2+9..13、MDIChild13..16、StatusBar2/3/10/11/18
# （2=BackColor、3=geom、11=font、18 尾槽）皆整鏈走完；
# TxtWnd13 僅定寬度 u16（有號未解，EV 對映仍無 MODEL 不入表）。
_fp_pt(["VBX:SSRibbon"], [16], "u8")
_fp_pt(["VBX:SSPanel"], [40], "u8")
_fp_pt(["VBX:ctCHECK"], [8], "u8")
_fp_pt(["VBX:HMeter"], [12, 13], "u16")
_fp_pt(["VBX:MhState"], [2], "geom8")
_fp_pt(["VBX:MhState"], [9, 11], "u8")
_fp_pt(["VBX:MhState"], [10], "u16")
_fp_pt(["VBX:MhState"], [12], "bool")
_fp_pt(["VBX:MhState"], [13], "i32")
_fp_pt(["VBX:MDIChild"], [13], "i32")
_fp_pt(["VBX:MDIChild"], [14, 15, 16], "u8")
_fp_pt(["VBX:StatusBar"], [2], "color")
_fp_pt(["VBX:StatusBar"], [3], "geom8")
_fp_pt(["VBX:StatusBar"], [10, 18], "u8")
_fp_pt(["VBX:StatusBar"], [11], "font")
_fp_pt(["VBX:TxtWnd"], [13], "u16")
''')

rep('''    "VBX:Mh3dButn": [{k: "pic" for k in
                      (32, 33, 34, 35, 40, 41, 42, 50)}],
    "VBX:MhCommand": [{23: "pic", 24: "pic"}],
    "VBX:Grid": [{39: "pic", 41: "u8"}],
    "VBX:GRAPH": [{48: "pic"}],
    "VBX:MhTool": [{32: "pic", 33: "pic", 34: "pic"}],
}''', '''    # 第二十五輪 B 更正：Mh3dButn 32-39 為 i16 偏移
    # （PictureTop/Left/Right/Bottom、CaptionTop/Left/Right/
    # Bottom，值如 -135/-15/45/990 twips 偏移），非 pic；
    # 40/41/42/50 pic、43-46/48/49 顏色槽（MODEL 名）。
    # LabStats 9/10 整鏈走完（餘 1 例 prop0 尾段未解）。
    "VBX:Mh3dButn": [{**{k: "i16" for k in range(32, 40)},
                      40: "pic", 41: "pic", 42: "pic", 50: "pic",
                      43: "color", 44: "color", 45: "color",
                      46: "color", 48: "color", 49: "color"}],
    # MhCommand：3=BackColor、4=geom、20=u16、23/24=pic、
    # 25/28=bool，Zipit 2/2 整鏈走完。
    "VBX:MhCommand": [{3: "color", 4: "geom8", 20: "u16",
                       23: "pic", 24: "pic", 25: "bool",
                       28: "bool"}],
    # Grid：5/7=u8（Top/Height 槽以 u8 存非預設值變體）、
    # 48=u16（空白槽），子集 4 例由未解轉整鏈走完。
    "VBX:Grid": [{39: "pic", 41: "u8", 5: "u8", 7: "u8",
                  48: "u16"}],
    "VBX:GRAPH": [{48: "pic"}],
    "VBX:MhTool": [{32: "pic", 33: "pic", 34: "pic"}],
    # CGroupBox5=ForeColor（MODEL 序號，color 值如 0x00FF0000）；
    # 主表 u16 為另一變體，Register 3/3 以 color 整鏈走完。
    "VBX:CGroupBox": [{5: "color"}],
    # MhFileList：主表 27=geom8 為誤型（實為 u8 旗標列開頭）；
    # 全鏈型別由 Zipit 3/3 整鏈走完定案（39=檔名字串、
    # 46=i32、56/57=副檔名字串、72=欄名表字串、75=bool）。
    "VBX:MhFileList": [{27: "u8", 35: "bool", 42: "u8", 43: "u8",
                        44: "u8", 45: "u8", 47: "u16", 48: "bool",
                        51: "u8", 52: "u8", 53: "u8", 54: "u8",
                        55: "bool", 67: "u8", 68: "u8", 69: "u8",
                        70: "u8", 73: "u16", 74: "u8", 76: "u8",
                        2: "geom8", 11: "u16", 12: "u8", 14: "font",
                        21: "color", 33: "bool", 39: "str",
                        46: "i32", 49: "u8", 50: "u8", 56: "str",
                        57: "str", 65: "u8", 72: "str", 75: "bool"}],
}''')

# ---- Declare arg-type helpers, inserted before analyze_vb23 ----
helpers = '''
# --- 第二十五輪 B：VB2/VB3 Declare 逐引數型別（呼叫端證據）---
# 證據鏈（Spades27/FS/SWATM 逐位元組判讀 + 全語料呼叫點普查）：
# 呼叫序列 BOS、回傳槽 PUSH_0、引數依序 push、
# CALL_FRAME_PUSH/CALL_DESC [frame_bytes]、字串 fixup
# （VB3 ARRAY/FRAME_OP、VB2 ARRAY_BOUNDS，operand 為反向
# frame 佈局偏移：末引數起點 0、首引數起點 frame-width）、
# CALL_PROC。frame_bytes=引數寬度和；fixup 恰標字串實參起點；
# push 指令類別（int/long/string/addr/single/double/variant）
# 限制各引數寬度。寬度組唯一解才採；缺一引數（回傳槽落入
# popped 列，variant temp 機制未完全證實）試插所有位置，
# 寬度+字串位置仍唯一才採。fixup 證實實參為字串，不單獨
# 證實宣告型別 String（Any 傳字串亦有 fixup），故恆字串
# 位置計推定、字串/非字串混合位置判 Any。
_VB23_DECLARE_KIND_WIDTHS = {
    "int": {2}, "bool": {2}, "long": {4}, "string": {4},
    "addr": {4}, "single": {4}, "double": {8},
    # currency kind 有 DWORD 載入誤標（BitBlt 末引數等），
    # 寬度由 frame 定案：4=Long、8=Currency。
    "currency": {4, 8}, "variant": {2, 4, 8}, "far": {2, 4},
    "unknown": {2, 4, 8}, "callresult": {2, 4, 8}, "return": set(),
}


def _vb23_declare_kind_of_load(m):
    if "ADDR" in m:
        return "addr"
    if "STRING" in m or "FARREF" in m:
        return "string"
    if "DOUBLE" in m:
        return "double"
    if "SINGLE" in m:
        return "single"
    if "CURRENCY" in m:
        return "currency"
    if "VARIANT" in m:
        return "variant"
    if "DWORD" in m or "LONG" in m:
        return "long"
    if "INT" in m or "WORD" in m or "BYTE" in m:
        return "int"
    if "FAR" in m or "DESC" in m or "OBJECT" in m:
        return "far"
    return "unknown"


def _vb23_declare_track_proc(insns, declare_targets, direct_tokens,
                             indirect_token, imap, seg_idx):
    """單程序堆疊型別追蹤，回 Declare 呼叫點清單
    （desc/nargs/frame/fixups/popped kinds）。"""
    stack, calls = [], []
    frame, fixups = None, []
    after_bos, pending_temp = False, None

    def pop():
        return stack.pop() if stack else "unknown"

    for ins in insns:
        m = ins["mnemonic"] or ""
        ops, tok = ins["operands"], ins["token"]
        if m.startswith("BOS"):
            after_bos, frame, fixups = True, None, []
            continue
        if tok in direct_tokens or tok == indirect_token:
            nargs = ops[0] if ops else 0
            tgt = ops[1] if len(ops) > 1 else None
            desc = tgt if tok in direct_tokens else imap.get(
                (seg_idx, tgt))
            popped = ([pop() for _ in range(nargs)][::-1]
                      if nargs <= 32 else [])
            if desc in declare_targets:
                calls.append({"desc": desc, "nargs": nargs,
                              "frame": frame,
                              "fixups": list(fixups),
                              "popped": popped})
            frame, fixups, pending_temp = None, [], None
            stack.append("callresult")
            after_bos = False
            continue
        if m in ("CALL_FRAME_PUSH", "CALL_DESC"):
            frame = ops[0] if ops else None
            fixups = []
            continue
        if m in ("ARRAY/FRAME_OP", "ARRAY_BOUNDS"):
            if frame is not None:
                fixups.append(ops[0] if ops else None)
            continue
        if m == "LOAD_LOCAL_VARIANT_ADDR":
            continue
        if m in ("DECLARE_FARCALL", "DECLARE_ARG_FRAME"):
            if stack and stack[-1] != "return":
                stack[-1] = "string"
            continue
        if m == "RUNTIME_CALL_FRAME":
            if pending_temp is not None:
                stack.append("temp:" + pending_temp)
                pending_temp = None
            elif stack and stack[-1] in (
                    "string", "far", "variant", "unknown",
                    "callresult"):
                stack[-1] = "string"
            continue
        if m.startswith("STRING_OP") and m != "STRING_OP_B":
            if stack:
                stack[-1] = "string"
            continue
        if m == "STRING_OP_B":
            continue
        if "STORE" in m and "VARIANT" in m:
            pending_temp = pop()
            continue
        if after_bos and m in ("PUSH_0", "PUSH_0B", "PUSH_0C"):
            stack.append("return")
            after_bos = False
            continue
        after_bos = False
        if "INT_TO_LONG" in m or "TO_LONG" in m:
            if stack:
                stack[-1] = "long"
            continue
        if "TO_INT" in m or "SINGLE_TO_INT" in m:
            if stack:
                stack[-1] = "int"
            continue
        if "TO_SINGLE" in m:
            if stack:
                stack[-1] = "single"
            continue
        if "TO_DOUBLE" in m:
            if stack:
                stack[-1] = "double"
            continue
        if "COERCE_VARIANT_STRING" in m or "TO_STRING" in m:
            if stack:
                stack[-1] = "string"
            continue
        if m.startswith(("COERCE_", "TAG_", "TYPE_DESC",
                         "PUSH_TYPE", "EXPR_MARK", "MARK_", "NOP",
                         "BREAK_", "STMT_", "PROC_", "END_",
                         "LOCAL_CLEANUP", "ARG_FRAME",
                         "SINGLE_ARG_FRAME", "DOUBLE_ARG_FRAME",
                         "DECLARE_", "VARIANT_DISPATCH",
                         "PRECISION_", "DO_MARK", "ERR_",
                         "ON_ERROR", "RESUME", "CONTROL_REF",
                         "TYPE_")):
            continue
        if m.startswith("PUSH_STRING"):
            stack.append("string")
            continue
        if m.startswith("PUSH_LONG"):
            stack.append("long")
            continue
        if m.startswith("PUSH_SINGLE"):
            stack.append("single")
            continue
        if m.startswith("PUSH_DOUBLE"):
            stack.append("double")
            continue
        if m.startswith("PUSH_"):
            stack.append("int")
            continue
        if "GET_PROP" in m:
            pop()
            stack.append("variant")
            continue
        if m.startswith("LOAD"):
            stack.append(_vb23_declare_kind_of_load(m))
            continue
        if m.startswith("STORE_"):
            pop()
            continue
        if "SET_PROP" in m:
            pop(); pop()
            continue
        if re.search(r"(ADD|SUB|MUL|DIV|MOD|AND|OR|XOR|CMP|_EQ|"
                     r"_NE|_LT|_GT|_LE|_GE|CONCAT)", m) and \\
                not m.startswith(("IF_", "BRANCH", "SELECT")):
            b, a, k = pop(), pop(), "unknown"
            if "CONCAT" in m:
                k = "string"
            elif "CMP" in m or "_EQ" in m or "_NE" in m or \\
                    "_LT" in m or "_GT" in m:
                k = "int"
            elif "_LONG" in m:
                k = "long"
            elif "_SINGLE" in m:
                k = "single"
            elif "_DOUBLE" in m:
                k = "double"
            elif "_INT" in m:
                k = "int"
            elif "VARIANT_" in m:
                k = "variant"
            elif a == b:
                k = a
            stack.append(k)
            continue
        if m.startswith("IF_"):
            pop()
            continue
        if m == "LEN_FN":
            pop(); stack.append("long")
            continue
        if m == "VAL_FN":
            pop(); stack.append("double")
            continue
    return calls


def _vb23_declare_solve_widths(nargs, frame, fixups, kinds):
    if frame is None or nargs == 0:
        return [()] if nargs == 0 and frame in (0, None) else []
    if nargs > 16:
        return []
    opts_list = []
    for k in kinds:
        base = k or "unknown"
        is_temp = base.startswith("temp:")
        while base.startswith("temp:"):
            base = base[5:]
        opts = set(_VB23_DECLARE_KIND_WIDTHS.get(base, {2, 4, 8}))
        if is_temp and base in ("int", "long", "variant",
                                "unknown", "callresult"):
            opts = {2, 4}
        opts_list.append(sorted(opts))
    sols = []

    def rec(i, acc, widths):
        if len(sols) > 8:
            return
        if i == nargs:
            if acc != frame:
                return
            starts, a = {}, 0
            for j in range(nargs - 1, -1, -1):
                starts[j] = a
                a += widths[j]
            for j, k in enumerate(kinds):
                base = k or ""
                while base.startswith("temp:"):
                    base = base[5:]
                if base == "string" and starts[j] not in fixups:
                    return
            start_set = set(starts.values())
            for f in fixups:
                if f not in start_set:
                    return
                j = [x for x, st in starts.items() if st == f][0]
                if widths[j] != 4:
                    return
            sols.append(tuple(widths))
            return
        for w in opts_list[i]:
            if acc + w <= frame:
                rec(i + 1, acc + w, widths + [w])

    rec(0, 0, [])
    return sols


def _vb23_declare_solve_call(call):
    """回 (status, solved|None)；status=unique/multi/none。
    solved: kinds/widths/strpos（字串實參位置）。"""
    nargs, frame, fixups = (call["nargs"], call["frame"],
                            call["fixups"])
    popped = list(call["popped"])
    alignments = []
    if "return" in popped:
        rest = list(popped)
        rest.remove("return")
        if len(rest) == nargs - 1:
            alignments = [rest[:i] + [None] + rest[i:]
                          for i in range(nargs)]
        else:
            alignments = [popped]
    else:
        alignments = [popped]
    sols = set()
    for kinds in alignments:
        if len(kinds) != nargs:
            continue
        for w in _vb23_declare_solve_widths(nargs, frame, fixups,
                                            kinds):
            starts, acc = {}, 0
            for i in range(nargs - 1, -1, -1):
                starts[i] = acc
                acc += w[i]
            strpos = tuple(i for i in range(nargs)
                           if starts[i] in fixups)
            sols.add((tuple(kinds), w, strpos))
    ws = {(w, sp) for _k, w, sp in sols}
    if len(ws) != 1:
        return ("multi" if ws else "none"), None
    w, sp = next(iter(ws))
    kinds = [k for k, ww, ss in sols if (ww, ss) == (w, sp)][0]
    return "unique", {"kinds": list(kinds), "widths": list(w),
                       "strpos": list(sp), "frame": frame,
                       "fixups": list(fixups)}


def _vb23_declare_classify_args(nargs, solved_calls):
    """跨呼叫點聚合逐引數型別。回 (arg_types, stats)。
    grade: 證實/強推定/推定/未解；type=None 表未定案。"""
    out = []
    for i in range(nargs):
        widths = {c["widths"][i] for c in solved_calls}
        kinds = set()
        for c in solved_calls:
            k = c["kinds"][i] or "missing"
            while k.startswith("temp:"):
                k = k[5:]
            kinds.add(k)
        str_flags = {i in c["strpos"] for c in solved_calls}
        info = {"index": i + 1, "width": None, "type": None,
                "byval": None, "grade": "未解",
                "kinds": sorted(kinds),
                "string_actual": (True if str_flags == {True}
                                  else False if str_flags == {False}
                                  else "mixed"),
                "evidence": ""}
        if len(widths) != 1:
            info["evidence"] = (f"寬度跨呼叫點衝突 "
                                f"{sorted(widths)}，未解")
            out.append(info)
            continue
        w = widths.pop()
        info["width"] = w
        if w == 2:
            # 2B 值傳遞；Integer/Boolean 同寬，push 類別
            # 不能排除 Boolean，計強推定不計證實。
            info.update(type="Integer", byval=True, grade="強推定",
                        evidence="frame 寬度2+值 push"
                                 "（Boolean 同寬未排除）")
        elif w == 4 and str_flags == {True}:
            info.update(type="String", byval=True, grade="推定",
                        evidence="恆字串實參+fixup"
                                 "（Any 傳字串未排除）")
        elif w == 4 and str_flags == {True, False}:
            info.update(type="Any", byval=False, grade="強推定",
                        evidence="同位置字串/非字串實參混合"
                                 "（fixup 有無並存）")
        elif w == 4 and kinds == {"addr"}:
            info.update(type="Any", byval=False, grade="推定",
                        evidence="恆位址 push，ByRef 證實；"
                                 "UDT/Any 型別名未解")
        elif w == 4 and "addr" in kinds:
            info.update(type="Any", byval=False, grade="推定",
                        evidence="位址/值實參混合，ByRef Any 推定；"
                                 "型別名未解")
        elif w == 4 and kinds == {"single"}:
            info.update(type="Single", byval=True, grade="證實",
                        evidence="Single push+frame 寬度4")
        elif w == 4 and kinds <= {"long", "missing"} and \\
                "long" in kinds:
            info.update(type="Long", byval=True, grade="證實",
                        evidence="Long push+frame 寬度4")
        elif w == 4:
            info.update(type="Long", byval=True, grade="推定",
                        evidence="frame 寬度4 非字串/位址"
                                 "（Single 未完全排除）")
        elif w == 8 and kinds == {"double"}:
            info.update(type="Double", byval=True, grade="證實",
                        evidence="Double push+frame 寬度8")
        elif w == 8 and kinds == {"currency"}:
            info.update(type="Currency", byval=True, grade="證實",
                        evidence="Currency push+frame 寬度8")
        elif w == 8:
            info["evidence"] = ("frame 寬度8，Double/Currency/"
                                "Variant 未分辨")
        else:
            info["evidence"] = f"frame 寬度{w}，型別未解"
        out.append(info)
    typed = sum(1 for a in out
                if a["type"] and not (a["type"] == "Any"
                                      and a["string_actual"]
                                      != "mixed"))
    stats = {
        "typed_positions": typed,
        "byref_any_positions": sum(
            1 for a in out if a["type"] == "Any"
            and a["string_actual"] != "mixed"),
        "typed_complete": bool(out) and typed == len(out),
        "typed_complete_strict": bool(out) and all(
            a["type"] and a["grade"] in ("證實", "強推定")
            and not (a["type"] == "Any"
                     and a["string_actual"] != "mixed")
            for a in out),
    }
    return out, stats


'''
rep('\ndef analyze_vb23(', helpers + '\ndef analyze_vb23(')

# ---- integrate tracking into analyze_vb23 ----
rep('''    _ext_calls = collections.defaultdict(list)
    _direct_toks = VB23_DIRECT_CALL_TOKENS[version]
    _indirect_tok = VB23_INDIRECT_CALL_TOKEN[version]
    indirect_map = _vb23_id2_indirect_map(
        ne, seg3info, seg_data, _indirect_tok)
''', '''    _ext_calls = collections.defaultdict(list)
    _direct_toks = VB23_DIRECT_CALL_TOKENS[version]
    _indirect_tok = VB23_INDIRECT_CALL_TOKEN[version]
    indirect_map = _vb23_id2_indirect_map(
        ne, seg3info, seg_data, _indirect_tok)
    # 第二十五輪 B：呼叫端堆疊型別追蹤（逐引數型別證據）
    _declare_solved = collections.defaultdict(list)
    _declare_call_stats = collections.Counter()
    for _d in seg_data:
        for _proc in _d["procs"]:
            for _call in _vb23_declare_track_proc(
                    _proc["insns"], set(ext_recs), _direct_toks,
                    _indirect_tok, indirect_map, _d["seg"]["index"]):
                _status, _solved = _vb23_declare_solve_call(_call)
                _declare_call_stats[_status] += 1
                _declare_call_stats["total"] += 1
                if _solved is not None:
                    _declare_solved[_call["desc"]].append(_solved)
''')

# ---- pool loop: typed signature + fields ----
rep('''            frames = {s["frame_bytes"] for s in sigs
                      if s["frame_bytes"] is not None}
            frame = frames.pop() if len(frames) == 1 else None
            call_sites = sum(s["call_sites"] for s in sigs)
''', '''            frames = {s["frame_bytes"] for s in sigs
                      if s["frame_bytes"] is not None}
            frame = frames.pop() if len(frames) == 1 else None
            call_sites = sum(s["call_sites"] for s in sigs)
            _solved_calls = [c for _o in desc_offs
                             for c in _declare_solved.get(_o, [])]
            if nargs is not None:
                _solved_calls = [c for c in _solved_calls
                                 if len(c["widths"]) == nargs]
            arg_types, arg_stats = ([], {
                "typed_positions": 0, "byref_any_positions": 0,
                "typed_complete": False,
                "typed_complete_strict": False})
            if nargs is not None and _solved_calls:
                arg_types, arg_stats = _vb23_declare_classify_args(
                    nargs, _solved_calls)
            arg_types_evidence = (
                f"呼叫點 {call_sites} 處、寬度唯一解 "
                f"{len(_solved_calls)} 處（frame/fixup/push "
                "三證據）；" + "；".join(
                    f"arg{a['index']}={a['type'] or '未解'}"
                    f"[{a['grade']}]" for a in arg_types)
                if arg_types else
                "無寬度唯一解呼叫點，逐引數型別未解")
''')

rep('''                kind = "Function" if sig_info["is_function"] else "Sub"
                arg_str = ", ".join(f"arg{k + 1} As Any"
                                    for k in range(nargs))
''', '''                kind = "Function" if sig_info["is_function"] else "Sub"
                def _arg_render(k):
                    if k < len(arg_types) and arg_types[k]["type"]:
                        a = arg_types[k]
                        mode = "ByVal " if a["byval"] else "ByRef "
                        return f"{mode}arg{k + 1} As {a['type']}"
                    return f"arg{k + 1} As Any"
                arg_str = ", ".join(_arg_render(k)
                                    for k in range(nargs))
''')

rep('''                # 核心簽名證實 = 名稱/Lib（符號偏移鍵）+ kind/回傳
                # （w6）+ nargs（呼叫點）；逐引數型別/ByVal/引數名
                # 未解（Any/argN 推定），故 signature_complete 僅在
                # nargs 證實時為 True 並於證據欄明標型別未解，
                # 與 VB1 完整（含型別）口徑分開揭露。
                complete = nargs_src.startswith("呼叫點")
                evidence = (
                    "名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；"
                    "Function/Sub+回傳型別 ext w6；"
                    f"nargs {nargs_src}；"
                    "引數名生成 argN、型別 Any（逐引數型別/ByVal "
                    "未解，推定）；Alias 未解（池名即匯出名推定）"
                    + (f"；frame={frame}B" if frame is not None else "")
                    + (f"；描述子 {len(desc_offs)} 筆合併"
                       if len(desc_offs) > 1 else ""))
''', '''                # 核心簽名證實口徑不變（名稱/Lib+kind/回傳+
                # nargs 呼叫點）；逐引數型別另計 typed 欄位
                # （第二十五輪 B 呼叫端 frame/fixup/push 證據，
                # 分級見 arg_types），引數名仍生成 argN。
                complete = nargs_src.startswith("呼叫點")
                evidence = (
                    "名稱/Lib 符號偏移鍵 w23=90+池偏移、DLL w20；"
                    "Function/Sub+回傳型別 ext w6；"
                    f"nargs {nargs_src}；"
                    f"逐引數型別：{arg_types_evidence}；"
                    "引數名生成 argN（原名未存）；"
                    "池名為匯出名（單一名儲存+runtime 匯出解析"
                    "必要，強推定），Alias 的 VB 端名未存、未解"
                    + (f"；frame={frame}B" if frame is not None else "")
                    + (f"；描述子 {len(desc_offs)} 筆合併"
                       if len(desc_offs) > 1 else ""))
''')

rep('''                "nargs": nargs, "nargs_source": nargs_src,
                "frame_bytes": frame,
                "call_sites": call_sites,
            })''', '''                "nargs": nargs, "nargs_source": nargs_src,
                "frame_bytes": frame,
                "call_sites": call_sites,
                "arg_types": arg_types,
                "arg_types_evidence": arg_types_evidence,
                "arg_typed_positions":
                    arg_stats["typed_positions"],
                "arg_byref_any_positions":
                    arg_stats["byref_any_positions"],
                "signature_typed_complete":
                    bool(complete and arg_stats["typed_complete"]),
                "signature_typed_complete_strict":
                    bool(complete
                         and arg_stats["typed_complete_strict"]),
                "alias_evidence": (
                    "池名為匯出名（強推定）；Alias VB 端名"
                    "未存於池/ext，屬未解，不捏造 Alias 子句"),
            })''')

# ---- totals ----
rep('''    total["ext_nargs_known"] = sum(
        1 for s in _ext_sig.values() if s["nargs"] is not None)
''', '''    total["ext_nargs_known"] = sum(
        1 for s in _ext_sig.values() if s["nargs"] is not None)
    # 第二十五輪 B：逐引數型別量化（分母明列於報告）
    total["declare_typed_complete"] = sum(
        1 for d in declares if d.get("signature_typed_complete"))
    total["declare_typed_complete_strict"] = sum(
        1 for d in declares
        if d.get("signature_typed_complete_strict"))
    total["declare_partially_typed"] = sum(
        1 for d in declares
        if d.get("arg_typed_positions")
        and not d.get("signature_typed_complete"))
    total["declare_arg_positions"] = sum(
        d["nargs"] for d in declares if d.get("nargs"))
    total["declare_arg_positions_typed"] = sum(
        d.get("arg_typed_positions") or 0 for d in declares)
    total["declare_arg_positions_byref_any"] = sum(
        d.get("arg_byref_any_positions") or 0 for d in declares)
    total["declare_call_sites_tracked"] = \\
        _declare_call_stats["total"]
    total["declare_call_sites_solved_unique"] = \\
        _declare_call_stats["unique"]
    total["declare_call_sites_solved_multi"] = \\
        _declare_call_stats["multi"]
    total["declare_call_sites_solved_none"] = \\
        _declare_call_stats["none"]
''')

# ---- attribute residuals ----
rep('''def _exp_fmt_str(v):''', '''def _exp_prop_blank_slot(version, cls, pid):
    """pid 落在 runtime propmap 空白槽（內部/設計屬性，
    runtime 無名稱字串，如 Form44/45、Menu7/8）。"""
    names = _EXP_PROP_NAMES.get(version, {}).get(cls)
    return bool(names and isinstance(pid, int)
                and 0 <= pid < len(names)
                and not names[pid].strip())


def _exp_fmt_str(v):''')

rep('''        if cls == "Menu" and pid in (6, 7) and val == 255:
''', '''        if cls == "Menu" and pid == 8 and isinstance(val, int):
            # 第二十五輪 B：Menu prop8=Shortcut 代碼（rodent
            # uNew prop8=28=F2、uPause=29=F3、uIndex=27=F1，
            # 與 menu dict shortcut_code 逐一吻合）。menu 段
            # 已匯出 Shortcut 行者計定案不重複；無 menu 段
            # 對應者直接具名匯出（VB1 propmap 空白槽）。
            _menu = ctl.get("menu") or {}
            if _menu.get("shortcut_code") == val:
                _resolved("menu_shortcut_encoded",
                          f"' [structural] prop_8 = {val} "
                          "(Shortcut code, encoded as Shortcut "
                          "line below)")
            else:
                lines.append(f"Shortcut = {val}   "
                             "' [inferred: Menu prop8 Shortcut "
                             "code]")
                stats.exported_named += 1
            continue
        if cls == "Menu" and pid in (6, 7) and val == 255:
''')

rep('''        if name is None or name in _EXP_RUNTIME_ONLY:
            stats.exported_comment += 1
            why = "runtime-only" if name else "unresolved prop id"
''', '''        if name is None and _exp_prop_blank_slot(version, cls, pid):
            # 第二十五輪 B：runtime propmap 空白槽=內部/設計
            # 屬性（Menu7=has-children、Menu8=Shortcut 已證
            # 空白槽可為設計屬性；Form44/45 值 2 真名未解
            # 不捏造），原始值保留、計定案推定。
            _resolved("internal_blank_slot",
                      f"' [structural] prop_{pid} = {val!r} "
                      "(runtime propmap blank slot, internal/"
                      "design property; true name unresolved, "
                      "inferred)")
            continue
        if name is None or name in _EXP_RUNTIME_ONLY:
            stats.exported_comment += 1
            why = "runtime-only" if name else "unresolved prop id"
''')

rep('''        if menu.get("shortcut_code"):
            lines.append(f"Shortcut = {menu['shortcut_code']}"
                         f"   ' [inferred code: {menu.get('shortcut')}]")
            stats.parsed_props += 1
            stats.exported_comment += 1
''', '''        if menu.get("shortcut_code"):
            # 第二十五輪 B：Shortcut 數值即 FRM 正規表示
            # （代碼對映 1=Ctrl+A..26=Ctrl+Z、27=F1..），
            # 計具名匯出不再計註解。
            lines.append(f"Shortcut = {menu['shortcut_code']}"
                         f"   ' [{menu.get('shortcut')}]")
            stats.parsed_props += 1
            stats.exported_named += 1
''')

p.write_text(s, encoding='utf-8')
print('patched', len(s))
