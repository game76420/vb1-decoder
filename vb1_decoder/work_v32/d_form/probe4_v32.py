import pickle, collections
rows=pickle.load(open('../../work_v31/d_form/rows_after.pkl','rb'))
# SSDir/SSFile/SSDrive census
for target in ('VBX:SSDir','VBX:SSFile','VBX:SSDrive'):
  c=collections.Counter(); vals=collections.Counter()
  for r in rows:
   for form in r['forms']:
    for ctl in form['controls']:
     if ctl.get('class_name')==target:
       app=ctl.get('appearance') or {}; props=app.get('props') or {}
       c[(app.get('parse_ok'), '4' in props, bool(ctl.get('geometry')))]+=1
       if '4' in props: vals[repr(props['4'])[:80]]+=1
  print(target,c,vals.most_common(5))
# color approx palette census: replicate roughly - classes with geom, no stored/default used color, not evidence proven
COLOR_USED={"Label":("back_color","fore_color"),"CommandButton":("back_color","fore_color"),"Frame":("back_color","fore_color"),"CheckBox":("back_color","fore_color"),"OptionButton":("back_color","fore_color"),"TextBox":("back_color","fore_color"),"ListBox":("back_color","fore_color"),"ComboBox":("back_color","fore_color"),"DriveListBox":("back_color","fore_color"),"DirListBox":("back_color","fore_color"),"FileListBox":("back_color","fore_color"),"PictureBox":("back_color",),"Image":("back_color",),"Shape":("border_color","fill_color"),"Line":("border_color",)}
pal=collections.Counter(); pal_ex=[]
formcol=[]
for r in rows:
 for form in r['forms']:
  fapp=form.get('appearance') or {}
  if form.get('geometry'):
    bc=fapp.get('back_color'); conf=(fapp.get('confidence') or {}).get('back_color')
    if bc is None and fapp.get('back_color_default') is None:
        formcol.append((r['sample'],form.get('name'),'approx',fapp.get('parse_ok'),sorted((fapp.get('props') or {}).keys())[:20]))
    elif bc is not None and conf!='證實':
        formcol.append((r['sample'],form.get('name'),'stored_inferred',bc,conf,fapp.get('parse_ok')))
  for ctl in form['controls']:
   miss=ctl.get('missing') or ''
   if '空名槽' in miss or '無控制項記錄' in miss: continue
   cls=ctl.get('class_name') or ''
   if cls in ('Menu','Timer','VBX:CommonDialog') or not ctl.get('geometry'): continue
   app=ctl.get('appearance') or {}; conf=app.get('confidence') or {}
   ev=(ctl.get('color_evidence') or {}).get('basis_band')
   if ev in ('color_not_drawn_irrelevant','color_fixed_chrome_system_proven','color_no_color_property_fixed_proven'): continue
   used=COLOR_USED.get(cls,())
   if cls=='Shape': used=("back_color","border_color","fill_color")
   if any(app.get(f) is not None and conf.get(f)=='證實' for f in used): continue
   if cls=='Image' and app.get('color_classification')=='no_color_property' and app.get('transparent_proven'): continue
   defaults=[f for f in ("back_color","fore_color","border_color","fill_color") if app.get(f+'_default') is not None]
   if any(f in defaults and not (f=='back_color' and cls in ("CommandButton","Label","Frame","CheckBox","OptionButton","Image")) for f in used): continue
   if any(app.get(f) is not None for f in used):
       pal[(cls,'stored_inferred')]+=1; continue
   if defaults:
       pal[(cls,'default_paint_inferred')]+=1; continue
   pal[(cls,'approx_palette',app.get('parse_ok'))]+=1
   if len(pal_ex)<50: pal_ex.append((r['sample'],cls,ctl.get('name'),app.get('parse_ok'),app.get('color_classification'),sorted((app.get('props') or {}).keys())))
print('COLOR inferred approx/default by class')
for k,v in pal.most_common(40): print(v,k)
for e in pal_ex: print(e)
print('FORM color inferred',len(formcol))
for e in formcol: print(e)
