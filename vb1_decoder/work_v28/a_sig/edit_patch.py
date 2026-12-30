import pathlib
p=pathlib.Path(__file__).with_name("vb1_decoder.py")
src=p.read_text(encoding="utf-8")

new_funcs = '''
# --- 第二十八輪 A：heap 模板參數描述子（完整簽名證實）---
# 證據（work_v28/a_sig/report.md）：id2 heap 模板以程序描述子 w10
# 為鍵（主31+盲21 全 4,228 程序恰一模板）；local operand-4 處
# word 為變數 frame offset（Variant 區域 [-38,1][-54,3]…、控制項
# 三元組同理），參數 frame offset 為正值遞減（首參數最大、末參數
# bp+6），槽寬=型別大小（ByVal Integer 2、far 指標/Single 4、
# Variant ByVal 16）。事件 ground truth：409 個被存取參數描述子
# frame offset 全吻合 slot4 佈局、0 不符；型別分類規則套事件
# 320/409 分類且全正確、0 誤判（LONG 歧義類不分類）。
# 非事件：描述子 frame offset 自 bp+6 起完整 tiling 引數框
# （w7 高 byte*2 bytes）且每槽寬=存取形固有寬、呼叫 nargs
# 不矛盾時，參數數與順序證實；型別依存取 mnemonic+上下文分類，
# 全分類才計 types_proven，部分分類逐參數明標。
_VB28_INT_MN = {"LOAD_LOCAL_INT", "LOAD_LOCAL_INT_B",
                "STORE_LOCAL_INT", "LOAD_LOCAL_ADDR_B"}
_VB28_SINGLE_MN = {"LOAD_LOCAL_SINGLE_B", "STORE_LOCAL_SINGLE_C"}
_VB28_DOUBLE_MN = {"LOAD_LOCAL_DOUBLE_B", "STORE_LOCAL_DOUBLE_C",
                   "LOAD_LOCAL_DOUBLE", "STORE_LOCAL_DOUBLE"}
_VB28_OBJECT_MN = {"LOAD_LOCAL_DESC_FAR", "LOAD_LOCAL_STRING_B",
                   "LOAD_FAR_OBJECT_LOCAL"}
_VB28_STRING_CTX = {"TAG_STRING", "LEN_FN", "RTRIM_FN", "VAL_FN",
                    "STR_CONCAT", "DIR_FN", "PRINT_ITEM_STRING_SEMI",
                    "PUSH_STRING_LIT", "DECLARE_FARCALL",
                    "MSGBOX_STMT"}


def _vb28_heap_templates(blob):
    """id2 heap 模板 {程序描述子 w10: [影像,...]}（靜態掃描）。"""
    out = {}
    if not blob:
        return out
    for o in range(len(blob) - 8):
        md, size, c, d = struct.unpack_from("<4H", blob, o)
        if (size and size % 2 == 0 and 20 <= size <= 16384
                and c == 0 and d == 30 and o + 8 + size <= len(blob)):
            out.setdefault(md, []).append(blob[o + 8:o + 8 + size])
    return out


def _vb28_classify_param(mn, slot, nexts):
    """存取 mnemonic 集合+槽寬+後繼上下文 -> (型別, byref) 或 None。
    FAR/DEREF/WORD_C 為 far 指標 word 解參照（事件 Integer 驗證）；
    LONG 僅字串上下文定 String，其餘歧義（Long/String/Object
    轉傳）不分類。Object ByVal/ByRef 槽寬同為 4，不定 byref。"""
    if slot == 2 and mn <= _VB28_INT_MN:
        return ("Integer", False)
    if slot == 4 and mn <= _VB28_SINGLE_MN:
        return ("Single", False)
    if mn <= _VB28_DOUBLE_MN and slot in (4, 8):
        return ("Double", slot == 4)
    if mn == {"LOAD_LOCAL_VARIANT_C"} and slot == 4:
        return ("Variant", True)
    if mn <= {"LOAD_LOCAL_TYPED", "STORE_LOCAL_VARIANT_B"} \\
            and slot == 16:
        return ("Variant", False)
    if mn <= _VB28_OBJECT_MN and slot == 4:
        return ("Object", None)
    if mn <= {"LOAD_LOCAL_STRING_DEREF", "STORE_LOCAL_WORD_C"}:
        return ("Integer", True)
    if (mn <= {"LOAD_LOCAL_STRING_DEREF", "STORE_LOCAL_WORD_C",
               "LOAD_LOCAL_LONG"}
            and "LOAD_LOCAL_STRING_DEREF" in mn):
        return ("Integer", True)
    if mn <= {"LOAD_LOCAL_FAR", "STORE_LOCAL_WORD_C"}:
        return ("Integer", True)
    if mn == {"LOAD_LOCAL_LONG"} and nexts & _VB28_STRING_CTX:
        return ("String", False)
    return None


def _vb28_param_tile(words, insns, imgs, shared_ops):
    """參數描述子 tiling -> {nparam, params} 或 None（未完整 tiling）。
    params 依 frame offset 遞減（參數序），逐參數 proven 明標。"""
    if not words or len(words) < 8 or not imgs:
        return None
    frame_bytes = (words[7] >> 8) * 2
    if not frame_bytes or frame_bytes > 128:
        return None
    by_frame = {}
    for i, insn in enumerate(insns):
        m = insn.get("mnemonic") or ""
        ops = insn.get("operands") or []
        if ("LOCAL" not in m or not ops or ops[0] >= 0x8000
                or shared_ops.get(ops[0], 0) != 1
                or m in ("LOCAL_CLEANUP", "LOAD_LOCAL_VARIANT_ADDR",
                         "STORE_LOCAL_VARIANT")):
            continue
        op = ops[0]
        frames = [struct.unpack_from("<h", img, op - 4)[0]
                  for img in imgs if 4 <= op <= len(img)]
        if not frames or len(set(frames)) != 1:
            continue
        fr = frames[0]
        if not (6 <= fr <= 400 and fr % 2 == 0):
            continue
        ent = by_frame.setdefault(fr, {"mn": set(), "nexts": set()})
        ent["mn"].add(m)
        if i + 1 < len(insns):
            ent["nexts"].add(insns[i + 1].get("mnemonic") or "")
    offs = sorted(by_frame)
    if not offs or offs[0] != 6:
        return None
    params = []
    for idx, fr in enumerate(offs):
        nxt = offs[idx + 1] if idx + 1 < len(offs) else 6 + frame_bytes
        slot = nxt - fr
        mn = by_frame[fr]["mn"]
        if mn <= _VB28_INT_MN:
            inherent = 2
        elif mn <= {"LOAD_LOCAL_TYPED", "STORE_LOCAL_VARIANT_B"}:
            inherent = 16
        else:
            inherent = 4
        if slot != inherent:
            return None
        cls = _vb28_classify_param(mn, slot, by_frame[fr]["nexts"])
        params.append((fr, cls))
    params.reverse()  # frame offset 最大者為第一參數
    out = []
    for j, (fr, cls) in enumerate(params):
        if cls:
            out.append({"name": f"arg{j + 1}", "type": cls[0],
                        "byref": cls[1], "proven": True,
                        "frame_offset": fr})
        else:
            out.append({"name": f"arg{j + 1}", "type": "Variant",
                        "byref": None, "proven": False,
                        "frame_offset": fr})
    return {"nparam": len(out), "params": out,
            "types_proven": all(p["proven"] for p in out)}

'''
anchor = "\ndef _vb23_signature_text(name, sig):"
assert src.count(anchor) == 1
src = src.replace(anchor, "\n" + new_funcs + "\ndef _vb23_signature_text(name, sig):", 1)

# 整合：簽名迴圈前備模板與共用 operand 計數
old = """    proc_label, proc_name_source, call_names = {}, {}, {}
    proc_signature = {}"""
new = """    proc_label, proc_name_source, call_names = {}, {}, {}
    proc_signature = {}
    # 第二十八輪 A：heap 模板（w10 鍵）供參數描述子 tiling
    _vb28_tpls = _vb28_heap_templates(global_blob)"""
assert src.count(old) == 1
src = src.replace(old, new, 1)

old = """        _prev_max_list, _pm = [], None"""
new = """        # 第二十八輪 A：段內共用 local operand（全 LOCAL 形計數，
        # 與普查口徑一致；共用者為全域/控制項，非程序參數）
        _shared_all = collections.Counter()
        for _pr in d["procs"]:
            _shared_all.update({
                _ins["operands"][0] for _ins in _pr["insns"]
                if _ins.get("mnemonic")
                and "LOCAL" in _ins["mnemonic"]
                and _ins.get("operands")
                and _ins["operands"][0] < 0x8000})
        _prev_max_list, _pm = [], None"""
assert src.count(old) == 1
src = src.replace(old, new, 1)

old = """            _sig["call_nargs"] = sorted(_nargs_set) if _nargs_set else []"""
new = """            _sig["call_nargs"] = sorted(_nargs_set) if _nargs_set else []
            # 第二十八輪 A：非事件參數描述子 tiling 證實參數數/型別；
            # w7 高 byte 為引數框 word 數（非參數數*2），無 tiling
            # 且呼叫 nargs 不符者參數數降推定（誠實分級）
            _sig["param_desc_tile"] = False
            if ev is None and desc:
                _tile = _vb28_param_tile(
                    desc["words"], proc["insns"],
                    _vb28_tpls.get(desc["words"][10], [])
                    if len(desc["words"]) > 10 else [],
                    _shared_all)
                if _tile and (_call_nargs is None
                              or _call_nargs == _tile["nparam"]):
                    _sig["nparam"] = _tile["nparam"]
                    _sig["nparam_proven"] = True
                    _sig["params"] = _tile["params"]
                    _sig["types_proven"] = _tile["types_proven"]
                    _sig["param_desc_tile"] = True
                    _sig["source"] = (
                        "程序描述子 w6/w7+heap 模板參數描述子 "
                        "frame offset tiling（參數數/順序證實"
                        + ("；型別存取形分類證實）"
                           if _tile["types_proven"] else
                           "；部分型別未分類，Variant 推定明標）"))
                elif ((desc["words"][7] >> 8) > 0
                        and _call_nargs != _sig.get("nparam")):
                    _sig["nparam_proven"] = False
                    _sig["source"] += (
                        "；w7 為引數框 word 數，參數數未證實（推定）")"""
assert src.count(old) == 1
src = src.replace(old, new, 1)

p.write_text(src, encoding="utf-8")
print("patched copy ok")
