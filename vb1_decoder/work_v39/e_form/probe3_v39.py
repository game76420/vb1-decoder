import pickle, collections
rows=pickle.load(open('../../work_v38/d_form/rows_after.pkl','rb'))
TEXT={"Label","CommandButton","CheckBox","OptionButton","Frame","VBX:SSCommand","VBX:SSPanel","VBX:SSFrame","VBX:SSCheck","VBX:SSOption","VBX:MhThreed","VBX:Label3D","VBX:Mh3dButn","VBX:CGroupBox","TextBox","ListBox","ComboBox","DriveListBox","DirListBox","FileListBox","VBX:Grid","VBX:GRAPH","VBX:ClfFld100","VBX:TxtWnd"}
font=collections.Counter(); z=collections.Counter(); col=collections.Counter(); bor=collections.Counter(); pic=collections.Counter()
for r in rows:
 for f in r['forms']:
  for c in f['controls']:
   cls=c.get('class_name'); app=c.get('appearance') or {}; conf=app.get('confidence') or {}; geom=c.get('geometry')
   if cls in TEXT and geom and not app.get('font') and not app.get('font_default'):
       fev=c.get('font_evidence') or {}
       if fev.get('basis_band') not in ('font_no_glyphs_empty_caption_proven','font_not_drawn_irrelevant','font_no_glyphs_text_empty_proven','font_no_glyphs_whitespace_proven','font_no_font_property_fixed_proven','font_same_color_invisible_proven'):
           font[(cls,app.get('visible'),conf.get('visible'),c.get('outside_form'),c.get('outside_form_full'),bool((c.get('caption') or '').strip()),fev.get('basis_band'),fev.get('not_drawn_kind'))]+=1
   zev=c.get('zorder_evidence') or {}
   if geom and cls not in ('Menu','Timer','VBX:CommonDialog') and zev.get('confidence') not in ('證實','預設證實'):
       z[(cls,app.get('visible'),conf.get('visible'),c.get('outside_form_full'),zev.get('overlap_count'),zev.get('overlap_clean_count'),zev.get('basis_band'))]+=1
   # color inferred approx: use conf
   if geom and cls not in ('Menu','Timer','VBX:CommonDialog'):
       col[(cls,conf.get('back_color'),conf.get('fore_color'),app.get('back_color') is not None,app.get('back_color_default') is not None,app.get('visible'))]+=1
print('FONT inferred denom-ish total',sum(font.values()))
for k,v in font.most_common(30): print(k,v)
print('\nZ inferred total',sum(z.values()))
zc=collections.Counter()
for k,v in z.items(): zc[(k[1],k[2],k[3])]+=v
print('z by visible/conf/outside_full',zc.most_common())
zo=collections.Counter()
for k,v in z.items(): zo[(k[4],k[5])]+=v
print('z overlap/clean top',zo.most_common(15))
print('\nCOLOR conf combos (back not proven/default)')
for k,v in col.most_common(40):
    if k[1] not in ('證實','預設證實'): print(k,v)
