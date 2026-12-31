import pickle, collections, json
rows=pickle.load(open('../../work_v38/d_form/rows_after.pkl','rb'))
# font inferred breakdown by class, caption presence, enabled/visible conf, parse_ok
font=collections.Counter(); color=collections.Counter(); z=collections.Counter(); ev=collections.Counter(); geom_inf=collections.Counter(); border_inf=collections.Counter(); menu_inf=[]
TEXT=None
for r in rows:
 for f in r['forms']:
  for c in f['controls']:
   cls=c.get('class_name'); app=c.get('appearance') or {}; conf=app.get('confidence') or {}
   if cls=='Menu':
       me=c.get('menu_evidence') or {}
       if me.get('confidence')!='證實': menu_inf.append((r['sample'],c.get('name'),c.get('caption'),c.get('menu_level'),c.get('caption_source'),c.get('menu')))
       continue
   # EV residual all visual+vbx
   ev[(cls,conf.get('enabled'),conf.get('visible'),app.get('enabled'),app.get('visible'))]+=1
   if not c.get('geometry'): 
       geom_inf[(cls,(c.get('geometry_evidence') or {}).get('confidence'),app.get('parse_ok'),app.get('parse_error'))]+=1
       continue
   gev=(c.get('geometry_evidence') or {})
   if gev.get('confidence')!='證實': geom_inf[(cls,gev.get('confidence'),gev.get('basis'),tuple(c.get('geometry')))]+=1
   fev=c.get('font_evidence') or {}
   if not app.get('font') and fev.get('confidence')!='證實':
       font[(cls, bool((c.get('caption') or '').strip()), bool((c.get('text') or '').strip()) if c.get('text') else False, app.get('parse_ok'), conf.get('font'))]+=1
   zev=c.get('zorder_evidence') or {}
   if zev.get('confidence')!='證實':
       z[(cls, zev.get('overlap_clean_count'))]+=1
print('FONT inferred-ish (no parsed font, fev not proven) by class:')
fc=collections.Counter()
for k,v in font.items(): fc[k[0]]+=v
print(fc.most_common(40), 'total', sum(fc.values()))
print(font.most_common(20))
print('\nZ inferred by class total', sum(z.values())); zc=collections.Counter()
for k,v in z.items(): zc[k[0]]+=v
print(zc.most_common(40))
print('\nGEOM non-proven'); [print(k,v) for k,v in geom_inf.most_common(40)]
print('\nMENU inferred', len(menu_inf)); [print(x) for x in menu_inf]
print('\nEV residual: conf not in proven/default/not-applicable')
for k,v in ev.most_common():
  if k[1] not in ('證實','預設證實','不適用') or k[2] not in ('證實','預設證實','不適用'):
    print(k,v)
