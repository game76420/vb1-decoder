#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第二十二輪 C：下載全新盲測候選並 NE import 驗證（只靜態分析，絕不執行）。
VB1 單品稀少，另自 630-windows-3x-games 合輯未用內層 zip 批次試取；
VB2/VB3 用 archive.org VBRUN200/300 搜尋全新單品。"""
import hashlib, json, os, subprocess, sys, urllib.parse, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
import vb1_decoder as D  # noqa: E402

INNER630 = ("630-windows-3x-games", "630Windows3.0Games.zip")
# (預期版, 類別, 名稱, archive_id, 內層路徑 or None)
CANDS = [
    (1, "tool", "MixCase136", "win3_mixcs136", None),
    (1, "tool", "IconChoice12", "win31_festival_ICOCHZ12", None),
    # VB2
    (2, "game", "FoxFire13", "FF13W102", None),
    (2, "game", "FootSteps10", "win3_footst10", None),
    (2, "game", "BBox10", "win3_b_box10", None),
    (2, "app", "GroceryManager202", "GMW202_ZIP", None),
    (2, "app", "GradeBook201", "GB201_ZIP", None),
    (2, "app", "WinBond31a", "WBD31A_ZIP", None),
    (2, "app", "BaseballStats", "MEDLEY_SE190109", None),
    (2, "tool", "ViaPrint", "VIAPRINT_ZIP", None),
    (2, "tool", "WavSorter21", "WAIT21_ZIP", None),
    (2, "tool", "AutoWave", "AUTOWAV_ZIP", None),
    (2, "tool", "PrintSwitch13", "PSW13_ZIP", None),
    (2, "tool", "MouseKeyboard", "MEDLEY_SE130061", None),
    # VB3
    (3, "game", "Spades27", "SPADES_201708", None),
    (3, "game", "CardsMore25", "CARDSM25_ZIP", None),
    (3, "game", "Solitaire09", "win31_festival_SOLATR09", None),
    (3, "app", "Kidware210", "KID210_ZIP", None),
    (3, "app", "QuickStudy30", "QWK_STDY_ZIP", None),
    (3, "app", "GradeBook302", "GB302_ZIP", None),
    (3, "app", "CreditCardPlus12", "CCPLUS12_ZIP", None),
    (3, "tool", "Measures11", "MEASURES_ZIP", None),
    (3, "tool", "TiffMaker12", "TIFFMK12_ZIP", None),
    (3, "tool", "WebParse15", "WEBPAR15_ZIP", None),
    (3, "tool", "SafetyNet34", "SFTYNT34_ZIP", None),
    (3, "tool", "WinWhatWhere20", "WWW200_ZIP", None),
]

def sha(b): return hashlib.sha256(b).hexdigest()
def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()

def fetch_one(args, existing_hashes):
    ver, cat, name, aid, inner = args
    d = os.path.join(HERE, "samples", name)
    os.makedirs(os.path.join(d, "extracted"), exist_ok=True)
    rec = {"name": name, "category": cat, "expected_vb": ver,
           "archive_id": aid, "inner_path": inner, "exes": []}
    try:
        if inner:
            url = "https://archive.org/download/%s/%s" % (aid, urllib.parse.quote(inner))
            zname = inner.rsplit("/", 1)[-1]
        else:
            meta = json.loads(get("https://archive.org/metadata/" + aid))
            rec["title"] = (meta.get("metadata") or {}).get("title")
            zips = [f for f in meta.get("files", []) if f["name"].lower().endswith(".zip")]
            if not zips:
                raise RuntimeError("no zip: %s" % [f["name"] for f in meta.get("files", [])])
            zips.sort(key=lambda f: -int(f.get("size") or 0))
            zname = zips[0]["name"]
            url = "https://archive.org/download/%s/%s" % (aid, urllib.parse.quote(zname))
        rec["url"] = url; rec["zip"] = zname
        zp = os.path.join(d, zname)
        if not os.path.exists(zp):
            open(zp, "wb").write(get(url))
        data = open(zp, "rb").read()
        rec["zip_bytes"] = len(data); rec["zip_sha256"] = sha(data)
        rec["zip_path"] = os.path.relpath(zp, ROOT)
        try:
            z = zipfile.ZipFile(zp)
            for info in z.infolist():
                nm = info.filename.replace("\\", "/")
                if nm.endswith("/") or ".." in nm.split("/"):
                    continue
                dest = os.path.join(d, "extracted", nm)
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                if not os.path.exists(dest):
                    open(dest, "wb").write(z.read(info))
        except Exception as e:
            rec["unzip_fallback"] = str(e)
            subprocess.run(["unzip", "-o", "-q", zp, "-d", os.path.join(d, "extracted")],
                           check=False, timeout=120)
        for dp, _dn, fn in os.walk(os.path.join(d, "extracted")):
            for f in sorted(fn):
                if not f.lower().endswith((".exe", ".scr")):
                    continue
                p = os.path.join(dp, f); b = open(p, "rb").read(); h = sha(b)
                try:
                    v, rt = D.detect_vb_version_file(p)
                    imports = D.NEFile(b, f).imported_modules
                except Exception as e:
                    v, rt, imports = None, str(e), []
                rec["exes"].append({
                    "exe": os.path.relpath(p, os.path.join(d, "extracted")),
                    "exe_path": os.path.relpath(p, ROOT),
                    "bytes": len(b), "sha256": h, "vb_version": v,
                    "ne_import": rt, "imports": imports,
                    "already_in_corpus_hash": h in existing_hashes})
    except Exception as e:
        rec["error"] = "%s: %s" % (type(e).__name__, e)
    print(name, rec.get("error", ""),
          [(e["exe"], e["vb_version"], e["ne_import"], e["already_in_corpus_hash"]) for e in rec["exes"]],
          flush=True)
    return rec

def main():
    inv = json.load(open(os.path.join(HERE, "existing_inventory.json")))
    existing = set(inv["hashes"].keys())
    cands = list(CANDS)
    if "--630" in sys.argv:
        # 630 合輯：排除歷輪已用內層名，字母序等距抽樣試取 VB1
        listing = json.load(open(os.path.join(
            ROOT, "work_v20/d_blind/listing_630-windows-3x-games.json")))
        used_inner = set()
        import re as _re
        for dp, _dn, fn in os.walk(ROOT):
            if "work_v22" in dp: continue
            for f in fn:
                if f == "sources.json":
                    txt = open(os.path.join(dp, f), encoding="utf-8", errors="ignore").read()
                    used_inner.update(_re.findall(r'630Windows3\.0Games\.zip/([A-Za-z0-9_]+\.ZIP)', txt))
        names = [u.rsplit("/", 1)[-1] for u in listing]
        names = [n for n in names if n not in used_inner]
        start = int(sys.argv[sys.argv.index("--630") + 1])
        step = int(sys.argv[sys.argv.index("--630") + 2])
        count = int(sys.argv[sys.argv.index("--630") + 3])
        picked = names[start::step][:count]
        print("630 pool", len(names), "used_inner", sorted(used_inner), "picked", picked)
        for n in picked:
            cands.append((1, "game", "G630_" + n[:-4], INNER630[0], INNER630[1] + "/" + n))
    with ThreadPoolExecutor(max_workers=6) as ex:
        out = list(ex.map(lambda a: fetch_one(a, existing), cands))
    fn = "candidates_630.json" if "--630" in sys.argv else "candidates.json"
    json.dump(out, open(os.path.join(HERE, fn), "w"), ensure_ascii=False, indent=1)
    print("wrote", fn, len(out))

if __name__ == "__main__":
    main()
