# 由 quant_t3.json 產生跨樣本 Declare 型別轉移表（靜態證據彙整）
import json, collections
rows = json.load(open("quant_t3.json", encoding="utf-8"))
def normdll(d):
    d = (d or "").lower()
    for suf in (".exe", ".dll", "."):
        if d.endswith(suf):
            d = d[:-len(suf)]
    return d
def key(d):
    return (normdll(d.get("dll")), (d.get("name") or "").lower(), d.get("nargs"))
donors = collections.defaultdict(set); dsamp = collections.defaultdict(set)
for r in rows:
    for d in r.get("declares") or []:
        if d.get("signature_typed_complete") and d.get("nargs"):
            donors[key(d)].add(tuple((a["type"], a["byval"], a["width"]) for a in d["arg_types"]))
            dsamp[key(d)].add(r["name"])
CODE = {"Integer": "I", "Long": "L", "String": "S", "Any": "A",
        "Single": "F", "Double": "D", "Currency": "C"}
table = {}
for k, sigs in sorted(donors.items()):
    if len(sigs) != 1 or len(dsamp[k]) < 2:
        continue
    sig = next(iter(sigs))
    # Any 必 ByRef、其餘 ByVal 才入表（編碼前提）
    if any((t == "Any") == bool(bv) for t, bv, w in sig):
        continue
    table[f"{k[0]}|{k[1]}|{k[2]}"] = (
        ",".join(f"{CODE[t]}{w}" for t, bv, w in sig), len(dsamp[k]))
print("entries", len(table))
lines = []
items = sorted(table.items())
for i in range(0, len(items), 4):
    lines.append("    " + " ".join(
        f"{k!r}: {v!r}," for k, v in items[i:i + 4]))
open("transfer_table.py.txt", "w", encoding="utf-8").write("\n".join(lines) + "\n")
json.dump(table, open("transfer_table.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
