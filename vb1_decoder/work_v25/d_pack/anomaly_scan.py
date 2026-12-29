# -*- coding: utf-8 -*-
"""匯出異常掃描：重複設計屬性、控制字元、Font GUID、PicBtn 圖片名。
用法: anomaly_scan.py <exports_dir> [...]"""
import collections
import os
import re
import sys


def scan(root):
    dup = collections.Counter()
    dup_total = 0
    control = 0
    font_total = font_guid = 0
    picbtn_picture = picbtn_picup = picbtn_picdown = 0
    projects = 0
    for name in sorted(os.listdir(root)):
        pdir = os.path.join(root, name)
        if not os.path.isdir(pdir):
            continue
        projects += 1
        for fn in sorted(os.listdir(pdir)):
            if not fn.lower().endswith(".frm"):
                continue
            data = open(os.path.join(pdir, fn), "rb").read()
            control += sum(1 for b in data
                           if b < 32 and b not in (9, 10, 13))
            text = data.decode("latin1")
            stack = []
            for ln in text.splitlines():
                s = ln.strip()
                m = re.match(r"Begin\s+(\S+)\s+(\S+)$", s)
                if m:
                    stack.append((m.group(1), set()))
                    continue
                if s.startswith("BeginProperty"):
                    parts = s.split()
                    if len(parts) > 1 and parts[1] == "Font":
                        font_total += 1
                        if "0BE35203" in s.upper():
                            font_guid += 1
                    stack.append(("BeginProperty", set()))
                    continue
                if s in ("End", "EndProperty"):
                    if stack:
                        stack.pop()
                    continue
                m = re.match(r"([A-Za-z_]\w*)\s*=", s)
                if m and stack:
                    prop = m.group(1)
                    if prop in stack[-1][1]:
                        dup[prop] += 1
                        dup_total += 1
                    stack[-1][1].add(prop)
                    if stack[-1][0] == "PicBtn":
                        if prop == "Picture":
                            picbtn_picture += 1
                        elif prop == "PicUp":
                            picbtn_picup += 1
                        elif prop == "PicDown":
                            picbtn_picdown += 1
    return {"projects": projects, "duplicate_total": dup_total,
            "duplicate_by_prop": dict(dup.most_common(12)),
            "control_chars": control,
            "font_blocks": font_total, "font_guid": font_guid,
            "picbtn_Picture": picbtn_picture,
            "picbtn_PicUp": picbtn_picup,
            "picbtn_PicDown": picbtn_picdown}


if __name__ == "__main__":
    for root in sys.argv[1:]:
        print(root, scan(root))
