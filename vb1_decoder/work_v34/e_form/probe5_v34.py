#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v34E 普查5：v33 新增表單（0x80 型）與 picture/coord 殘項來源。
對照 v32 rows_after 與 v34 rows_before。只讀快取。"""
import pickle, collections, sys
old = pickle.load(open(sys.argv[1], 'rb'))
new = pickle.load(open(sys.argv[2], 'rb'))
oldmap = {r['sample']: r for r in old}
for r in new:
    o = oldmap.get(r['sample'])
    if o and len(r['forms']) != len(o['forms']):
        print('FORMS', r['sample'], len(o['forms']), '->',
              len(r['forms']),
              [f.get('name') for f in r['forms']
               if f.get('name') not in
               {x.get('name') for x in o['forms']}])
# picture unresolved 明細
pic = collections.Counter(); picex = []
coord = collections.Counter(); border = collections.Counter()
color = collections.Counter()
for r in new:
    for f in r['forms']:
        for p in f.get('pictures') or []:
            if p.get('sentinel'):
                continue
            if not (p.get('payload_present') and p.get('decode_ok')):
                pic[('form', p.get('prop'), p.get('payload_present'),
                     p.get('decode_ok'), p.get('decode_partial'))] += 1
                if len(picex) < 15:
                    picex.append((r['sample'], f.get('name'), 'form',
                                  p.get('prop'), p.get('width'),
                                  p.get('height'),
                                  p.get('payload_present'),
                                  p.get('decode_ok')))
        for c in f['controls']:
            cls = c.get('class_name') or ''
            ge = c.get('geometry_evidence') or {}
            if c.get('geometry') and ge.get('confidence') != '證實':
                coord[cls] += 1
            for p in c.get('pictures') or []:
                if p.get('sentinel'):
                    continue
                if not (p.get('payload_present')
                        and p.get('decode_ok')):
                    pic[(cls, p.get('prop'),
                         p.get('payload_present'),
                         p.get('decode_ok'))] += 1
                    if len(picex) < 30:
                        picex.append((r['sample'], f.get('name'), cls,
                                      c.get('name'), p.get('prop'),
                                      p.get('width'), p.get('height'),
                                      p.get('payload_present'),
                                      p.get('decode_ok'),
                                      bool(c.get('geometry'))))
print('PIC not payload/decode', pic.most_common(20))
for e in picex:
    print(' picex', e)
print('COORD inferred by cls', coord.most_common(20),
      sum(coord.values()))
