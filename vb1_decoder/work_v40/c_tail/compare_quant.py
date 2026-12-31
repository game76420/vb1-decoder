#!/usr/bin/env python3
"""v39 quant vs v40C quant 逐支對照（同 494 分母）。"""
import json, collections, sys
a=json.load(open(sys.argv[1] if len(sys.argv)>1 else '../../work_v39/quant_v39.json'))
b=json.load(open(sys.argv[2] if len(sys.argv)>2 else 'quant_v40.json'))
for k in ('all479','all494','blind39','main31','main31_VB2','main31_VB3','all494_VB1','all494_VB2','all494_VB3'):
 x,y=a['agg'][k],b['agg'][k]
 print(k, f"{x['restored']}/{x['statements']}={x['pct']}% desync{x['desyncs']}",
       '->', f"{y['restored']}/{y['statements']}={y['pct']}% desync{y['desyncs']}",
       'restored%+d stmt%+d'%(y['restored']-x['restored'],y['statements']-x['statements']))
ra=a['agg']['all494']['reasons']; rb=b['agg']['all494']['reasons']
print('reasons delta:')
for k in sorted(set(ra)|set(rb),key=lambda k:rb.get(k,0)-ra.get(k,0)):
 d=rb.get(k,0)-ra.get(k,0)
 if d: print(' ',k,ra.get(k,0),'->',rb.get(k,0),'%+d'%d)
ma={(s['name'],s['rel'],s['group']):s for s in a['samples']}
imp=[];reg=[];den=[]
for s in b['samples']:
 o=ma[(s['name'],s['rel'],s['group'])]
 dr=(s['restored'] or 0)-(o['restored'] or 0); ds=(s['statements'] or 0)-(o['statements'] or 0)
 if dr>0: imp.append((dr,s['name'],s['ver'],o['restored'],s['restored'],s['statements']))
 if dr<0: reg.append((dr,s['name'],s['ver'],o['restored'],s['restored'],s['statements']))
 if ds: den.append((ds,s['name'],o['statements'],s['statements']))
print('improved',len(imp),'regressed',len(reg),'denominator_changed',len(den))
print('top improved',sorted(imp,reverse=True)[:20])
print('regressed',reg)
print('denominator',den)
print('errors',len(b['errors']))
