#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v34E 普查4：座標推定 22 例明細 + VBX 外觀殘項。只讀快取。"""
import pickle, collections, sys
rows = pickle.load(open(sys.argv[1], 'rb'))
for r in rows:
    for f in r['forms']:
        for c in f['controls']:
            ge = c.get('geometry_evidence') or {}
            if c.get('geometry') and ge.get('confidence') != '證實':
                app = c.get('appearance') or {}
                print(r['sample'], f.get('name'), c.get('class_name'),
                      c.get('name'), 'geom', c.get('geometry'),
                      'parse_ok', app.get('parse_ok'),
                      'err', app.get('parse_error'),
                      'props', app.get('props'),
                      'missing', c.get('missing'))
            if not c.get('geometry'):
                print('NOGEOM', r['sample'], f.get('name'),
                      c.get('class_name'), c.get('name'),
                      c.get('missing'))
