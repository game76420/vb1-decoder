import pickle, collections, sys
sys.path.insert(0,'pkg_before')
import vb1_gui as gui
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
cnt=collections.Counter(); ex=collections.defaultdict(list)
for r in rows:
 for form in r['forms']:
  ctls=[c for c in form['controls'] if not is_ph(c)]
  # need original indices for parent_pos: use full list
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
   if is_ph(c) or not c.get('geometry'): continue
   if c.get('class_name') in ('Menu','Timer','VBX:CommonDialog'): continue
   zev=c.get('zorder_evidence') or {}
   if zev.get('confidence')=='證實': continue
   if not clean(c):
       cnt['z_inf_not_clean']+=1; continue
   geom=c.get('geometry_abs') or c.get('geometry')
   others=[]; inters=[]
   for o in clean_drawn:
    if o is c: continue
    og=o.get('geometry_abs') or o['geometry']
    ix0,iy0=max(geom[0],og[0]),max(geom[1],og[1]); ix1,iy1=min(geom[0]+geom[2],og[0]+og[2]),min(geom[1]+geom[3],og[1]+og[3])
    if ix1>ix0 and iy1>iy0: others.append(o); inters.append((ix0,iy0,ix1-ix0,iy1-iy0))
   if not others: cnt['z_inf_no_clean_overlap?']+=1; continue
   pi=pos[id(c)]
   def anc_rel(o): return pos[id(o)] in anc[pi] or pi in anc[pos[id(o)]]
   # ctl draws nothing
   if gui._fp_draws_nothing_proven(c):
       cnt[('ctl_draws_nothing',c.get('class_name'))]+=1
       if len(ex['nothing'])<10: ex['nothing'].append((r['sample'],c.get('class_name'),c.get('name'),len(others)))
   # shape ctl direction: all others anc/nothing/shape-ctl-disjoint/existing subset
   def shape_disjoint(shape,inter):
       app=shape.get('appearance') or {}; conf=app.get('confidence') or {}
       sg=shape.get('geometry_abs') or shape.get('geometry')
       back=app.get('back_style')
       if back is None: back=app.get('back_style_default')
       if back==0 and conf.get('back_style') in ('證實','預設證實') and app.get('fill_style')!=0:
           bw=max(app.get('border_width') or 1,1)*15
           return bool(inter[0]>sg[0]+bw and inter[1]>sg[1]+bw and inter[0]+inter[2]<sg[0]+sg[2]-bw and inter[1]+inter[3]<sg[1]+sg[3]-bw)
       return False
   if all(anc_rel(o) or gui._fp_draws_nothing_proven(o) or gui._fp_painted_subset_disjoint(c,o,inter) or shape_disjoint(c,inter) for o,inter in zip(others,inters)):
       cnt['shape_ctl_direction_all']+=1
       if len(ex['shape'])<10: ex['shape'].append((r['sample'],c.get('class_name'),c.get('name')))
   # transparent label extension candidates among blocking others
   blockers=[(o,inter) for o,inter in zip(others,inters) if not (anc_rel(o) or gui._fp_draws_nothing_proven(o) or gui._fp_painted_subset_disjoint(c,o,inter))]
   for o,inter in blockers:
       for lab in (o,c):
           if lab.get('class_name')=='Label':
               app=lab.get('appearance') or {}; conf=app.get('confidence') or {}
               bs=app.get('border_style')
               if bs is None: bs=app.get('border_style_default')
               if app.get('back_style')==0 and conf.get('back_style')=='證實' and bs==0:
                   font=app.get('font') or {}; cap=lab.get('caption') or ''
                   cnt[('transp_label_blocker', 'multiline' if '\n' in cap else 'single', font.get('size'), conf.get('font'))]+=1
print(cnt.most_common(40))
for k,v in ex.items(): print(k,v)
