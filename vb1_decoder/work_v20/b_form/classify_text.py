#!/usr/bin/env python3
import pickle,collections,os,sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'));sys.path.insert(0,os.path.join(ROOT,'work_v17/audit'));sys.path.insert(0,os.path.join(ROOT,'work_v19'))
from audit_visual import text_width_px
from stats_v19 import wrap_lines,WRAP_CLASSES
rows=pickle.load(open(os.path.join(ROOT,'work_v19/controls_after.pkl'),'rb'))
# replicate stats, collect overflow_wrap cases; also hidden-ancestor subset
cases=[];shown=0
for r in rows:
 for f in r['forms']:
  ctrls=f['controls'];byname={}
  for c in ctrls: byname.setdefault(c['name'],c)
  def hidden_anc(c):
      cur=c;seen=set()
      for _ in range(15):
          pp=cur.get('parent_pos');pn=cur.get('parent_name');nxt=None
          if pp is not None and 0<=pp<len(ctrls): nxt=ctrls[pp]
          elif pn and pn in byname: nxt=byname[pn]
          if nxt is None or id(nxt) in seen: break
          seen.add(id(nxt))
          if (nxt.get('appearance') or {}).get('visible') is False: return True
          cur=nxt
      return False
  for ctl in ctrls:
   g=ctl.get('geometry')
   if not g or ctl.get('menu'): continue
   app=ctl.get('appearance') or {}
   if app.get('visible') is False or ctl.get('outside_form_full'): continue
   cap=(ctl.get('caption') or '').replace('&','')
   if not cap: continue
   shown+=1
   ag=ctl.get('geometry_abs') or g
   fd=app.get('font');size=fd['size'] if fd else 8.25;px=size*20/15.0;bold=bool(fd and fd.get('bold'))
   wpx=text_width_px(cap,px,bold);width_px=ag[2]/15.0;height_px=ag[3]/15.0
   cls=ctl.get('class_name') or ''
   eff_w=max(width_px-px,1) if cls in ('CheckBox','OptionButton','VBX:SSCheck','VBX:SSOption') else width_px
   over=False;lines=None
   if cls in WRAP_CLASSES:
       lines=wrap_lines(cap,px,bold,eff_w)
       over=lines*px*1.25>height_px+px*0.3
   elif wpx>eff_w: over=True
   if over:
       cases.append(dict(sample=r['sample'],ver=r['ver'],form=f.get('name'),name=ctl['name'],cls=cls,cap=cap,geom=ag,font=fd,ratio=wpx/eff_w,lines=lines,h_ratio=(lines*px*1.25/height_px if lines else None),hidden_anc=hidden_anc(ctl),parent=ctl.get('parent_name')))
print('shown',shown,'overflow_wrap',len(cases),'hidden_anc among them',sum(c['hidden_anc'] for c in cases))
print('by class',collections.Counter(c['cls'] for c in cases).most_common())
print('by sample',collections.Counter(c['sample'] for c in cases).most_common(15))
print('font parsed?',collections.Counter(bool(c['font']) for c in cases),'font names',collections.Counter((c['font'] or {}).get('name') for c in cases).most_common(10))
print('ratio buckets',collections.Counter('1.0-1.1' if c['ratio']<1.1 else '1.1-1.3' if c['ratio']<1.3 else '1.3-2' if c['ratio']<2 else '>2' for c in cases))
# GUI actual drawing: which classes wrap in GUI _wrap_clip vs single-line clip?
for c in sorted(cases,key=lambda x:x['ratio'])[:15]:
    print(f" MARGINAL {c['sample']} {c['form']} {c['name']}({c['cls']}) cap={c['cap']!r} geom={c['geom']} font={c['font']} ratio={c['ratio']:.3f} lines={c['lines']}")
for c in sorted(cases,key=lambda x:-x['ratio'])[:20]:
    print(f" SEVERE {c['sample']} {c['form']} {c['name']}({c['cls']}) cap={c['cap']!r} geom={c['geom']} font={c['font']} ratio={c['ratio']:.2f} lines={c['lines']} hidden_anc={c['hidden_anc']}")
# sensitivity: char_factor scale needed to clear marginal cases (non-wrap)
for scale in (0.95,0.90,0.86,0.80):
    n=sum(1 for c in cases if c['cls'] not in WRAP_CLASSES and c['ratio']*scale>1)
    print(f' nonwrap overflow if text width x{scale}: {n} (of {sum(1 for c in cases if c["cls"] not in WRAP_CLASSES)})')
# height model sensitivity for wrap classes: line height 1.25px assumption vs 1.0/1.15
for lh in (1.25,1.15,1.0):
    n=0
    for c in cases:
        if c['cls'] in WRAP_CLASSES and c['lines']:
            px=((c['font'] or {}).get('size') or 8.25)*20/15
            if c['lines']*px*lh>c['geom'][3]/15+px*0.3: n+=1
    print(f' wrap overflow if lineheight={lh}: {n}')
import json;json.dump(cases,open(os.path.join(os.path.dirname(__file__),'text_overflow_cases.json'),'w'),ensure_ascii=False,indent=1,default=str)
