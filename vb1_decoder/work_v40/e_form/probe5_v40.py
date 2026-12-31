import os, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(HERE, "pkg_before"))
import vb1_gui as gui
# census menu stream heads via collect plan files is heavy; do two samples + GRAPH enum strings
for rel in ("work_v13/blind/samples/BENV232_ZIP/extracted/ENVELOPE.EXE",):
    pass
# find MultiLabel / HoundsJackals paths from rows
import pickle
rows = pickle.load(open(os.path.join(HERE, "rows_before.pkl"), "rb"))
for r in rows:
    if r["sample"] in ("MultiLabel", "HoundsJackals", "SimpleLauncher", "VBDIAL"):
        print(r["sample"], r["rel"], r["ver"])
        exe = os.path.join(ROOT, r["rel"])
        with open(exe, "rb") as fh:
            ne = gui.core.NEFile(fh.read())
        for res in ne.resources:
            if res["type"] != "RCDATA":
                continue
            blob = ne.resource_bytes(res)
            if blob[:3] not in (b"\xff\xcc\x2b", b"\xff\xcc\x2c") and blob[:2] != b"\x23\xcc":
                continue
            recs, anoms, start, actual, end = gui._fp_parse_vb23_record_list(blob) \
                if blob[:1] == b"\xff" else ([], [], 0, 0, 0)
            for rec in recs:
                s = rec["stream"]
                if s[:1] == b"\x13" or b"Text2" in s[:20] or b"TermWind" in s[:20]:
                    print("  rid", res["id"], "idx", rec["index"], s[:60].hex(), s[:40])
# GRAPH.VBX enum strings: dump printable strings
p = os.path.join(ROOT, "work_v6/samples/vb3/wintriv/GRAPH.VBX")
data = open(p, "rb").read()
print("GRAPH.VBX bytes", len(data))
import re
strs = [(m.start(), m.group().decode("latin1"))
        for m in re.finditer(rb"[ -~]{3,}", data)]
for off, s in strs:
    if any(k in s for k in ("Black", "Blue", "Green", "Cyan", "Red", "Magenta",
                            "Yellow", "White", "Grey", "Gray", "Default",
                            "Background", "Foreground", "Palette")):
        print(hex(off), repr(s))
