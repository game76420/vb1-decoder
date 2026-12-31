"""探針：VB40016 NE relocation（seg4）與 entry table / resident names。"""
import collections, os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vb1_decoder as D
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
data = open(os.path.join(ROOT,"work_v38/personal_src/runtime/VB40016.DLL"),'rb').read()
ne = D.NEFile(data, "VB40016.DLL")
print("imports", ne.imported_modules)
for s in ne.segments:
    print(s)
# relocations per segment
for s in ne.segments:
    if not (s['flags'] & 0x0100):
        print(f"seg{s['index']} no reloc flag"); continue
    p = s['file_off'] + s['length']
    cnt = struct.unpack_from('<H', data, p)[0]; p += 2
    kinds = collections.Counter(); entries=[]
    for i in range(cnt):
        typ, flg, off, a, b = struct.unpack_from('<BBHHH', data, p); p += 8
        kinds[(typ, flg & 3)] += 1
        entries.append((typ, flg, off, a, b))
    print(f"seg{s['index']} reloc count={cnt} kinds={dict(kinds)}")
    if s['index'] == 4:
        for e in entries[:20]: print("  ", [hex(x) for x in e])
        # entries near handler call sites of interest
        for site in (0x4131, 0x491c, 0x4998, 0x4623, 0x1a39, 0x3fba, 0x3fd5, 0x395f):
            near = [e for e in entries if abs(e[2]-site) < 8]
            print(f"  near {site:#x}:", [[hex(x) for x in e] for e in near])
        globals()['seg4_entries'] = entries
# entry table
ne_off = ne.ne_off
entry_off, entry_len = ne.entry_off, ne.entry_len
print("entry table off/len", hex(entry_off), entry_len)
p = ne_off + entry_off; end = p + entry_len; ordinal = 0; exports = {}
while p < end:
    cnt, ind = data[p], data[p+1]; p += 2
    if cnt == 0: break
    if ind == 0:
        ordinal += cnt; continue
    for i in range(cnt):
        ordinal += 1
        if ind == 0xFF:
            flg = data[p]; p += 3  # flags + int3f + seg
            off = struct.unpack_from('<H', data, p)[0]; p += 2
            exports[ordinal] = (flg, 'movable', off)
        else:
            flg = data[p]; off = struct.unpack_from('<H', data, p+1)[0]; p += 3
            exports[ordinal] = (flg, ind, off)
print("exports", len(exports), "max ordinal", max(exports) if exports else None)
for o in (186, 199):
    print(" ordinal", o, exports.get(o))
# resident names
p = ne_off + ne.resname_off; names = {}
while p < len(data):
    ln = data[p]
    if ln == 0: break
    nm = data[p+1:p+1+ln].decode('latin1')
    ordv = struct.unpack_from('<H', data, p+1+ln)[0]
    names[ordv] = nm; p += 1+ln+2
print("resident names", len(names))
for o in sorted(names)[:40]: print("  ", o, names[o], exports.get(o))
# nonresident names: header offset at ne+0x2c (dword)
nr_off = struct.unpack_from('<I', data, ne_off+0x2c)[0]
print("nonresident name table file off", hex(nr_off))
p = nr_off; nrnames = {}
while p < len(data):
    ln = data[p]
    if ln == 0: break
    nm = data[p+1:p+1+ln].decode('latin1')
    ordv = struct.unpack_from('<H', data, p+1+ln)[0]
    nrnames[ordv] = nm; p += 1+ln+2
print("nonresident names", len(nrnames))
for o in sorted(nrnames)[:60]: print("  ", o, nrnames[o], exports.get(o))
