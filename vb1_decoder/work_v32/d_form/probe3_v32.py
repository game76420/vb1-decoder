import pickle, collections
rows=pickle.load(open('../../work_v31/d_form/rows_after.pkl','rb'))
# replicate measure color/border inferred classification roughly via evidence+fields
BORDER_EXCLUDE={"CheckBox","OptionButton","VBX:SSCheck","VBX:SSOption"}
FIXED={"CommandButton","Frame","ListBox","ComboBox","DriveListBox","DirListBox","FileListBox","HScrollBar","VScrollBar"}
BEVEL={"VBX:SSPanel":("bevel_outer","bevel_inner"),"VBX:SSCommand":("bevel_width","outline"),"VBX:SSRibbon":("bevel_width","outline"),"VBX:SSFrame":("shadow_style",),"VBX:Label3D":("border_state","border_thickness"),"VBX:VideoSoftElastic":("bevel_outer","bevel_inner")}
BSCLS=("Label","TextBox","PictureBox","Image","Shape","Line","VBX:Grid","VBX:GRAPH","VBX:MMControl","VBX:ImageMan","VBX:vsPrinter","VBX:MDIChild","VBX:Mh3dLabel","VBX:MhInput")
border_inf=collections.Counter(); border_ex=[]
ws=[]
for r in rows:
 for form in r['forms']:
  for c in form['controls']:
   miss=c.get('missing') or ''
   if '空名槽' in miss or '無控制項記錄' in miss: continue
   cls=c.get('class_name') or ''; app=c.get('appearance') or {}; geom=c.get('geometry')
   if cls in ('Menu','Timer','VBX:CommonDialog'): continue
   # whitespace font candidates
   if geom and not app.get('font') and (c.get('font_evidence') or {}).get('basis_band')=='font_default_or_parsed_inferred':
       s=c.get('caption') if c.get('caption') is not None else c.get('text')
       if s is not None and s!='' and s.replace('&','').strip()=='':
           ws.append((r['sample'],cls,c.get('name'),repr(s),c.get('caption_confidence'),c.get('caption_source'),c.get('text_confidence'),c.get('text_source')))
   if cls in BORDER_EXCLUDE or not geom: continue
   conf=app.get('confidence') or {}
   bev=BEVEL.get(cls,())
   bev_proven=bool(bev) and all(conf.get(f) in ('證實','預設證實') for f in bev)
   bev_ev=(c.get('border_evidence') or {}).get('basis_band')
   proven=False
   if cls in BSCLS and conf.get('border_style') in ('證實','預設證實'): proven=True
   elif bev_proven: proven=True
   elif cls in FIXED and app.get('fixed_chrome_proven'): proven=True
   elif bev_ev in ('border_not_drawn_irrelevant','border_no_border_property_fixed_proven','border_cgroupbox_raised_shadow_stored_proven','border_bevel_colors_stored_proven'): proven=True
   if not proven:
       border_inf[cls]+=1
       if len(border_ex)<60: border_ex.append((r['sample'],cls,c.get('name'),app.get('parse_ok'),sorted((app.get('props') or {}).keys()),bev_ev,conf.get('border_style'),app.get('border_style')))
print('BORDER inferred',border_inf.most_common(),sum(border_inf.values()))
for e in border_ex: print(e)
print('WS font candidates',len(ws))
for e in ws: print(e)
