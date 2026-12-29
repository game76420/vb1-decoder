#!/usr/bin/env python3
import pickle,collections,os,re
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'))
rows=pickle.load(open(os.path.join(ROOT,'work_v19/controls_after.pkl'),'rb'))
for target in ('FontMonster','DBLMATCH.EXE','InvestorsToolkit','VirtualElectronicScorebook','GroceryManager'):
 for r in rows:
  if r['sample']!=target: continue
  print('='*70,target,'VB',r['ver'],'forms',len(r['forms']))
  for f in r['forms']:
   ctrls=f['controls']
   drawn=[c for c in ctrls if c.get('geometry') and not c.get('menu') and (c.get('appearance') or {}).get('visible') is not False and not c.get('outside_form_full')]
   # overlap pairs non-direct-parent
   pairs=0
   for i,a in enumerate(drawn):
    for b in drawn[i+1:]:
     ga=a.get('geometry_abs') or a['geometry'];gb=b.get('geometry_abs') or b['geometry']
     ix=max(0,min(ga[0]+ga[2],gb[0]+gb[2])-max(ga[0],gb[0]));iy=max(0,min(ga[1]+ga[3],gb[1]+gb[3])-max(ga[1],gb[1]))
     if ix*iy>0.5*min(ga[2]*ga[3],gb[2]*gb[3]) and a.get('parent_name')!=b['name'] and b.get('parent_name')!=a['name']: pairs+=1
   if pairs==0: continue
   print(f" form {f.get('name')} geom={f.get('geometry')} controls={len(ctrls)} drawn={len(drawn)} overlap_pairs={pairs}")
   print('  classes',collections.Counter(c.get('class_name') for c in drawn).most_common())
   print('  parents',collections.Counter(c.get('parent_name') for c in drawn).most_common(15))
   # containers list
   for c in drawn:
       if c.get('class_name') in ('Frame','VBX:SSPanel','VBX:SSFrame','PictureBox','VBX:VideoSoftElastic','VBX:MhThreed'):
           print(f"   CONT {c['name']} {c.get('class_name')} geom={c.get('geometry_abs') or c['geometry']} parent={c.get('parent_name')} cap={c.get('caption')!r} vis={(c.get('appearance') or {}).get('visible')} vis_src={(c.get('appearance') or {}).get('visible_source')}")
   # sample controls first 30
   #for c in drawn[:30]: print('   ',c['name'],c.get('class_name'),c.get('geometry_abs') or c['geometry'],'p=',c.get('parent_name'),repr(c.get('caption'))[:40])
