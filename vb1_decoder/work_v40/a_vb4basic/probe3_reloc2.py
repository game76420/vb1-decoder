"""探針2：seg4 relocation chain 跟隨 + 匯出名稱。"""
import os, struct, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vb1_decoder as D
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
data = open(os.path.join(ROOT,"work_v38/personal_src/runtime/VB40016.DLL"),'rb').read()
ne = D.NEFile(data, "VB40016.DLL")
seg = ne.segments[3]; code = ne.segment_bytes(seg)
p = seg['file_off'] + seg['length']
cnt = struct.unpack_from('<H', data, p)[0]; p += 2
entries = []
for i in range(cnt):
    entries.append(struct.unpack_from('<BBHHH', data, p)); p += 8
for typ, flg, off, a, b in entries:
    if typ == 3 or (flg & 3) in (0,1,2) and typ != 5:
        chain = []; cur = off; seen=set()
        while cur != 0xFFFF and cur + 2 <= len(code) and cur not in seen and len(chain) < 50:
            seen.add(cur); chain.append(cur)
            cur = struct.unpack_from('<H', code, cur)[0]
        mod = ne.imported_modules[a-1] if 1 <= a <= len(ne.imported_modules) else '?'
        print(f"type{typ} flags{flg} head={off:#x} a={a}({mod}) b={b} chain={[hex(c) for c in chain]}")
# raw bytes at call sites
for site in (0x4131,0x491c,0x4998,0x4623,0x4618,0x4a34,0x1a39,0x3fba,0x492c):
    print(hex(site), code[site:site+8].hex())
# exports + names (rerun tail of probe2)
ne_off = ne.ne_off
p = ne_off + ne.entry_off; end = p + ne.entry_len; ordinal = 0; exports = {}
while p < end:
    c, ind = data[p], data[p+1]; p += 2
    if c == 0: break
    if ind == 0:
        ordinal += c; continue
    for i in range(c):
        ordinal += 1
        if ind == 0xFF:
            flg = data[p]; segnum = data[p+2]
            off = struct.unpack_from('<H', data, p+3)[0]; p += 5
            exports[ordinal] = (flg, segnum, off)
        else:
            flg = data[p]; off = struct.unpack_from('<H', data, p+1)[0]; p += 3
            exports[ordinal] = (flg, ind, off)
print("exports", len(exports))
def names_at(p):
    out={}
    while p < len(data):
        ln = data[p]
        if ln == 0: break
        nm = data[p+1:p+1+ln].decode('latin1')
        out[struct.unpack_from('<H', data, p+1+ln)[0]] = nm
        p += 1+ln+2
    return out
res = names_at(ne_off + ne.resname_off)
nr_off = struct.unpack_from('<I', data, ne_off+0x2c)[0]
nonres = names_at(nr_off)
print("resident", len(res), "nonresident", len(nonres))
allnames = {**nonres, **res}
for o in sorted(allnames):
    print(o, allnames[o], exports.get(o))
