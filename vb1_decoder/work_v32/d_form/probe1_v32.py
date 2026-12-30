import pickle, collections
rows=pickle.load(open('../../work_v31/d_form/rows_after.pkl','rb'))
print(len(rows), sum(1 for r in rows if r.get('error')))
# census pools
font_inf=collections.Counter(); color_pal=collections.Counter(); border_inf=collections.Counter()
coord_inf=collections.Counter(); menu_inf=[]; cap_inf=[]
for r in rows:
 for form in r['forms']:
  for c in form['controls']:
   miss=c.get('missing') or ''
   if '空名槽' in miss or '無控制項記錄' in miss: continue
   cls=c.get('class_name') or ''
   app=c.get('appearance') or {}
   if cls=='Menu':
       ev=c.get('menu_evidence') or {}
       if ev.get('confidence')!='證實': menu_inf.append((r['sample'],c.get('name'),c.get('caption'),c.get('caption_source'),c.get('menu_level'),c.get('menu')))
       continue
   if cls in ('Timer','VBX:CommonDialog'): continue
   geom=c.get('geometry')
   gev=(c.get('geometry_evidence') or {}).get('confidence')
   if geom and gev=='推定': coord_inf[(cls,(c.get('geometry_evidence') or {}).get('basis','')[:60])]+=1
   if c.get('caption_confidence') not in ('證實','預設證實') and cls in ("Label","CommandButton","CheckBox","OptionButton","Frame","VBX:SSCommand","VBX:SSPanel","VBX:SSFrame","VBX:SSCheck","VBX:SSOption","VBX:MhThreed","VBX:Label3D","VBX:Mh3dButn","VBX:CGroupBox"):
       cap_inf.append((r['sample'],cls,c.get('name'),c.get('caption'),c.get('caption_source'),c.get('caption_confidence')))
print('coord_inf',coord_inf.most_common(20))
print('menu_inf',menu_inf)
print('cap_inf',cap_inf)
