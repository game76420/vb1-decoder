#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v22 B：新 VBX 類別（v20 盲測引入）MODEL pprops 盤點找 EV 槽。
只靜態分析 VBX/DLL，絕不執行。沿用 work_v19 research_vbx_model.find_models，
並放寬 PROPINFO 名稱驗證（v20 教訓：名稱可為空白/子字串）做第二遍。"""
import collections, hashlib, os, re, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "work_v19"))
import vb1_decoder as D
from research_vbx_model import find_models, strings_in, COMMON

# v21 未對映 EV 的類別（_FP_EV_MAP ∪ _FP_EV_NO_PROP 之外，126 支普查）
TARGETS = {"ctCHECK","ctTIPS","SpinButton","MListBox","BL3DPush","AniPushButton",
           "PicBtn","Editor","BLCtl3D","BLFormEx","CommDlg","MsgHook","DBTTip",
           "Ctl3D","vsViewPort","VBIO","TxtWnd"}

def parse_pprops_loose(d, pp, strings):
    if not (0 < pp < len(d) - 4): return None
    out = []
    for k in range(200):
        if pp + 2*k + 2 > len(d): return None
        v = struct.unpack_from("<H", d, pp + 2*k)[0]
        if v == 0: return out if len(out) >= 4 else None
        if v >= 0xFF00:
            code = v - 0x10000
            if code < -80: return None
            out.append((k, COMMON.get(code, "common%d" % code)))
        elif v + 2 <= len(d):
            np = struct.unpack_from("<H", d, v)[0]
            name = strings.get(np)
            # 放寬：名稱可缺/空白/子字串，仍記 pid 佔位
            out.append((k, name if name and re.fullmatch(r"\(?[A-Za-z][\w ]*\)?", name) else f"<unnamed@{np:#x}>"))
        else:
            return None
    return None

def find_models_loose(path):
    data = open(path, "rb").read()
    try: ne = D.NEFile(data)
    except Exception: return []
    if not (1 <= ne.autodata <= len(ne.segments)): return []
    d = ne.segment_bytes(ne.segments[ne.autodata-1]); strings = strings_in(d)
    best = {}
    for off in range(0, len(d)-10):  # v22: MODEL 可奇數偏移（CTTIPS off=359）
        defname_ptr, class_ptr, parent_ptr, pp, pe = struct.unpack_from("<5H", d, off)
        cls = strings.get(class_ptr)
        if not cls or not re.fullmatch(r"[A-Za-z][\w]*", cls): continue
        if defname_ptr and defname_ptr not in strings: continue
        if parent_ptr and parent_ptr not in strings: continue
        props = parse_pprops_loose(d, pp, strings)
        if not props: continue
        # 至少含一個共通代碼或具名 prop 才採（防隨機陣列）
        named = sum(1 for _, n in props if not n.startswith("<"))
        if named < 3: continue
        if cls not in best or len(props) > len(best[cls]["props"]):
            best[cls] = {"class": cls, "defname": strings.get(defname_ptr),
                         "parent": strings.get(parent_ptr), "props": props,
                         "model_off": off}
    return list(best.values())

if __name__ == "__main__":
    files = {}
    for base, dirs, fns in os.walk(ROOT):
        if "work_v22" in base: continue
        for fn in fns:
            if fn.lower().endswith((".vbx", ".dll")):
                p = os.path.join(base, fn)
                try: h = hashlib.sha256(open(p, "rb").read()).hexdigest()
                except OSError: continue
                files.setdefault(h, []).append(os.path.relpath(p, ROOT))
    print("unique vbx/dll:", len(files))
    found = collections.defaultdict(list)
    for h, paths in sorted(files.items(), key=lambda kv: kv[1][0]):
        p = os.path.join(ROOT, paths[0])
        for m in find_models_loose(p):
            if m["class"] in TARGETS:
                ev = {n: pid for pid, n in m["props"] if n in ("Enabled", "Visible")}
                found[m["class"]].append((paths[0], len(paths), m, ev))
    for cls in sorted(TARGETS):
        rows = found.get(cls, [])
        print(f"\n== {cls}: {len(rows)} MODEL 變體 ==")
        seen = set()
        for path, ncopy, m, ev in rows:
            key = tuple(m["props"])
            print(f"  {path} copies={ncopy} defname={m['defname']} parent={m['parent']} "
                  f"nprops={len(m['props'])} EV={ev} dup={key in seen}")
            seen.add(key)
            print("   props:", m["props"])
    # TxtWnd 全語料字串搜尋（靜態）
    print("\n== TxtWnd/termwindow 字串搜尋（vbx/dll/exe 檔名與內容）==")
    for base, dirs, fns in os.walk(ROOT):
        if "work_v22" in base: continue
        for fn in fns:
            if "txtwnd" in fn.lower() or "termwind" in fn.lower():
                print("  filename:", os.path.relpath(os.path.join(base, fn), ROOT))
