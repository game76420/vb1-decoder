import pathlib
p=pathlib.Path("work_v35/b_sig/vb1_decoder.py"); s=p.read_text(encoding="utf-8")
def rep(old,new,cnt=1):
    global s
    assert s.count(old)>=cnt, old[:80]
    s=s.replace(old,new,cnt)
# 1 STORE_LOCAL_INT_C
rep('''_VB28_INT_MN = {"LOAD_LOCAL_INT", "LOAD_LOCAL_INT_B",
                "STORE_LOCAL_INT", "LOAD_LOCAL_ADDR_B"}''',
'''_VB28_INT_MN = {"LOAD_LOCAL_INT", "LOAD_LOCAL_INT_B",
                "STORE_LOCAL_INT", "STORE_LOCAL_INT_C",
                "LOAD_LOCAL_ADDR_B"}''')
# 2 scan2 functions after _vb34_desc_scan
anchor='''    if len(cands) != 1:
        return None
    seq = next(iter(cands))
    return seq, cands[seq]
'''
scan2=anchor+'''

# --- 第三十五輪 B：參數描述子掃描 v2（tag/placeholder/槽16）---
# 證據（work_v35/b_sig/analyze_scan3.py，sig34 普查）：參數描述子
# 並非恆 1 word：Variant 描述子 [frame,0]（槽4 ByRef/16 ByVal，
# 存取 LOAD_LOCAL_VARIANT_C/LOAD_LOCAL_TYPED 錨定）、陣列描述子
# [frame,維度,0xC5xx]（存取 LOAD/STORE_ARRAY_* operand=描述子，
# 元素型別由 typed 陣列 mnemonic 定）、未存取參數描述子 frame
# word 為 0（placeholder，位置/槽寬由前後 frame 與引數框總和定）。
# 槽寬 {2,4,8,16}。候選生成以已存取 anchor 位置/存取 mnemonic
# 類別/槽寬一致性/呼叫 nargs/既有 nparam 證實過濾，同 frames+
# slots 取消費 word 最多者（maximal end），唯一才採。
# GT 驗證（非事件 full 程序）：唯一候選 334 支 nparam 全對、
# 誤判 0、多候選 0、無候選 13；未完整唯一 168+參數數新證實
# 10、多候選 1、無候選 44。型別：Variant tag 證實 Variant；
# 陣列 tag+typed 元素存取證實元素型別（array_dims 明標）；
# 其餘依存取形分類，未分類不猜。
_VB35_ARRAY_TAGS = (-15103, -15102, -15101, -15100)
_VB35_VAR_MN = {"LOAD_LOCAL_VARIANT_C", "LOAD_LOCAL_TYPED",
                "STORE_LOCAL_VARIANT_B", "LOAD_LOCAL_VARIANT"}
_VB35_SLOT_MN = {
    2: {"LOAD_LOCAL_INT", "LOAD_LOCAL_INT_B", "STORE_LOCAL_INT",
        "STORE_LOCAL_INT_C", "LOAD_LOCAL_ADDR_B"},
    4: {"LOAD_LOCAL_FAR", "LOAD_LOCAL_STRING_DEREF",
        "STORE_LOCAL_WORD_C", "LOAD_LOCAL_LONG",
        "LOAD_LOCAL_SINGLE_B", "STORE_LOCAL_SINGLE_C",
        "LOAD_LOCAL_VARIANT_C", "LOAD_LOCAL_DESC_FAR",
        "LOAD_LOCAL_STRING_B", "LOAD_FAR_OBJECT_LOCAL",
        "LOAD_LOCAL_DOUBLE_B", "STORE_LOCAL_DOUBLE_C",
        "LOAD_LOCAL_FAR_DWORD"},
    8: {"LOAD_LOCAL_DOUBLE_B", "STORE_LOCAL_DOUBLE_C",
        "LOAD_LOCAL_DOUBLE", "STORE_LOCAL_DOUBLE"},
    16: {"LOAD_LOCAL_TYPED", "STORE_LOCAL_VARIANT_B"}}
_VB35_ARRAY_ELEM = {
    "LOAD_ARRAY_ELEM_INT": "Integer",
    "LOAD_ARRAY_ELEM_INT_DEREF": "Integer",
    "STORE_ARRAY_ELEM_INT_DEREF": "Integer",
    "STORE_ARRAY_ELEM_M": "Integer",
    "LOAD_ARRAY_ELEM_SINGLE": "Single",
    "STORE_ARRAY_ELEM_SINGLE": "Single",
    "STORE_ARRAY_SINGLE_ELEM": "Single",
    "STORE_ARRAY_ELEM_V": "Single",
    "STORE_ARRAY_ELEM_STRING": "String",
    "STORE_ARRAY_ELEM_P": "String",
    "STORE_ARRAY_STRING": "String",
    "LOAD_ARRAY_ELEM_VARIANT": "Variant",
    "STORE_ARRAY_ELEM_VARIANT": "Variant"}


def _vb35_desc_candidates(words, start, frame_bytes, access,
                          anchor_pos, maxn):
    """start 起描述子 seq 候選 [(frames,slots,tags,pos)]。"""
    out = []
    budget = [20000]

    def finish(frames, tags, pos):
        n = len(frames)

        def recb(idx, next_frame, assigned_rev):
            if idx < 0:
                assigned = list(reversed(assigned_rev))
                slot0 = frame_bytes - (assigned[0] - 6)
                if slot0 not in (2, 4, 8, 16):
                    return
                slots = [slot0] + [assigned[k - 1] - assigned[k]
                                   for k in range(1, n)]
                if any(x not in (2, 4, 8, 16) for x in slots):
                    return
                for tag, slot in zip(tags, slots):
                    if tag in ("variant", "variant_placeholder") \\
                            and slot not in (4, 16):
                        return
                    if tag and tag.startswith("array") and slot != 4:
                        return
                if assigned[0] > 400:
                    return
                out.append((tuple(assigned), tuple(slots),
                            tuple(tags), tuple(pos)))
                return
            fr = frames[idx]
            if idx == n - 1:
                if fr is not None and fr != 6:
                    return
                recb(idx - 1, 6, [6])
                return
            if fr is not None:
                if fr - next_frame not in (2, 4, 8, 16):
                    return
                recb(idx - 1, fr, assigned_rev + [fr])
            else:
                for slot in (2, 4, 8, 16):
                    recb(idx - 1, next_frame + slot,
                         assigned_rev + [next_frame + slot])
        recb(n - 1, None, [])

    def rec(i, frames, tags, pos):
        budget[0] -= 1
        if budget[0] < 0 or i >= len(words) or len(frames) > maxn:
            return
        if anchor_pos and pos and i > max(anchor_pos) and \\
                not anchor_pos <= set(pos):
            return
        w = words[i]
        opts = []
        if 6 <= w <= 400 and w % 2 == 0:
            if not frames and frame_bytes - (w - 6) \\
                    not in (2, 4, 8, 16):
                return
            opts.append((w, None, i + 1))
            if i + 1 < len(words) and words[i + 1] == 0:
                opts.append((w, "variant", i + 2))
            if i + 2 < len(words) and 0 <= words[i + 1] <= 8 \\
                    and words[i + 2] in _VB35_ARRAY_TAGS:
                opts.append((w, f"array:{words[i + 1]}", i + 3))
        elif w == 0:
            if i in anchor_pos:
                return
            opts.append((None, "placeholder", i + 1))
            if i + 1 < len(words) and words[i + 1] == 0:
                opts.append((None, "variant_placeholder", i + 2))
            if i + 2 < len(words) and 0 <= words[i + 1] <= 8 \\
                    and words[i + 2] in _VB35_ARRAY_TAGS:
                opts.append((None,
                             f"array_placeholder:{words[i + 1]}",
                             i + 3))
        else:
            return
        mn = access.get(i)
        for fr, tag, ni in opts:
            if mn:
                if tag == "variant" and not mn <= _VB35_VAR_MN:
                    continue
                if (tag is None or (tag and tag.startswith("array"))) \\
                        and mn <= _VB35_VAR_MN:
                    continue
                if tag and "placeholder" in tag:
                    continue
            if frames and frames[-1] is not None and fr is not None \\
                    and frames[-1] - fr not in (2, 4, 8, 16):
                continue
            nf, nt, np_ = frames + [fr], tags + [tag], pos + [i]
            if fr == 6:
                finish(nf, nt, np_)
            elif fr is None:
                finish(nf, nt, np_)
                if len(nf) < maxn:
                    rec(ni, nf, nt, np_)
            elif len(nf) < maxn:
                rec(ni, nf, nt, np_)
    rec(start, [], [], [])
    return list(dict.fromkeys(out))


def _vb35_desc_scan(words, lo, hi, frame_bytes, anchors, access,
                    array_access, call_nargs):
    """區間內唯一描述子 seq -> (frames,slots,tags,pos) 或 None。"""
    if not frame_bytes or frame_bytes > 512:
        return None
    maxn = call_nargs or max(1, frame_bytes // 2)
    anchor_pos = {a[0] for a in anchors}
    first_frames = {6 + frame_bytes - s for s in (2, 4, 8, 16)}
    starts = [s for s in range(lo, min(hi, len(words)))
              if words[s] in first_frames
              or (words[s] == 0 and anchors)]
    if anchors:
        amin = min(anchor_pos)
        starts = [s for s in starts
                  if amin - 3 * maxn - 3 <= s <= amin]
    cands = {}
    for start in starts:
        for frames, slots, tags, pos in _vb35_desc_candidates(
                words, start, frame_bytes, access, anchor_pos, maxn):
            if start > 0:
                prev = words[start - 1]
                if 6 <= prev <= 400 and prev % 2 == 0 \\
                        and prev > frames[0] \\
                        and prev - frames[0] in (2, 4, 8, 16):
                    continue
                if prev in _VB35_ARRAY_TAGS and start >= 3:
                    pf = words[start - 3]
                    if pf == 0 or (6 <= pf <= 400
                                   and pf > frames[0]
                                   and pf - frames[0]
                                   in (2, 4, 8, 16)):
                        continue
                if prev == 0 and start >= 2:
                    pf = words[start - 2]
                    if 6 <= pf <= 400 and pf > frames[0] \\
                            and pf - frames[0] in (2, 4, 8, 16):
                        continue
            posmap = {p: f for p, f in zip(pos, frames)}
            if any(wi not in posmap or posmap[wi] != fr
                   for wi, fr in anchors):
                continue
            ok = True
            for p_, _f, tag, slot in zip(pos, frames, tags, slots):
                mn = access.get(p_)
                if mn and not mn <= _VB35_SLOT_MN.get(slot, set()):
                    ok = False
                    break
                if array_access.get(p_) and not (
                        tag and tag.startswith("array")):
                    ok = False
                    break
                if mn and tag and tag.startswith("array"):
                    ok = False
                    break
            if not ok:
                continue
            if call_nargs is not None and len(frames) != call_nargs:
                continue
            end = pos[-1] + (3 if tags[-1] and
                             tags[-1].startswith("array")
                             else 2 if tags[-1] in
                             ("variant", "variant_placeholder")
                             else 1)
            key = (frames, slots, tags)
            if key not in cands or end > cands[key][1]:
                cands[key] = (pos, end)
    if not cands:
        return None
    maxend = {}
    for (frames, slots, _tags), (_pos, end) in cands.items():
        k = (frames, slots)
        maxend[k] = max(maxend.get(k, 0), end)
    out = [(frames, slots, tags, pos)
           for (frames, slots, tags), (pos, end) in cands.items()
           if end == maxend[(frames, slots)]]
    return out[0] if len(out) == 1 else None
'''
rep(anchor,scan2)
# 3 signature text array
rep('''        prefix = "ByVal " if p.get("byref") is False else ""
        parts.append(f"{prefix}{p['name']} As {p['type'] or 'Variant'}")''',
'''        prefix = "ByVal " if p.get("byref") is False else ""
        arr = "()" if p.get("array_dims") else ""
        parts.append(f"{prefix}{p['name']}{arr} As "
                     f"{p['type'] or 'Variant'}")''')
# 4 declare tracker PUSH_LOCAL_ADDR
rep('''        if m.startswith("PUSH_STRING"):''',
'''        if m == "PUSH_LOCAL_ADDR":
            # 第三十五輪 B：handler 證實 push ss:bp+slot far
            # 位址（寬4），舊版 PUSH_ 前綴誤作 int 寬2，致
            # Escape/ParseString 呼叫點 solver 無解。
            stack.append("addr")
            continue
        if m.startswith("PUSH_STRING"):''')
p.write_text(s,encoding="utf-8"); print("part1 ok")
