#!/usr/bin/env python3
"""v23-E patch 第二批：符號記錄變體（真名）。在 apply_patch.py 後套用。"""
import os
HERE=os.path.dirname(os.path.abspath(__file__)); p=os.path.join(HERE,"vb1_decoder.py")
s=open(p,encoding="utf-8").read()
def rep(old,new):
    global s
    assert s.count(old)==1,(old[:80],s.count(old)); s=s.replace(old,new)
rep('''        nxt = off + 1 + ln + 3
        ok = False
        if nxt < len(blob):
            ln2 = blob[nxt]
            if 0 < ln2 <= 64 and nxt + 1 + ln2 <= len(blob):
                s2 = blob[nxt + 1:nxt + 1 + ln2]
                if _IDENT_RE.match(s2) or b"\\\\" in s2 or \\
                        s2.endswith((b".FRM", b".BAS", b".GLB")):
                    ok = True''',
'''        nxt = off + 1 + ln + 3
        ok = False
        if nxt < len(blob):
            ln2 = blob[nxt]
            if 0 < ln2 <= 64 and nxt + 1 + ln2 <= len(blob):
                s2 = blob[nxt + 1:nxt + 1 + ln2]
                if _IDENT_RE.match(s2) or b"\\\\" in s2 or \\
                        s2.endswith((b".FRM", b".BAS", b".GLB")):
                    ok = True
            # 第二十三輪 E：路徑記錄後的單例變體（BBRRW
            # TheLetter_Change、SOTCALC OfferResponse 實測）：
            # [len][name][00 00 00] 後接 ff ff 或含空白的長度前綴
            # 字串（Immediate Window），舊 next 檢查全拒。
            if blob[off + 1 + ln:off + 1 + ln + 3] == b"\\x00\\x00\\x00" \\
                    and (blob[nxt:nxt + 2] == b"\\xff\\xff"
                         or (0 < ln2 <= 64
                             and nxt + 1 + ln2 <= len(blob)
                             and _fp_printable(
                                 blob[nxt + 1:nxt + 1 + ln2]))):
                ok = True''')
rep('''                resolved = {d: sym_recs[f + base] for d, f in f40.items()
                            if f + base in sym_recs}''',
'''                resolved = {d: sym_recs[f + base] for d, f in f40.items()
                            if f + base in sym_recs}
                # 第二十三輪 E：field40 錨定直解（符號記錄變體
                # [len][ident][00 00 00] 未入池/單例掃描者，
                # 指標本身即證據，不靠掃描啟發式）
                for d, f in f40.items():
                    if d in resolved:
                        continue
                    o = f + base
                    if 0 <= o < len(m.blob):
                        ln = m.blob[o]
                        nm = m.blob[o + 1:o + 1 + ln]
                        if 0 < ln <= 40 and _IDENT_RE.match(nm) and \\
                                m.blob[o + 1 + ln:o + 1 + ln + 3] == \\
                                b"\\x00\\x00\\x00":
                            resolved[d] = nm.decode()''')
open(p,"w",encoding="utf-8").write(s)
print("patched2 ok")

# name_known 統計（第二十三輪 E：名稱已知與真名匯出分開計）
s=open(p,encoding="utf-8").read()
def rep2(old,new):
    global s
    assert s.count(old)==1,(old[:80],s.count(old)); s=s.replace(old,new)
rep2("""        self.inferred_prop_names = 0  # VBX 推定屬性名匯出數""",
"""        self.inferred_prop_names = 0  # VBX 推定屬性名匯出數
        self.name_known = 0  # 名稱已解析（含 runtime-only/哨兵註解保留）""")
rep2("""        typ = _FP_PROP_TYPES.get((cls, pid))
        # 幾何四元組""",
"""        typ = _FP_PROP_TYPES.get((cls, pid))
        if name is not None:
            stats.name_known += 1
        # 幾何四元組""")
rep2("""        d["prop_named_ratio"] = (
            round(self.exported_named / self.parsed_props, 4)
            if self.parsed_props else None)""",
"""        d["prop_named_ratio"] = (
            round(self.exported_named / self.parsed_props, 4)
            if self.parsed_props else None)
        d["prop_name_known_ratio"] = (
            round(self.name_known / self.parsed_props, 4)
            if self.parsed_props else None)""")
open(p,"w",encoding="utf-8").write(s)
print("name_known ok")
