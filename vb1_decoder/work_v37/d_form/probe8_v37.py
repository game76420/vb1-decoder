#!/usr/bin/env python3
# v37 probe8: CMDIALOG pprops @0x3ce dump (靜態)
import os, re, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_decoder as D
for rel in ["work_v6/samples/vb3/game-of-the-amazons/CMDIALOG.VBX",
            "work_v13/blind/samples/BENV232_ZIP/extracted/CMDIALOG.VBX"]:
    data = open(os.path.join(ROOT, rel), "rb").read(); ne = D.NEFile(data)
    d = ne.segment_bytes(ne.segments[ne.autodata - 1])
    strings = {m.start(): m.group().decode("latin1")
               for m in re.finditer(rb"[\x20-\x7e]{2,}", d)}
    # find MODEL: defname CMDialog, class CommonDialog
    print("\n==", rel)
    for off in range(0, len(d) - 10, 2):
        w = struct.unpack_from("<5H", d, off)
        if strings.get(w[0]) == "CMDialog" and \
                strings.get(w[1]) == "CommonDialog":
            print("MODEL@", hex(off), [hex(x) for x in w])
            pp = w[3]
            for k in range(80):
                v = struct.unpack_from("<H", d, pp + 2 * k)[0]
                if v == 0:
                    print(k, "END"); break
                if v >= 0xFF00:
                    print(k, "common", v - 0x10000)
                else:
                    np = struct.unpack_from("<H", d, v)[0]
                    raw = d[v:v + 16]
                    words = struct.unpack_from("<8H", d, v)
                    print(k, strings.get(np), "@", hex(v),
                          "raw", raw.hex(" "),
                          "words", [hex(x) for x in words])
