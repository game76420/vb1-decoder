# v27 B 路：蒐集 VB1 Declare 真名/真型別/Alias（靜態分析不執行）
# 用法: python3 collect_vb1.py <decoder.py> <out.json>
import collections, importlib.util, json, os, sys
from multiprocessing import Pool
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v22")); sys.path.insert(0, os.path.join(ROOT, "work_v19", "b")); sys.path.insert(0, os.path.join(ROOT, "work_v21"))
from collect147 import plan147
import collect as C
DEC = None
def load(p):
    s = importlib.util.spec_from_file_location("dec", p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def init(p):
    global DEC; DEC = load(p)
def one(item):
    name, rel, ver, grp = item
    if ver != 1: return None
    exe = os.path.join(ROOT, rel); rt = os.path.join(ROOT, C.RT[ver])
    try:
        r = DEC.analyze(exe, rt)
    except Exception as e:
        return dict(name=name, ver=ver, group=grp, error=repr(e), declares=[])
    decls = []
    for m in r.get("modules", []):
        for d in m.get("declares") or []:
            d = dict(d); d["_module"] = m.get("name"); decls.append(d)
    return dict(name=name, ver=ver, group=grp, declares=decls)
if __name__ == "__main__":
    dec = os.path.abspath(sys.argv[1]); out = sys.argv[2]
    items = [x for x in plan147() if x[2] == 1]; print("items", len(items), flush=True)
    with Pool(4, initializer=init, initargs=(dec,)) as p:
        rows = [r for r in p.imap_unordered(one, items) if r]
    json.dump(rows, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    decls = [d for r in rows for d in r["declares"]]
    print("samples", len(rows), "errors", [r["name"] for r in rows if "error" in r])
    print("declares", len(decls), "alias", sum(1 for d in decls if d.get("alias")),
          "dll", collections.Counter((d.get("dll") or "").lower() for d in decls).most_common(15))
