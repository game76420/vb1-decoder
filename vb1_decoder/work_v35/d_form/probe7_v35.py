#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v35D probe7: form appearance parse_fail 明細 (靜態快取)。"""
import collections, pickle, sys
rows = pickle.load(open(sys.argv[1], "rb"))
c = collections.Counter()
for r in rows:
    if r.get("error"):
        continue
    for f in r["forms"]:
        app = f.get("appearance") or {}
        if f.get("geometry") and app.get("back_color") is None \
                and app.get("back_color_default") is None:
            print(r["sample"], f.get("name"), "parse_ok", app.get("parse_ok"),
                  "err", app.get("parse_error"), "props", app.get("props"),
                  "conf", app.get("confidence"))
        if app.get("parse_ok") is False:
            c[(r["sample"], str(app.get("parse_error"))[:50])] += 1
print(c.most_common(20))
