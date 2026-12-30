import pickle, collections, json
rows=pickle.load(open('../../work_v31/d_form/rows_after.pkl','rb'))
TEXT={"Label","CommandButton","CheckBox","OptionButton","Frame","VBX:SSCommand","VBX:SSPanel","VBX:SSFrame","VBX:SSCheck","VBX:SSOption","VBX:MhThreed","VBX:Label3D","VBX:Mh3dButn","VBX:CGroupBox","TextBox","ListBox","ComboBox","DriveListBox","DirListBox","FileListBox","VBX:Grid","VBX:GRAPH","VBX:ClfFld100","VBX:TxtWnd"}
font_cls=collections.Counter(); font_capkind=collections.Counter(); font_props=collections.Counter()
border_cls=collections.Counter(); color_cls=collections.Counter()
for r in rows:
 for form in r['forms']:
  for c in form['controls']:
   miss=c.get('missing') or ''
   if '空名槽' in miss or '無控制項記錄' in miss: continue
   cls=c.get('class_name') or ''; app=c.get('appearance') or {}; geom=c.get('geometry')
   if cls in TEXT and geom and not app.get('font'):
       ev=(c.get('font_evidence') or {}).get('basis_band')
       if ev=='font_default_or_parsed_inferred':
           font_cls[cls]+=1
           cap=c.get('caption'); txt=c.get('text')
           s=cap if cap is not None else txt
           kind='none' if s is None else 'empty' if s=='' else 'ws/amp' if s.replace('&','').strip()=='' else 'text'
           font_capkind[(cls,kind)]+=1
           props=app.get('props') or {}
           # any prop that might be font? list prop keys for VBX
           if cls.startswith('VBX:'):
               font_props[(cls,tuple(sorted(props.keys(),key=lambda x:int(x) if x.isdigit() else 999)))]+=1
print('FONT inferred by class',font_cls.most_common())
print('FONT capkind',font_capkind.most_common(30))
for k,v in font_props.most_common(15): print('FONT props',v,k)
