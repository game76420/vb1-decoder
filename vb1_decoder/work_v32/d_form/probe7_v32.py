import pickle, collections, sys, math
sys.path.insert(0,'pkg_before'); import vb1_gui as gui
rows=pickle.load(open('../../work_v31/d_form/rows_after.pkl','rb'))
for r in rows:
 for form in r['forms']:
  for c in form['controls']:
   for p in c.get('pictures') or []:
    if p.get('payload_present'): p['payload']=b'x'
def is_ph(c):
 m=c.get('missing') or ''; return '空名槽' in m or '無控制項記錄' in m
def clean(c):
 a=c.get('appearance') or {}
 return bool(c.get('geometry') and a.get('visible') is not False and not c.get('outside_form_full') and c.get('class_name') not in ('Menu','Timer','VBX:CommonDialog'))
fam=collections.Counter(); gain=collections.Counter(); ww=collections.Counter()
for r in rows:
 for form in r['forms']:
  full=form['controls']
  anc=[]
  for i,c in enumerate(full):
   s=set(); p=c.get('parent_pos'); seen=0
   while p is not None and 0<=p<len(full) and seen<64:
    s.add(p); p=full[p].get('parent_pos'); seen+=1
   anc.append(s)
  pos={id(c):i for i,c in enumerate(full)}
  clean_drawn=[c for c in full if clean(c) and not is_ph(c)]
  for c in full:
   if is_ph(c) or not c.get('geometry') or not clean(c): continue
   if (c.get('zorder_evidence') or {}).get('confidence')=='證實': continue
   if gui._fp_draws_nothing_proven(c): continue
   geom=c.get('geometry_abs') or c.get('geometry'); pi=pos[id(c)]
   others=[];inters=[]
   for o in clean_drawn:
    if o is c: continue
    og=o.get('geometry_abs') or o['geometry']
    ix0,iy0=max(geom[0],og[0]),max(geom[1],og[1]); ix1,iy1=min(geom[0]+geom[2],og[0]+og[2]),min(geom[1]+geom[3],og[1]+og[3])
    if ix1>ix0 and iy1>iy0: others.append(o); inters.append((ix0,iy0,ix1-ix0,iy1-iy0))
   def anc_rel(o): return pos[id(o)] in anc[pi] or pi in anc[pos[id(o)]]
   def lab_ext(lab,inter,factor):
       if lab.get('class_name')!='Label': return False
       app=lab.get('appearance') or {}; conf=app.get('confidence') or {}
       bs=app.get('border_style')
       if bs is None: bs=app.get('border_style_default')
       cap=lab.get('caption') or ''; font=app.get('font') or {}
       lg=lab.get('geometry_abs') or lab.get('geometry')
       return bool(lg and cap and '\n' not in cap and app.get('back_style')==0 and conf.get('back_style')=='證實' and bs==0 and conf.get('border_style') in ('證實','預設證實') and font.get('size') and font['size']>9.75 and conf.get('font')=='證實' and app.get('word_wrap') is not True and inter[1]>=lg[1]+math.ceil(font['size']*20*factor))
   for factor in (1.31,1.5,1.75):
       if others and all(anc_rel(o) or gui._fp_draws_nothing_proven(o) or gui._fp_painted_subset_disjoint(c,o,inter) or lab_ext(o,inter,factor) or lab_ext(c,inter,factor) for o,inter in zip(others,inters)):
           gain[factor]+=1
   for o,inter in zip(others,inters):
       if anc_rel(o) or gui._fp_draws_nothing_proven(o) or gui._fp_painted_subset_disjoint(c,o,inter): continue
       for lab in (o,c):
           if lab.get('class_name')=='Label':
               app=lab.get('appearance') or {}; conf=app.get('confidence') or {}; font=app.get('font') or {}
               if app.get('back_style')==0 and conf.get('back_style')=='證實' and font.get('size') and font['size']>9.75:
                   fam[(font.get('name'),font.get('size'))]+=1; ww[(app.get('word_wrap'),(conf.get('word_wrap')))]+=1
print('gain by factor',gain); print('families',fam.most_common(20)); print('word_wrap',ww)
