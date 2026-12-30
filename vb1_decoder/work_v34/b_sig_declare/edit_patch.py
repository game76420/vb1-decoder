#!/usr/bin/env python3
"""v34 B 套用編輯到副本 vb1_decoder.py（每處 assert 唯一）。"""
import os
P = os.path.join(os.path.dirname(__file__), "vb1_decoder.py")
s = open(P, encoding="utf-8").read()

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:80])
    s = s.replace(old, new)

# 1) _vb28_param_access: nexts4 (lookahead 4, BOS/CALL 前止)
rep('''        ent = by_frame.setdefault(fr, {"mn": set(), "nexts": set()})
        ent["mn"].add(m)
        if i + 1 < len(insns):
            ent["nexts"].add(insns[i + 1].get("mnemonic") or "")
    return by_frame''',
'''        ent = by_frame.setdefault(
            fr, {"mn": set(), "nexts": set(), "nexts4": set()})
        ent["mn"].add(m)
        if i + 1 < len(insns):
            ent["nexts"].add(insns[i + 1].get("mnemonic") or "")
        # 第三十四輪 B: lookahead 4 (BOS/CALL 前止) 供字串引數框
        # 標記 (MSGBOX_STMT/OPEN_FILE_DEFAULT) 分類 LONG 槽
        for _k in range(i + 1, min(len(insns), i + 5)):
            _m2 = insns[_k].get("mnemonic") or ""
            if _m2.startswith("BOS") or _m2.startswith("CALL"):
                break
            ent["nexts4"].add(_m2)
    return by_frame''')

# 2) _vb28_classify_param: lookahead 字串框
rep('''def _vb28_classify_param(mn, slot, nexts):''',
    '''def _vb28_classify_param(mn, slot, nexts, nexts4=None):''')
rep('''    if mn == {"LOAD_LOCAL_LONG"} and nexts & _VB28_STRING_CTX:
        return ("String", False)''',
'''    if mn == {"LOAD_LOCAL_LONG"} and nexts & _VB28_STRING_CTX:
        return ("String", False)
    # 第三十四輪 B: LONG 後 4 指令內 MsgBox/Open 字串引數框
    # (GT 事件/tile String 槽 OPEN_FILE_DEFAULT 2/2, 無反例;
    #  未完整 LONG 槽 MSGBOX 2/Open 2). 引數框標記由編譯器
    #  依宣告型別產生, 與既有 STRING_CTX 同級證實分類.
    if mn == {"LOAD_LOCAL_LONG"} and nexts4 and \\
            nexts4 & {"MSGBOX_STMT", "OPEN_FILE_DEFAULT"}:
        return ("String", False)''')
rep('''        cls = _vb28_classify_param(mn, slot, by_frame[fr]["nexts"])''',
'''        cls = _vb28_classify_param(mn, slot, by_frame[fr]["nexts"],
                                   by_frame[fr].get("nexts4"))''')

# 3) 描述子掃描函數 (插在 _vb30_event_shape_infer 後)
anchor = '''# --- 第二十九輪 B：呼叫端引數框標記推定層'''
scan_fn = '''# --- 第三十四輪 B：heap 模板參數描述子掃描（完整簽名證實）---
# 證據（work_v34/b_sig_declare/analyze_desc2.py，sig34 普查）：
# 參數描述子 word 在 local operand-4，模板 word 序列中參數 run
# 為正偶數遞減至 6（槽寬 2/4、總和=引數框 w7hi*2、maximal 左界），
# 已存取參數 operand word index 錨定 run 位置，同 w10 群程序序
# operand 區間夾住搜尋範圍。槽寬限 {2,4}（槽 8/16 單參數 run
# 與控制項陣列 Index 事件混淆，GT 誤判 25 例全屬此類，排除）。
# GT 驗證：唯一候選 735 支（full 程序）nparam 全對、0 誤判；
# 未完整 227 支唯一候選 166 支（其中 nparam 未證實 52 支由此
# 升證實），無候選 61 支維持未解。型別仍依存取形分類
# （_vb28_classify_param），未存取槽型別不猜（Variant 推定明標），
# 全分類才計 types_proven。推定層（呼叫端/事件形狀/合併）因此
# 可用於 nparam 新證實者，推定仍分開計。
def _vb34_desc_seq_at(words, start, frame):
    """words[start] 起參數描述子 seq -> (seq, slots) 或 None。"""
    seq = []
    i = start
    while i < len(words):
        w = words[i]
        if w < 6 or w % 2 or w > 400:
            return None
        if seq and not (seq[-1] > w
                        and seq[-1] - w in (2, 4, 8, 16)):
            return None
        seq.append(w)
        i += 1
        if w == 6:
            break
    else:
        return None
    if not seq or seq[-1] != 6:
        return None
    if len(seq) == 1:
        pslots = [frame]
    else:
        slot0 = frame - (seq[0] - 6)
        pslots = [slot0] + [seq[k] - seq[k + 1]
                            for k in range(len(seq) - 2)] + \\
                 [seq[-2] - 6]
    if any(x not in (2, 4) for x in pslots):
        return None
    if start > 0:
        prev = words[start - 1]
        if prev > seq[0] and prev % 2 == 0 and \\
                prev - seq[0] in (2, 4, 8, 16) and prev <= 400:
            return None
    return tuple(seq), tuple(pslots)


def _vb34_desc_scan(words, lo, hi, frame, anchors):
    """區間 [lo,hi) 內唯一參數 seq -> (seq, slots) 或 None。
    anchors=[(word_idx, frame)] 已存取參數須落在 seq 位置。"""
    cands = {}
    for start in range(lo, hi):
        got = _vb34_desc_seq_at(words, start, frame)
        if not got:
            continue
        seq, slots = got
        if all(0 <= wi - start < len(seq)
               and seq[wi - start] == fr for wi, fr in anchors):
            cands.setdefault(seq, slots)
    if len(cands) != 1:
        return None
    seq = next(iter(cands))
    return seq, cands[seq]


'''
rep(anchor, scan_fn + anchor)

open(P, "w", encoding="utf-8").write(s)
print("part1 ok")
