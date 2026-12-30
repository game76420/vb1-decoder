#!/usr/bin/env python3
"""heap 模板參數描述子周邊 word 探針：GT 參數型別 vs operand 周邊。
靜態分析，不執行樣本。用法 probe_tpl.py <rel> <ver> <runtime_rel>"""
import collections, importlib.util, os, struct, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
spec = importlib.util.spec_from_file_location(
    "dec", os.path.join(ROOT, "vb1_decoder.py"))
DEC = importlib.util.module_from_spec(spec); spec.loader.exec_module(DEC)
rel, ver, rt = sys.argv[1], int(sys.argv[2]), sys.argv[3]
exe = os.path.join(ROOT, rel)
r = DEC.analyze(exe, os.path.join(ROOT, rt))
data = open(exe, "rb").read()
ne = DEC.NEFile(data, os.path.basename(exe))
_f, _p, blob, _s = DEC._vb23_parse_forms(ne, ver)
tpls = DEC._vb28_heap_templates(blob)
# (type,byref) -> Counter of word tuples around operand
stats = collections.defaultdict(collections.Counter)
examples = {}
for mod in r.get("modules", []):
    shared = collections.Counter()
    for pr in mod.get("procs", []):
        shared.update({i["operands"][0] for i in pr.get("instructions", [])
                       if i.get("mnemonic") and "LOCAL" in i["mnemonic"]
                       and i.get("operands") and i["operands"][0] < 0x8000})
    for pr in mod.get("procs", []):
        sg = pr.get("signature") or {}
        words = (pr.get("descriptor") or {}).get("words") or []
        if len(words) <= 10:
            continue
        imgs = tpls.get(words[10], [])
        if not imgs:
            continue
        img = imgs[0]
        # frame -> operand (unique shared==1)
        fr2op = {}
        for insn in pr.get("instructions", []):
            m = insn.get("mnemonic") or ""
            ops = insn.get("operands") or []
            if "LOCAL" not in m or not ops or ops[0] >= 0x8000:
                continue
            if shared.get(ops[0], 0) != 1 or not (4 <= ops[0] <= len(img)):
                continue
            fr = struct.unpack_from("<h", img, ops[0] - 4)[0]
            if 6 <= fr <= 400 and fr % 2 == 0:
                fr2op.setdefault(fr, ops[0])
        params = sg.get("params", [])
        for p in params:
            if not p.get("proven") or p.get("frame_offset") is None:
                continue
            op = fr2op.get(p["frame_offset"])
            if op is None:
                continue
            key = (p.get("type"), p.get("byref"))
            ctx = tuple(struct.unpack_from("<h", img, op + d)[0]
                        if 0 <= op + d <= len(img) - 2 else None
                        for d in (-8, -6, -4, -2, 0, 2, 4, 6))
            stats[key][ctx] += 1
            examples.setdefault((key, ctx), (pr.get("name"), op))
for key in sorted(stats, key=str):
    print(key, "n=", sum(stats[key].values()))
    for ctx, c in stats[key].most_common(12):
        print("  ", ctx, c, examples[(key, ctx)])
