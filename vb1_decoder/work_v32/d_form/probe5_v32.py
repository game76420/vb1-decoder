import pickle, collections
rows=pickle.load(open('../../work_v31/d_form/rows_after.pkl','rb'))
# form icon inferred: form props
icon=collections.Counter(); icon_ex=[]
for r in rows:
 for form in r['forms']:
  for pic in form.get('pictures') or []:
   if pic.get('prop')==0x23 and not pic.get('sentinel') and pic.get('payload_present',True) and pic.get('decode_ok') and form.get('geometry'):
     nat=(pic['width']*15,pic['height']*15) if pic.get('width') else None
     if nat==(240,240): continue
     app=form.get('appearance') or {}
     icon[(nat,app.get('border_style'),app.get('control_box'),app.get('min_button'),app.get('max_button'))]+=1
     if len(icon_ex)<10: icon_ex.append((r['sample'],form.get('name'),nat,{k:app.get(k) for k in ('border_style','control_box','min_button','max_button','window_state')},app.get('confidence')))
print('ICON inferred total',sum(icon.values()))
for k,v in icon.most_common(15): print(v,k)
for e in icon_ex: print(e)
# parse fail reasons for border/color inferred classes
fail=collections.Counter()
for r in rows:
 for form in r['forms']:
  for c in form['controls']:
   app=c.get('appearance') or {}
   if c.get('geometry') and app.get('parse_ok') is False:
       fail[(c.get('class_name'),str(app.get('parse_error') or app.get('error') or '')[:70])]+=1
for k,v in fail.most_common(40): print('PARSEFAIL',v,k)
