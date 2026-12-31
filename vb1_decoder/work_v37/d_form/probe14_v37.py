#!/usr/bin/env python3
# v37 probe14: 長尾 parse_fail 控制項 props 值
import pickle
rows = pickle.load(open('rows_after.pkl', 'rb'))
WANT = {'VBX:MhInput', 'VBX:Mh3dCalendar', 'VBX:VBMsg',
        'VBX:VideoSoftIndexTab', 'VBX:vsPrinter', 'VBX:vsInForm',
        'VBX:MhTool', 'TextBox', 'Timer', 'VBX:MhSpread',
        'VBX:MHChart', 'VBX:VideoSoftAwk', 'VBX:CurTimeCtl'}
for r in rows:
    for f in r['forms']:
        for c in f['controls']:
            app = c.get('appearance') or {}
            if c.get('class_name') in WANT and not app.get('parse_ok'):
                print(r['sample'], f.get('name'), c.get('class_name'),
                      c.get('name'), app.get('parse_error'),
                      'geom', c.get('geometry'), 'props', app.get('props'))
