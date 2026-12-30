#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v34E 普查6：新增表單 TextBox 文法失敗與 picture payload 缺失明細。"""
import pickle, collections, sys
rows = pickle.load(open(sys.argv[1], 'rb'))
err = collections.Counter(); ex = []
picmeta = collections.Counter()
for r in rows:
    for f in r['forms']:
        for c in f['controls']:
            ge = c.get('geometry_evidence') or {}
            app = c.get('appearance') or {}
            if c.get('geometry') and ge.get('confidence') != '證實' \
                    and c.get('class_name') in ('TextBox', 'CheckBox',
                                                'FileListBox', 'Line',
                                                '未知類別'):
                err[(c.get('class_name'), app.get('parse_error'))] += 1
                if len(ex) < 25:
                    ex.append((r['sample'], f.get('name'),
                               c.get('class_name'), c.get('name'),
                               c.get('geometry'), app.get('parse_error'),
                               app.get('props')))
            for p in c.get('pictures') or []:
                if not p.get('sentinel') and \
                        not p.get('payload_present'):
                    picmeta[tuple(sorted(p.keys()))] += 1
                    if len(ex) < 40:
                        ex.append(('PIC', r['sample'], f.get('name'),
                                   c.get('class_name'), c.get('name'),
                                   {k: v for k, v in p.items()
                                    if k != 'payload'}))
print('ERR', err.most_common(20))
for e in ex:
    print(e)
print('PICMETA keys', picmeta)
