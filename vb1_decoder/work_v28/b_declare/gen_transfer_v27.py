# v27 B 路：產生統一 Declare 型別轉移表（四層來源，皆推定層）
# A: VB2/VB3 語料 >=2 donor 樣本呼叫端證據唯一簽名（v26 既有 98 條）
# B: VB2/VB3 語料單 donor 樣本呼叫端證據唯一簽名
# C: VB1 語料 Declare 記錄真型別（alias/匯出名鍵，唯一簽名）
# D: Win16 API 標準 VB 宣告（API Viewer 慣例，手寫表，來源標記，
#    未實測；僅補 A/B/C 未覆蓋鍵）
# 衝突鍵（同鍵多簽名）一律不入表。用法:
#   python3 gen_transfer_v27.py <quant_v26.json> <vb1_table.json>
import collections, json, sys
WIDTH = {"Integer": 2, "Long": 4, "Single": 4, "Double": 8,
         "Currency": 8, "String": 4, "Any": 4}
CODE = {"Integer": "I", "Long": "L", "String": "S", "Any": "A",
        "Single": "F", "Double": "D", "Currency": "C"}
def normdll(d):
    d = (d or "").lower()
    for suf in (".exe", ".dll", ".drv", ".vbx", "."):
        if d.endswith(suf):
            d = d[:-len(suf)]; break
    return d
def encode(sig):
    out = []
    for t, bv in sig:
        if t.startswith("UDT:"):
            out.append(f"U:{t[4:]}4")
        else:
            c = CODE[t]
            if not bv and c != "A":
                c = c.lower()
            out.append(f"{c}{WIDTH[t]}")
    return ",".join(out)
# D 層：Win16 API 標準 VB 宣告（API Viewer 慣例）。型別碼同上，
# UDT:<名> 為 ByRef UDT（寬 4）。僅列標準宣告把握高者；
# 宣告變體常見者（SendMessage lParam 等）採標準形並於報告揭露。
WINAPI_D = {
 "user|sendmessage|4": [("Integer",1),("Integer",1),("Integer",1),("Long",1)],
 "user|winhelp|4": [("Integer",1),("String",1),("Integer",1),("Long",1)],
 "kernel|getprivateprofilestring|6": [("String",1)]*4+[("Integer",1),("String",1)],
 "kernel|getprofilestring|5": [("String",1)]*4+[("Integer",1)],
 "kernel|writeprivateprofilestring|4": [("String",1)]*4,
 "kernel|writeprofilestring|3": [("String",1)]*3,
 "gdi|gettextmetrics|2": [("Integer",1),("UDT:TEXTMETRIC",0)],
 "user|getcursorpos|1": [("UDT:POINTAPI",0)],
 "user|intersectrect|3": [("UDT:RECT",0)]*3,
 "user|unionrect|3": [("UDT:RECT",0)]*3,
 "user|copyrect|2": [("UDT:RECT",0)]*2,
 "user|equalrect|2": [("UDT:RECT",0)]*2,
 "user|inflaterect|3": [("UDT:RECT",0),("Integer",1),("Integer",1)],
 "user|offsetrect|3": [("UDT:RECT",0),("Integer",1),("Integer",1)],
 "user|isrectempty|1": [("UDT:RECT",0)],
 "user|setrect|5": [("UDT:RECT",0)]+[("Integer",1)]*4,
 "user|invertrect|2": [("Integer",1),("UDT:RECT",0)],
 "user|drawfocusrect|2": [("Integer",1),("UDT:RECT",0)],
 "user|fillrect|3": [("Integer",1),("UDT:RECT",0),("Integer",1)],
 "user|adjustwindowrect|3": [("UDT:RECT",0),("Long",1),("Integer",1)],
 "gdi|getnearestcolor|2": [("Integer",1),("Long",1)],
 "gdi|createfontindirect|1": [("UDT:LOGFONT",0)],
 "commdlg|choosecolor|1": [("UDT:CHOOSECOLOR",0)],
 "commdlg|getopenfilename|1": [("UDT:OPENFILENAME",0)],
 "commdlg|getsavefilename|1": [("UDT:OPENFILENAME",0)],
 "kernel|openfile|3": [("String",1),("UDT:OFSTRUCT",0),("Integer",1)],
 "gdi|polygon|3": [("Integer",1),("UDT:POINTAPI",0),("Integer",1)],
 "gdi|createpolygonrgn|3": [("UDT:POINTAPI",0),("Integer",1),("Integer",1)],
 "gdi|fillrgn|3": [("Integer",1)]*3,
 "gdi|framergn|5": [("Integer",1)]*5,
 "gdi|offsetrgn|3": [("Integer",1)]*3,
 "gdi|ptinregion|3": [("Integer",1)]*3,
 "user|getcommstate|2": [("Integer",1),("UDT:DCB",0)],
 "user|setcommstate|1": [("UDT:DCB",0)],
 "user|buildcommdcb|2": [("String",1),("UDT:DCB",0)],
 "user|enablecommnotification|4": [("Integer",1)]*4,
 "user|getcommerror|2": [("Integer",1),("UDT:COMSTAT",0)],
 "user|setcommbreak|1": [("Integer",1)],
 "user|getmessage|4": [("UDT:MSG",0),("Integer",1),("Integer",1),("Integer",1)],
 "kernel|globalcompact|1": [("Long",1)],
 "user|hidecaret|1": [("Integer",1)],
 "user|showcaret|1": [("Integer",1)],
 "user|ansinext|1": [("String",1)],
 "kernel|lstrcmpi|2": [("String",1),("String",1)],
 "gdi|gettextalign|1": [("Integer",1)],
 "mmsystem|mcisendstring|4": [("String",1),("String",1),("Integer",1),("Integer",1)],
 "kernel|_lclose|1": [("Integer",1)],
 "user|systemparametersinfo|4": [("Integer",1),("Long",1),("Any",0),("Integer",1)],
 "user|postquitmessage|1": [("Integer",1)],
 # 零引數（nargs=0）
 "kernel|getversion|0": [], "kernel|getwinflags|0": [],
 "user|getactivewindow|0": [], "user|gettickcount|0": [],
 "user|getfocus|0": [], "mmsystem|waveoutgetnumdevs|0": [],
 "kernel|getdosenvironment|0": [], "kernel|getnumtasks|0": [],
 "user|getdoubleclicktime|0": [], "user|getdesktopwindow|0": [],
}
def main():
    rows = json.load(open(sys.argv[1], encoding="utf-8"))
    vb1 = json.load(open(sys.argv[2], encoding="utf-8"))
    donors = collections.defaultdict(set); dsamp = collections.defaultdict(set)
    for r in rows:
        for d in r.get("declares") or []:
            if d.get("signature_typed_complete") and d.get("nargs"):
                k = f"{normdll(d.get('dll'))}|{(d.get('name') or '').lower()}|{d['nargs']}"
                donors[k].add(tuple((a["type"], a["byval"]) for a in d["arg_types"]))
                dsamp[k].add(r["name"])
    table = {}  # key -> (spec, donors, source)
    stats = collections.Counter()
    for k, sigs in sorted(donors.items()):
        if len(sigs) != 1:
            stats["conflict_excluded"] += 1; continue
        src = "A" if len(dsamp[k]) >= 2 else "B"
        table[k] = (encode(next(iter(sigs))), len(dsamp[k]), src)
        stats[src] += 1
    for k, v in sorted(vb1.items()):
        if k in table:
            stats["C_overlap_skip"] += 1; continue
        sig = [tuple(x) for x in v["sig"]]
        table[k] = (encode(sig), len(v["samples"]), "C")
        stats["C"] += 1
    for k, sig in sorted(WINAPI_D.items()):
        if k in table:
            stats["D_overlap_skip"] += 1; continue
        table[k] = (encode(sig), 0, "D")
        stats["D"] += 1
    print("stats", dict(stats), "total", len(table))
    lines = []
    items = sorted(table.items())
    for i in range(0, len(items), 3):
        lines.append("    " + " ".join(f"{k!r}: {v!r}," for k, v in items[i:i+3]))
    open("transfer_table_v27.py.txt", "w", encoding="utf-8").write("\n".join(lines) + "\n")
    json.dump(table, open("transfer_table_v27.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
if __name__ == "__main__":
    main()
