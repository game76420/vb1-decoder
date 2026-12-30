#!/usr/bin/env python3
p = 'pkg_after_decoder.py'
s = open(p, encoding='utf-8').read()

def rep(old, new, cnt=1):
    global s
    assert s.count(old) >= cnt, (old[:80], s.count(old))
    s = s.replace(old, new, cnt)

lines = s.split('\n')
for i, ln in enumerate(lines):
    if ln.startswith('VB23_INDIRECT_CALL_TOKEN'):
        lines[i + 1:i + 1] = [
            '# v31A: CALL_PROC_C 入口鏈變體 token（ax=xx0E 入口收斂同一',
            '# 本體，operand 同為 [nargs,slot]；handler 證據見 token 表註解）。',
            '# 舊版 indirect_map 只掃主 token，變體 slot 從未進模板投票，',
            '# 致 call_indirect_unresolved 大宗（InvestorsToolkit 149 全為',
            '# VB3 0x6298、DISKERS 101 全為變體）。全入口一併投票/計數。',
            'VB23_INDIRECT_CALL_TOKENS = {',
            '    2: {0x55C0, 0x55B1, 0x55B4, 0x55BA},',
            '    3: {0x62A7, 0x6298, 0x629B, 0x62A1}}']
        break
else:
    raise AssertionError('token def not found')
s = '\n'.join(lines)

rep("""    for d in seg_data:
        seg_idx = d["seg"]["index"]
        recs = templates.get(seg_md.get(seg_idx), [])
        if not recs:
            continue""",
    """    _itoks = indirect_token if isinstance(
        indirect_token, (set, frozenset)) else {indirect_token}
    for d in seg_data:
        seg_idx = d["seg"]["index"]
        recs = templates.get(seg_md.get(seg_idx), [])
        if not recs:
            continue""")
rep('            if insn["token"] != indirect_token or \\',
    '            if insn["token"] not in _itoks or \\')
rep("""    stack, calls = [], []
    frame, fixups = None, []""",
    """    _itoks = indirect_token if isinstance(
        indirect_token, (set, frozenset)) else {indirect_token}
    stack, calls = [], []
    frame, fixups = None, []""")
rep("        if tok in direct_tokens or tok == indirect_token:",
    "        if tok in direct_tokens or tok in _itoks:")
rep("    _indirect_tok = VB23_INDIRECT_CALL_TOKEN[version]",
    "    _indirect_tok = VB23_INDIRECT_CALL_TOKENS[version]  # v31A 全入口")
rep('            elif _insn["token"] == _indirect_tok and \\',
    '            elif _insn["token"] in _indirect_tok and \\')
# pseudo 層與計數層的 indirect_token 賦值（兩處同形，逐一改）
old = "    indirect_token = VB23_INDIRECT_CALL_TOKEN[version]"
assert s.count(old) == 2, s.count(old)
s = s.replace(old, "    indirect_token = VB23_INDIRECT_CALL_TOKENS[version]  # v31A")
rep("            elif tok == indirect_token and len(ops) >= 2:",
    "            elif tok in indirect_token and len(ops) >= 2:")
open(p, 'w', encoding='utf-8').write(s)
print('ok')
