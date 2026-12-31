#!/usr/bin/env python3
"""v39-D: 未完整 40 支本體/呼叫端/Declare 轉傳盤點 (靜態)。
輸出每支: insns 數、mnemonic 摘要、signature 全欄、pseudo 前幾行。
另: Grocery 7 支 Declare 轉傳目標與 donor 型別; Spades 3 支呼叫端。"""
import collections, importlib.util, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
s = importlib.util.spec_from_file_location("dec", os.path.join(HERE, "backup_v38_decoder.py"))
D = importlib.util.module_from_spec(s); s.loader.exec_module(D)
RT = {2: "work_v6/runtime/VBRUN200.DLL", 3: "work_v6/runtime/VBRUN300.DLL"}
SAMPLES = {
    "CardsMore25": ("work_v22/c_blind/samples/CardsMore25/extracted/CARDS.EXE", 3),
    "FootBall10": ("work_v22/c_blind/samples/FootSteps10/extracted/FOOTBALL.EXE", 2),
    "GroceryManager202": ("work_v22/c_blind/samples/GroceryManager202/extracted/GMW.EXE", 2),
    "Spades27": ("work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE", 3),
    "HANGEM.EXE": ("work_v6/samples/vb2/hangem/HANGEM.EXE", 2),
    "AMAZONS.EXE": ("work_v6/samples/vb3/game-of-the-amazons/AMAZONS.EXE", 3),
}
want = sys.argv[1:] or list(SAMPLES)
q = json.load(open(os.path.join(HERE, "quant_before.json")))
inc = {(p["sample"], p["name"]) for p in q["incomplete"]}
out = {}
for name in want:
    rel, ver = SAMPLES[name]
    r = D.analyze(os.path.join(ROOT, rel), os.path.join(ROOT, RT[ver]))
    rows = []
    for m in r.get("modules", []):
        for p in m.get("procs", []):
            if (name, p.get("name")) not in inc:
                continue
            ins = p.get("instructions") or []
            rows.append(dict(
                mod=m.get("name"), seg=m.get("segment"), name=p.get("name"),
                event=p.get("event"), n_insns=len(ins),
                mn=dict(collections.Counter(i.get("mnemonic") for i in ins)),
                insns=[(i.get("mnemonic"), i.get("operands")) for i in ins][:60],
                signature=p.get("signature"),
                descriptor=p.get("descriptor"),
                pseudo=(p.get("pseudo") or p.get("pseudo_basic") or "")[:800]
                if isinstance(p.get("pseudo") or p.get("pseudo_basic"), str) else None,
                keys=sorted(p.keys())))
            print(name, p.get("name"), "insns", len(ins),
                  dict(collections.Counter(i.get("mnemonic") for i in ins)))
            print("   sig", json.dumps(p.get("signature"), ensure_ascii=False, default=str)[:600])
    out[name] = dict(rows=rows, declares=r.get("declares"))
    if name == "GroceryManager202":
        for d in r.get("declares") or []:
            print("DECLARE", d.get("dll"), d.get("name"), "nargs", d.get("nargs"),
                  "calls", d.get("call_sites"), "ret", d.get("return_type"),
                  "typed", d.get("signature_typed_complete"),
                  "transfer", d.get("signature_typed_complete_transfer"),
                  "src", d.get("transfer_source"),
                  "arg_types", [(a.get("type"), a.get("byval"), a.get("grade"))
                                for a in d.get("arg_types", [])])
json.dump(out, open(os.path.join(HERE, "orphans.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1, default=str)
print("written orphans.json")
