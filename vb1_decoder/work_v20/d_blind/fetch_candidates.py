#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第二十輪 D：下載全新盲測候選並 NE import 驗證（只靜態分析，絕不執行）。
來源 archive.org 單品 *_ZIP / win3_*，VB1 另含 630-windows-3x-games
合輯 zip 內的個別遊戲 zip（IA zip 內檔直連）。"""
import hashlib, json, os, subprocess, sys, urllib.parse, urllib.request, zipfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
import vb1_decoder as D  # noqa: E402

INNER630 = ("630-windows-3x-games", "630Windows3.0Games.zip")
# (預期版, 類別, 名稱, archive_id, 內層路徑 or None=單品最大 zip)
CANDS = [
    # VB1
    (1, "game", "CodeBreaker", *INNER630[:1], INNER630[1] + "/CODEBRA.ZIP"),
    (1, "game", "NCC1701", "NCC1701_1020", None),
    (1, "game", "Tang", "630-windows-3x-games", INNER630[1] + "/TANG.ZIP"),
    (1, "game", "WinSimon", "630-windows-3x-games", INNER630[1] + "/WSIMON.ZIP"),
    (1, "game", "FlipOut30", "630-windows-3x-games", INNER630[1] + "/FLPOUT30.ZIP"),
    (1, "game", "MemoryGame", "630-windows-3x-games", INNER630[1] + "/MEMGM10.ZIP"),
    (1, "game", "MissileMaster", "630-windows-3x-games", INNER630[1] + "/MISSMAST.ZIP"),
    (1, "game", "PatienceSolitaire", "630-windows-3x-games", INNER630[1] + "/PATSOL.ZIP"),
    (1, "game", "WinWumpus", "630-windows-3x-games", INNER630[1] + "/WWUMP_10.ZIP"),
    (1, "tool", "DialWord", "win31_festival_DIALWORD", None),
    (1, "app", "InContact", "INCT100_ZIP", None),
    (1, "app", "DayCross", "DAYCROSS_ZIP", None),
    (1, "tool", "WinEKG", "WINEKG21_ZIP", None),
    (1, "app", "Winvelope41", "WNVEL41_ZIP", None),
    # VB2
    (2, "game", "Nails", "win3_nails", None),
    (2, "game", "Parsec", "win3_parsecnd", None),
    (2, "game", "HomersDoe", "win3_homrdoe_", None),
    (2, "app", "CatsCount", "win3_catcnt10", None),
    (2, "app", "WinFin25", "win3_winfin25", None),
    (2, "app", "WealthPartner", "win3_wealth11", None),
    (2, "app", "NorskTranslator", "NORSK_ZIP", None),
    (2, "app", "SoundStage", "SNDSTAG1_ZIP", None),
    (2, "tool", "WizFormat", "WIZFMT30_ZIP", None),
    (2, "tool", "OkFont", "OKFONT", None),
    (2, "tool", "ScrollVB", "SCROLVB_ZIP", None),
    (2, "tool", "Pcx2Bmp", "PCX2BMP_ZIP", None),
    (2, "tool", "Cloner", "CLONER_ZIP", None),
    (2, "tool", "PrintVB", "PRVB13C_ZIP", None),
    # VB3
    (3, "game", "WordsearchMania", "WSRCH113", None),
    (3, "game", "MegaJatsy", "JATZY", None),
    (3, "game", "TwoHandedSpades", "HSPAD", None),
    (3, "game", "WordGrid", "GTIWRD21", None),
    (3, "app", "Notebook23", "NOTEBK23_ZIP", None),
    (3, "app", "BudgetMaker", "BUDMKR1B_ZIP", None),
    (3, "app", "ZipCodeBook", "ZCB32_ZIP", None),
    (3, "app", "HebrewCalendar", "HBCL75A_ZIP", None),
    (3, "tool", "CripForWindows", "CRIPWIN2_ZIP", None),
    (3, "tool", "WinKillr", "KILLR_11_ZIP", None),
    (3, "tool", "CtDiskCopy", "CTDISK12_ZIP", None),
    (3, "tool", "PrintersApprentice", "PA58_ZIP", None),
    (3, "tool", "AsciiConvert", "ASCIIC13_ZIP", None),
    (3, "tool", "VbIconBrowser", "ICONB220_ZIP", None),
]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def main():
    inv = json.load(open(os.path.join(HERE, "existing_inventory.json")))
    existing_hashes = set(inv["hashes"].keys())
    out = []
    for ver, cat, name, aid, inner in CANDS:
        d = os.path.join(HERE, "samples", name)
        os.makedirs(os.path.join(d, "extracted"), exist_ok=True)
        rec = {"name": name, "category": cat, "expected_vb": ver,
               "archive_id": aid, "inner_path": inner, "exes": []}
        try:
            if inner:
                url = ("https://archive.org/download/%s/%s"
                       % (aid, urllib.parse.quote(inner)))
                zname = inner.rsplit("/", 1)[-1]
            else:
                meta = json.loads(get(
                    "https://archive.org/metadata/" + aid))
                rec["title"] = (meta.get("metadata") or {}).get("title")
                zips = [f for f in meta.get("files", [])
                        if f["name"].lower().endswith(".zip")]
                if not zips:
                    raise RuntimeError("no zip in item: %s"
                                       % [f["name"] for f in
                                          meta.get("files", [])])
                zips.sort(key=lambda f: -int(f.get("size") or 0))
                zname = zips[0]["name"]
                url = ("https://archive.org/download/%s/%s"
                       % (aid, urllib.parse.quote(zname)))
            rec["url"] = url
            rec["zip"] = zname
            zp = os.path.join(d, zname)
            if not os.path.exists(zp):
                print("dl", name, url, flush=True)
                open(zp, "wb").write(get(url))
            data = open(zp, "rb").read()
            rec["zip_bytes"] = len(data)
            rec["zip_sha256"] = sha(data)
            rec["zip_path"] = os.path.relpath(zp, ROOT)
            # 解壓（zip slip 防護；implode 等 zipfile 不支援時退 unzip）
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
                subprocess.run(["unzip", "-o", "-q", zp, "-d",
                                os.path.join(d, "extracted")],
                               check=False, timeout=120)
            for dp, _dn, fn in os.walk(os.path.join(d, "extracted")):
                for f in sorted(fn):
                    if not f.lower().endswith(".exe"):
                        continue
                    p = os.path.join(dp, f)
                    b = open(p, "rb").read()
                    h = sha(b)
                    try:
                        v, rt = D.detect_vb_version_file(p)
                        ne = D.NEFile(b, f)
                        imports = ne.imported_modules
                    except Exception as e:
                        v, rt, imports = None, str(e), []
                    rec["exes"].append({
                        "exe": os.path.relpath(
                            p, os.path.join(d, "extracted")),
                        "exe_path": os.path.relpath(p, ROOT),
                        "bytes": len(b), "sha256": h,
                        "vb_version": v, "ne_import": rt,
                        "imports": imports,
                        "already_in_corpus_hash": h in existing_hashes})
        except Exception as e:
            rec["error"] = "%s: %s" % (type(e).__name__, e)
        out.append(rec)
        print(name, rec.get("error", ""),
              [(e["exe"], e["vb_version"], e["ne_import"],
                e["already_in_corpus_hash"]) for e in rec["exes"]],
              flush=True)
    json.dump(out, open(os.path.join(HERE, "candidates.json"), "w"),
              ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
