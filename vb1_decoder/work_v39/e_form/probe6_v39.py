import pickle,collections
rows=pickle.load(open('rows_before.pkl','rb'))
print('vers',[(r['sample'],r['ver']) for r in rows if r['sample'] in ('MultiLabel','HoundsJackals')])
# nonvisual-ish geom sizes
sz=collections.Counter()
for r in rows:
 for f in r['forms']:
  for c in f['controls']:
   cls=c.get('class_name')
   if cls in ('Timer','VBX:CommonDialog','VBX:MhInvisible','VBX:Init','VBX:VBMailslots','VBX:SSMenu','VBX:VBMsg','VBX:ctTIPS','VBX:PictureClip') and c.get('geometry'):
       sz[(cls,tuple(c['geometry'][2:]))]+=1
for k,v in sz.most_common(30): print('SIZE',k,v)
# menu unknown tails census
mt=collections.Counter()
for r in rows:
 for f in r['forms']:
  for c in f['controls']:
   if c.get('class_name')=='Menu':
       m=c.get('menu') or {}
       mt[(bool(m.get('unknown_tail')),m.get('caption_absent'),c.get('menu_level'))]+=1
print('MENU tails',mt)
# font same-color candidates beyond Label: opaque? fore==back proven, caption nonempty, no font
fs=collections.Counter()
for r in rows:
 for f in r['forms']:
  for c in f['controls']:
   app=c.get('appearance') or {}; conf=app.get('confidence') or {}
   bc=app.get('back_color') or app.get('back_color_default')
   fc=app.get('fore_color') or app.get('fore_color_default')
   if c.get('geometry') and not app.get('font') and (c.get('caption') or '').strip() and bc and fc and bc==fc and conf.get('back_color') in ('證實','預設證實') and conf.get('fore_color') in ('證實','預設證實'):
       fs[(c.get('class_name'),app.get('back_style'),conf.get('back_style'))]+=1
print('FONT samecolor',fs.most_common(20))
# z inferred overlap pair class combos (recompute clean overlaps)
pair=collections.Counter(); selfcls=collections.Counter()
for r in rows:
 for f in r['forms']:
  cs=f['controls']
  def clean(c):
      a=c.get('appearance') or {}
      return bool(c.get('geometry') and a.get('visible') is not False and not c.get('outside_form_full') and c.get('class_name') not in ('Menu','Timer','VBX:CommonDialog'))
  drawn=[c for c in cs if clean(c)]
  for c in cs:
   zev=c.get('zorder_evidence') or {}
   if not c.get('geometry') or zev.get('confidence') in ('證實','預設證實') or c.get('class_name') in ('Menu','Timer','VBX:CommonDialog'): continue
   g=c.get('geometry_abs') or c['geometry']
   others=[]
   for o in drawn:
       if o is c: continue
       og=o.get('geometry_abs') or o['geometry']
       ix=min(g[0]+g[2],og[0]+og[2])-max(g[0],og[0]); iy=min(g[1]+g[3],og[1]+og[3])-max(g[1],og[1])
       if ix>0 and iy>0: others.append((o,ix,iy))
   selfcls[c.get('class_name')]+=1
   for o,ix,iy in others:
       pair[(c.get('class_name'),o.get('class_name'))]+=1
print('Z self',selfcls.most_common(15))
print('Z pairs',pair.most_common(30))
